from typing import Dict


class ArchitectureAgent:
    name = "architecture"

    def run(self, memory) -> Dict:
        repo_context = memory.get_context("repo")

        if not repo_context:
            result = {
                "score": 1,
                "justification": "No repository context provided.",
                "confidence": 0.2,
            }
            return result

        # Mock evaluation for now
        result = {
            "score": 3.5,
            "justification": f"Evaluated repository: {repo_context.get('github_url', 'Unknown')}",
            "confidence": 0.8,
        }

        return result
