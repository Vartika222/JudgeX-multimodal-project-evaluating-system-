from typing import Dict


class AlignmentAgent:
    name = "problem_solution_alignment"

    def run(self, memory) -> Dict:
        repo_context = memory.get_context("repo")
        ppt_context = memory.get_context("ppt")

        if not repo_context or not ppt_context:
            return {
                "alignment_score": 1,
                "summary": "Insufficient information to assess alignment.",
                "gaps": ["Missing repository or presentation context"],
                "confidence": 0.3,
            }

        # Mock evaluation for now
        return {
            "alignment_score": 3.8,
            "summary": "Good alignment between problem and solution",
            "gaps": [],
            "confidence": 0.85,
        }
