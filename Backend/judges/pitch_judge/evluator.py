import json
from pathlib import Path

from judges.code_quality_judge.gemini_client import run_gemini
from .ppt_ingestor import extract_ppt_text
from .prompts import SYSTEM_PROMPT, build_pitch_prompt
from .models import PitchEvaluationResult


def _safe_json(text: str):
    try:
        return json.loads(text)
    except Exception:
        start, end = text.find("{"), text.rfind("}")
        if start != -1 and end != -1:
            return json.loads(text[start:end + 1])
    return {}


def evaluate_pitch(ppt_path: Path) -> PitchEvaluationResult:
    ppt_text = extract_ppt_text(ppt_path)

    prompt = (
        SYSTEM_PROMPT.strip()
        + "\n\n"
        + build_pitch_prompt(
            ppt_text,
            PitchEvaluationResult.model_json_schema()
        )
    )

    response = run_gemini(prompt)
    data = _safe_json(response)

    return PitchEvaluationResult.model_validate(data)
