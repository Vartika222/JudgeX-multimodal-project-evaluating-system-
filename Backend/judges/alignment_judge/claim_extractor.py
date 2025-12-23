from pathlib import Path
from typing import List


def extract_claims(repo_path: Path, extra_text: str | None = None) -> List[str]:
    claims = []

    readme = repo_path / "README.md"
    if readme.exists():
        text = readme.read_text(errors="ignore")
        for line in text.splitlines():
            l = line.lower()
            if any(k in l for k in ["problem", "goal", "aim", "objective", "we propose", "we build"]):
                claims.append(line.strip())

    if extra_text:
        for line in extra_text.splitlines():
            if len(line.strip()) > 20:
                claims.append(line.strip())

    return claims[:10] or ["No explicit problem statement found."]
