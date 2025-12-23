from pathlib import Path
from typing import Dict

from judges.arch_scorer.github_utils import clone_repo, cleanup_repo
from .quality_analyzer import analyze_code_quality
from .quality_scorer import score_code_quality


def evaluate_code_quality(github_url: str, branch: str = "main") -> Dict:
    repo_path = clone_repo(github_url, branch=branch)
    try:
        signals = analyze_code_quality(repo_path)
        scores = score_code_quality(signals)
        return {
            "signals": signals,
            "scores": scores,
        }
    finally:
        cleanup_repo(repo_path)
