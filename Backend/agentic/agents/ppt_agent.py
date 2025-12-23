from typing import Dict


class PPTAgent:
    name = "presentation_quality"

    def run(self, memory) -> Dict:
        ppt_context = memory.get_context("ppt")

        if not ppt_context:
            return {
                "presentation_score": 1,
                "strengths": [],
                "weaknesses": ["No presentation submitted"],
                "confidence": 0.2,
            }

        # Mock evaluation for now
        return {
            "presentation_score": 4.1,
            "strengths": ["Clear structure", "Good visuals"],
            "weaknesses": ["Could use more data"],
            "confidence": 0.9,
        }
