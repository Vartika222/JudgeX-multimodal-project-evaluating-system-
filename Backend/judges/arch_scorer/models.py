from typing import List, Literal, Optional
from pydantic import BaseModel, Field


class SubScore(BaseModel):
    score: int = Field(ge=0, le=5, description="0–5 scale, strict, 5 = production-grade")
    justification: str


class ProjectSummary(BaseModel):
    tech_stack: List[str]
    one_line_summary: str
    maturity_level: Literal["basic", "intermediate", "advanced"]


class Scores(BaseModel):
    technical_depth: SubScore
    api_design_quality: SubScore
    data_architecture_quality: SubScore
    scalability_and_approach: SubScore
    ml_pipeline_correctness: SubScore
    security_posture: SubScore
    cloud_infra_sanity: SubScore


class OverallAssessment(BaseModel):
    overall_score: float
    level: Literal["basic", "intermediate", "advanced", "production-like"]
    key_strengths: List[str]
    key_risks: List[str]
    recommended_next_steps: List[str]


class Evidence(BaseModel):
    notable_files: List[str]


class EvaluationResult(BaseModel):
    project_summary: ProjectSummary
    scores: Scores
    overall_assessment: OverallAssessment
    evidence: Evidence


class EvaluateRequest(BaseModel):
    github_url: str
    branch: Optional[str] = "main"
