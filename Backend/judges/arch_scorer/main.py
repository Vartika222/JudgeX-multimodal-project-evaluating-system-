from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .models import EvaluateRequest, EvaluationResult
from .evaluator import evaluate_repository, EvaluationError
from .github_utils import GitCloneError


app = FastAPI(
    title="Architecture & Technical Depth Judge",
    version="0.1.0",
)

# Allow your frontend origin(s)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/architecture-score", response_model=EvaluationResult)
async def architecture_score(payload: EvaluateRequest):
    try:
        raw_result = evaluate_repository(payload.github_url, branch=payload.branch or "main")
    except GitCloneError as e:
        raise HTTPException(status_code=400, detail=f"Failed to clone GitHub repo: {str(e)}")
    except EvaluationError as e:
        raise HTTPException(status_code=500, detail=f"Evaluation error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

    # Pydantic validates the LLM output against our schema
    return EvaluationResult.model_validate(raw_result)
