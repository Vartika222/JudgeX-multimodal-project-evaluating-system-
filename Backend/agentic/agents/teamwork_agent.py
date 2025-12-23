from typing import Dict


class TeamAgent:
    name = "team_contribution"

    def run(self, memory) -> Dict:
        form_context = memory.get_context("form")

        if not form_context:
            return {
                "team_score": 2,
                "issues": ["No team contribution data provided"],
                "confidence": 0.3,
            }

        # Mock evaluation for now
        return {
            "team_score": 3.6,
            "issues": [],
            "confidence": 0.8,
        }
