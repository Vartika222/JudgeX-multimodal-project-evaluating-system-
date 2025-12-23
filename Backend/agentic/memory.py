from typing import Dict, Any, Optional, List


class JudgeMemory:
    """
    Central blackboard memory for JudgeX.

    This object is shared across all agents during a single evaluation run.
    Agents read from and write to this memory to coordinate decisions,
    enabling a fully agentic, dynamic evaluation pipeline.
    """

    def __init__(self):
        # ==============================
        # Input Context (Ingested Data)
        # ==============================
        self.context: Dict[str, Any] = {
            "repo": None,        # GitHub repository context
            "ppt": None,         # PPT / pitch deck analysis
            "form": None,        # Google Form / team inputs
            "ui_assets": None,   # Screenshots / Figma / URLs
        }

        # ==============================
        # Agent Outputs (AI + Human)
        # ==============================
        self.agent_outputs: Dict[str, Dict[str, Any]] = {}

        # ==============================
        # Human Inputs (Manual Judges)
        # ==============================
        self.human_scores: Dict[str, Dict[str, Any]] = {}

        # ==============================
        # Cross-Agent Signals
        # ==============================
        self.confidence_flags: Dict[str, float] = {}
        self.routing_log: List[str] = []
        self.warnings: List[str] = []

        # ==============================
        # Final Decision (Meta Judge)
        # ==============================
        self.final_decision: Optional[Dict[str, Any]] = None

    # ==================================================
    # Context Handling
    # ==================================================

    def add_context(self, key: str, value: Any) -> None:
        """
        Add or update a high-level input context.
        Example keys: repo, ppt, form, ui_assets
        """
        self.context[key] = value

    def get_context(self, key: str) -> Any:
        """
        Retrieve a specific input context.
        """
        return self.context.get(key)

    def get_all_context(self) -> Dict[str, Any]:
        """
        Retrieve all available input contexts.
        """
        return self.context

    # ==================================================
    # Agent Outputs
    # ==================================================

    def add_agent_output(self, agent_name: str, output: Dict[str, Any]) -> None:
        """
        Store the output of an agent.

        Expected (but not required) keys in output:
        - score / overall_score / alignment_score (0–5 scale)
        - justification / reasoning
        - confidence (0–1, optional)
        """
        self.agent_outputs[agent_name] = output

        # Automatically register confidence if present
        confidence = output.get("confidence")
        if isinstance(confidence, (int, float)):
            self.confidence_flags[agent_name] = float(confidence)

    def get_agent_output(self, agent_name: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve output from a specific agent.
        """
        return self.agent_outputs.get(agent_name)

    def get_all_agent_outputs(self) -> Dict[str, Dict[str, Any]]:
        """
        Retrieve outputs from all agents.
        """
        return self.agent_outputs

    # ==================================================
    # Human Inputs (UI / Innovation Judges)
    # ==================================================

    def add_human_score(self, agent_name: str, grade: str) -> None:
        """
        Add a human-provided grade for UI/UX or Innovation.

        Grade mapping:
        A -> 1.0
        B -> 0.75
        C -> 0.5
        D -> 0.25
        """
        grade_map = {
            "A": 1.0,
            "B": 0.75,
            "C": 0.5,
            "D": 0.25,
        }

        grade = grade.upper()
        self.human_scores[agent_name] = {
            "grade": grade,
            "score": grade_map.get(grade, 0.0),
            "confidence": 0.95,  # human judges assumed highly confident
        }

    def get_human_scores(self) -> Dict[str, Dict[str, Any]]:
        """
        Retrieve all human-provided scores.
        """
        return self.human_scores

    # ==================================================
    # Routing & Warnings
    # ==================================================

    def log_routing(self, message: str) -> None:
        """
        Record routing decisions made by RouterAgent.
        """
        self.routing_log.append(message)

    def get_routing_log(self) -> List[str]:
        return self.routing_log

    def add_warning(self, message: str) -> None:
        """
        Record warnings raised by agents.
        Example: insufficient evidence, missing inputs, contradictions.
        """
        self.warnings.append(message)

    def get_warnings(self) -> List[str]:
        return self.warnings

    # ==================================================
    # Confidence Utilities
    # ==================================================

    def get_average_confidence(self) -> float:
        """
        Compute average confidence across all agents.
        """
        if not self.confidence_flags:
            return 0.4  # conservative default
        return round(
            sum(self.confidence_flags.values()) / len(self.confidence_flags),
            2,
        )

    # ==================================================
    # Final Decision
    # ==================================================

    def set_final_decision(self, decision: Dict[str, Any]) -> None:
        """
        Store the final MetaJudge decision.
        """
        self.final_decision = decision

    def get_final_decision(self) -> Optional[Dict[str, Any]]:
        """
        Retrieve the final MetaJudge decision.
        """
        return self.final_decision
