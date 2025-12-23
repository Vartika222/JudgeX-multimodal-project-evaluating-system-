from typing import List
from pydantic import BaseModel, Field


class MemberContribution(BaseModel):
    name: str
    role: str
    contribution_percent: int


class TeamworkEvaluationResult(BaseModel):
    balance_score: int = Field(ge=0, le=5)
    role_clarity_score: int = Field(ge=0, le=5)
    collaboration_score: int = Field(ge=0, le=5)
    risk_flags: List[str]
    overall_score: float
    summary: str
