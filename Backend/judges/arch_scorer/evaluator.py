import json
from typing import Dict

from dotenv import load_dotenv

from judges.arch_scorer.github_utils import clone_repo, cleanup_repo, GitCloneError

from .context_builder import build_repo_context
from .prompts import SYSTEM_PROMPT, build_user_prompt
from judges.code_quality_judge.gemini_client import run_gemini


load_dotenv()


class EvaluationError(Exception):
    pass


def _safe_json_parse(text: str) -> Dict:
    try:
        return json.loads(text)
    except Exception:
        try:
            start = text.find('{')
            end = text.rfind('}')
            if start != -1 and end != -1 and end > start:
                return json.loads(text[start:end + 1])
        except Exception:
            pass
    return {}


def _call_llm_with_context(context: Dict[str, str]) -> Dict:
    user_prompt = build_user_prompt(
        repo_summary=context["repo_summary"],
        api_context=context["api_context"],
        data_context=context["data_context"],
        ml_context=context["ml_context"],
        infra_context=context["infra_context"],
        security_signals=context["security_signals"],
    )

    prompt = (
        SYSTEM_PROMPT.strip()
        + "\n\n"
        + user_prompt.strip()
        + "\n\nReturn ONLY a valid JSON object that matches the schema."
    )

    text = run_gemini(prompt, model="gemini-2.0-flash")
    data = _safe_json_parse(text)
    if not data:
        raise EvaluationError("LLM output was not valid JSON or was empty")
    return data


def evaluate_repository(github_url: str, branch: str = "main") -> Dict:
    repo_path = clone_repo(github_url, branch=branch)
    context = build_repo_context(repo_path)
    result = _call_llm_with_context(context)
    return result
