import os
import subprocess
import tempfile
import re
from pathlib import Path


def clone_repo(github_url: str) -> Path:
    """
    Shallow-clone the given GitHub repo into a temp directory.
    Returns a Path to the cloned repo.
    """
    tmpdir = tempfile.mkdtemp()
    
    subprocess.run(
        ["git", "clone", "--depth", "1", github_url, tmpdir],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    return Path(tmpdir)


SKIP_DIRS = {".git", "node_modules", "dist", "build", "__pycache__"}

def iter_files(repo: Path):
    for root, dirs, files in os.walk(repo):
        
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            yield Path(root) / f


def count_files(repo: Path) -> int:
    return sum(1 for _ in iter_files(repo))


def count_lines_of_code(repo: Path) -> int:
    loc = 0
    for file in iter_files(repo):
        if file.suffix in {".py", ".js", ".ts", ".java", ".cpp", ".c", ".go", ".rs"}:
            try:
                with open(file, errors="ignore") as fh:
                    for _ in fh:
                        loc += 1
            except Exception:
                pass
    return loc


def read_readme(repo: Path) -> str:
    for name in ["README.md", "readme.md", "Readme.md"]:
        readme = repo / name
        if readme.exists():
            return readme.read_text(errors="ignore").lower()
    return ""


def find_dockerfile(repo: Path) -> bool:
    return any("dockerfile" in file.name.lower() for file in iter_files(repo))


def find_env_files(repo: Path) -> bool:
    return any(
        file.name in {"requirements.txt", "package.json", "pyproject.toml", "Pipfile"}
        for file in iter_files(repo)
    )


def find_screenshots(repo: Path) -> bool:
    return any(file.suffix.lower() in {".png", ".jpg", ".jpeg"} for file in iter_files(repo))


def detect_api_endpoints(repo: Path) -> int:
    endpoints = 0
    for file in iter_files(repo):
        if file.suffix in {".py", ".js", ".ts"}:
            try:
                text = file.read_text(errors="ignore")
            except Exception:
                continue
            lower = text.lower()
            if "route" in lower or "router" in lower or "fastapi" in lower or "flask" in lower:
                endpoints += lower.count("route") + lower.count("@app") + lower.count("fastapi") + lower.count("flask")
    return endpoints



def detect_project_category(readme_text: str, repo: Path) -> str:
    txt = readme_text.lower()

    if any(k in txt for k in ["fastapi", "flask", "django", "express", "api"]):
        return "web-backend / api"

    if any(k in txt for k in ["react", "vue", "angular", "tailwind", "frontend"]):
        return "frontend / ui"

    if any(k in txt for k in ["pytorch", "tensorflow", "sklearn", "machine learning", "dataset", "notebook"]):
        return "ml / data science"

    if any(k in txt for k in ["command-line", "cli", "terminal"]) or any(
        f.suffix == ".py" and "argparse" in f.read_text(errors="ignore")
        for f in iter_files(repo)
        if f.suffix == ".py"
    ):
        return "cli tool / script"

    return "general app / library"


def score_baseline_viability(file_count: int, loc: int) -> float:
    if file_count < 10 or loc < 200:
        return 0.2
    if file_count < 40:
        return 0.5
    return 0.8


def score_readme_quality(text: str) -> float:
    sections = ["installation", "usage", "features", "demo", "overview"]
    hits = sum(1 for s in sections if s in text)
    return min(1.0, hits / len(sections)) if text else 0.0


def score_ux_quality(has_screenshots: bool) -> float:
    return 0.7 if has_screenshots else 0.3


def score_code_quality(loc: int, file_count: int) -> float:
    if loc == 0 or file_count == 0:
        return 0.0
    density = loc / file_count
    if density < 15:
        return 0.3
    if density < 60:
        return 0.6
    return 0.8


def score_feature_completeness(api_endpoints: int, readme_text: str) -> float:
    feature_keywords = ["feature", "module", "api", "functionality"]
    hits = sum(1 for k in feature_keywords if k in readme_text)
    score = (api_endpoints * 0.05) + (hits * 0.2)
    return float(max(0.0, min(score, 1.0)))


def score_deployability(has_docker: bool, has_env: bool) -> float:
    if has_docker and has_env:
        return 0.9
    if has_env:
        return 0.6
    return 0.3


def generate_mini_curve_from_github(github_url: str) -> dict:
    repo = clone_repo(github_url)

    file_count = count_files(repo)
    loc = count_lines_of_code(repo)
    readme_text = read_readme(repo)

    has_docker = find_dockerfile(repo)
    has_env = find_env_files(repo)
    has_screenshots = find_screenshots(repo)
    api_endpoints = detect_api_endpoints(repo)
    category = detect_project_category(readme_text, repo)

    mini_curve = [
        score_baseline_viability(file_count, loc),
        score_readme_quality(readme_text),
        score_ux_quality(has_screenshots),
        score_code_quality(loc, file_count),
        score_feature_completeness(api_endpoints, readme_text),
        score_deployability(has_docker, has_env),
    ]

    return {
        "mini_curve": mini_curve,
        "category": category,
        "analysis": {
            "file_count": file_count,
            "loc": loc,
            "has_docker": has_docker,
            "has_env": has_env,
            "api_endpoints": api_endpoints,
            "screenshots": has_screenshots,
        },
    }

