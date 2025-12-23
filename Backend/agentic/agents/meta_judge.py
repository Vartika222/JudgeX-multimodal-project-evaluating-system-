from typing import Dict
from importlib import import_module
from ..confidence import ConfidenceCalibrator
from ..disagreement import DisagreementDetector
from ..memory import JudgeMemory


class MetaJudgeAgent:
    def __init__(self, persona: str):
        self.persona = persona
        self.rubric = self._load_rubric(persona)

    def _load_rubric(self, persona: str) -> Dict[str, float]:
        module = import_module(f"agentic.rubrics.{persona}")
        return module.RUBRIC

    def run(self, memory) -> Dict:
        agent_outputs = memory.get_all_agent_outputs()

        final_score = 0.0
        contributions = {}

        for agent_name, weight in self.rubric.items():
            agent_result = agent_outputs.get(agent_name)

            if not agent_result:
                contributions[agent_name] = {
                    "used": False,
                    "reason": "Agent did not run or returned no output",
                }
                continue

            score = self._extract_score(agent_result)
            weighted = score * weight
            final_score += weighted

            contributions[agent_name] = {
                "used": True,
                "raw_score": score,
                "weight": weight,
                "weighted_score": weighted,
            }

        confidence = self._compute_confidence(agent_outputs)

        return {
            "judge_persona": self.persona,
            "final_score": round(final_score, 3),
            "confidence": confidence,
            "breakdown": contributions,
            "verdict": self._verdict(final_score),
        }

    def _extract_score(self, agent_result: Dict) -> float:
        for key in ["overall_score", "score", "alignment_score", "presentation_score", "team_score"]:
            if key in agent_result:
                return float(agent_result[key]) / 5.0
        return 0.0

    def _compute_confidence(self, agent_outputs: Dict) -> float:
        confidences = [
            v.get("confidence", 0.7)
            for v in agent_outputs.values()
            if isinstance(v, dict)
        ]
        if not confidences:
            return 0.3
        return round(sum(confidences) / len(confidences), 2)

    def _verdict(self, score: float) -> str:
        if score >= 0.85:
            return "Outstanding"
        if score >= 0.7:
            return "Strong"
        if score >= 0.5:
            return "Average"
        return "Weak"

class MetaJudge:
    @staticmethod
    def decide(memory: JudgeMemory) -> dict:
        outputs = memory.get_all_agent_outputs()

        # Base score (simple average)
        scores = [
            v["score"] for v in outputs.values()
            if "score" in v
        ]
        base_score = sum(scores) / max(len(scores), 1)

        # Confidence calibration
        conf = ConfidenceCalibrator.calibrate(outputs)
        adjusted_score = base_score * (1 - conf["confidence_penalty"] * 0.3)

        # Disagreement handling
        disagreement = DisagreementDetector.analyze(outputs)
        if disagreement.get("disagreement"):
            adjusted_score *= 0.9  # penalty

        decision = {
            "base_score": round(base_score, 2),
            "final_score": round(adjusted_score, 2),
            "confidence": conf["average_confidence"],
            "disagreement": disagreement,
            "warnings": memory.get_warnings(),
            "verdict": MetaJudge._label(adjusted_score)
        }

        memory.set_final_decision(decision)
        return decision

    @staticmethod
    def _label(score: float) -> str:
        if score >= 4.2:
            return "Outstanding"
        if score >= 3.5:
            return "Strong"
        if score >= 2.5:
            return "Average"
        return "Weak"
