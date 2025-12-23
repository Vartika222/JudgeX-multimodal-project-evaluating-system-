from typing import List, Literal
from pydantic import BaseModel, Field


class Claim(BaseModel):
    description: str


class DeliveredFeature(BaseModel):
    description: str
    evidence: str


class AlignmentBreakdown(BaseModel):
    claim: str
    status: Literal["fully_met", "partially_met", "not_met"]
    justification: str


class AlignmentResult(BaseModel):
    claimed_problem_summary: str
    delivered_solution_summary: str
    alignment_score: int = Field(ge=0, le=5)
    breakdown: List[AlignmentBreakdown]
    missing_elements: List[str]
    overengineering_signals: List[str]
    final_verdict: str
