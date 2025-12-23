import pandas as pd
from pathlib import Path

from .scorer import score_teamwork


def evaluate_teamwork_from_form(csv_path: Path):
    df = pd.read_csv(csv_path)
    members = df.to_dict(orient="records")
    return score_teamwork(members)
