from typing import List
from .models import TeamworkEvaluationResult


def score_teamwork(members: List[dict]) -> TeamworkEvaluationResult:
    total = sum(m["contribution_percent"] for m in members)
    imbalance = max(m["contribution_percent"] for m in members) - min(m["contribution_percent"] for m in members)

    balance_score = 5 if imbalance <= 20 else 3 if imbalance <= 40 else 1

    role_clarity = 5 if len(set(m["role"] for m in members)) == len(members) else 3

    collaboration = 4 if len(members) >= 3 else 2

    overall = round((balance_score + role_clarity + collaboration) / 3, 2)

    return TeamworkEvaluationResult(
        balance_score=balance_score,
        role_clarity_score=role_clarity,
        collaboration_score=collaboration,
        risk_flags=[] if imbalance <= 40 else ["Workload imbalance detected"],
        overall_score=overall,
        summary="Team shows reasonable role distribution and collaboration."
    )
