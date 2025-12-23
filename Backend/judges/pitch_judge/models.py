from typing import List
from pydantic import BaseModel, Field


class PitchScore(BaseModel):
    score: int = Field(ge=0, le=5)
    justification: str


class PitchEvaluationResult(BaseModel):
    problem_clarity: PitchScore
    solution_clarity: PitchScore
    innovation: PitchScore
    technical_understanding: PitchScore
    feasibility_and_impact: PitchScore
    overall_score: float
    strengths: List[str]
    weaknesses: List[str]
