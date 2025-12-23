from pathlib import Path
from typing import List


def extract_delivered_features(repo_path: Path) -> List[str]:
    features = []

    for path in repo_path.rglob("*"):
        if not path.is_file():
            continue

        p = str(path).lower()

        if "api" in p or "route" in p:
            features.append(f"Backend/API component: {path}")

        if any(x in p for x in ["ui", "frontend", "react", "components"]):
            features.append(f"Frontend/UI component: {path}")

        if any(x in p for x in ["model", "ml", "predict", "train"]):
            features.append(f"ML-related component: {path}")

        if path.suffix in {".ppt", ".pdf"}:
            features.append(f"Presentation artifact: {path}")

    return features[:20] or ["No significant delivery evidence found."]
