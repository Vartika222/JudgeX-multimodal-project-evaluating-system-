from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.impact_scorer.impact_scorer import score_github_project
from src.impact_scorer.mini_curve_generator import generate_mini_curve_from_github

app = FastAPI(title="Impact Forecast Judge API")

class ScoreRequest(BaseModel):
    github_url: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/score")
def score_project(req: ScoreRequest):
    try:
        result = score_github_project(req.github_url)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def home():
    return {
        "message": "Welcome to the Impact Forecast API ",
        "endpoints": {
            "/score": "Submit project details and get hybrid ARIMA + Archetype scores",
            "/docs": "Swagger UI",
            "/redoc": "ReDoc documentation"
        }
    }
