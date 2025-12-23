import json
from pathlib import Path
from typing import Dict

from judges.arch_scorer.github_utils import clone_repo, cleanup_repo
from judges.code_quality_judge.gemini_client import run_gemini

from .claim_extractor import extract_claims
from .delivery_extractor import extract_delivered_features
from .prompts import SYSTEM_PROMPT, build_alignment_prompt
from .models import AlignmentResult


class AlignmentEvaluationError(Exception):
    pass


def _safe_json(text: str) -> Dict:
    try:
        return json.loads(text)
    except Exception:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1:
            return json.loads(text[start:end + 1])
    return {}


def evaluate_problem_solution_alignment(
    github_url: str,
    branch: str = "main",
    extra_problem_text: str | None = None,
) -> AlignmentResult:
    repo_path = clone_repo(github_url, branch=branch)

    try:
        claims = extract_claims(repo_path, extra_problem_text)
        delivered = extract_delivered_features(repo_path)

        prompt = (
            SYSTEM_PROMPT.strip()
            + "\n\n"
            + build_alignment_prompt(
                claims,
                delivered,
                AlignmentResult.model_json_schema(),
            )
        )

        # Use the correct model name with full path for Gemini API
        response = run_gemini(prompt, model_name="models/gemini-2.5-flash")
        
        if "error" in response:
            raise AlignmentEvaluationError(f"Error from Gemini: {response['error']}")
            
        if "text" not in response:
            raise AlignmentEvaluationError("Unexpected response format from Gemini")
            
        # Parse the JSON response from the text
        try:
            data = json.loads(response["text"])
        except json.JSONDecodeError:
            # If direct parsing fails, try to extract JSON from the text
            data = _safe_json(response["text"])

        return AlignmentResult.model_validate(data)

    finally:
        cleanup_repo(repo_path)
