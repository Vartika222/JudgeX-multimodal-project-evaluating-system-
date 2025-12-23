from typing import Dict


class CodeQualityAgent:
    name = "code_quality"

    def run(self, memory) -> Dict:
        repo_context = memory.get_context("repo")
        
        if not repo_context:
            return {
                "score": 1,
                "justification": "No repository context provided.",
                "confidence": 0.2,
            }
        
        # Mock evaluation for now
        return {
            "score": 3.2,
            "justification": f"Code quality evaluated for: {repo_context.get('github_url', 'Unknown')}",
            "confidence": 0.75,
        }
