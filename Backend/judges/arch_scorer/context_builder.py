from pathlib import Path
from typing import Dict, List


def _read_snippets(files: List[Path], max_chars: int = 6000) -> str:
    content = ""
    for f in files:
        try:
            text = f.read_text(errors="ignore")
        except Exception:
            continue

        header = f"\n\n# FILE: {f}\n"
        if len(content) + len(header) + len(text) > max_chars:
            content += f"\n\n# [TRUNCATED DUE TO LENGTH]: {f}\n"
            break

        content += header + text

    return content[:max_chars] if content else "No relevant files found."


def _classify_files(repo_path: Path) -> Dict[str, List[Path]]:
    api_files: List[Path] = []
    data_files: List[Path] = []
    ml_files: List[Path] = []
    infra_files: List[Path] = []

    for path in repo_path.rglob("*"):
        if not path.is_file():
            continue

        rel = str(path.relative_to(repo_path)).lower()

        if any(x in rel for x in ["route", "controller", "api", "view", "endpoints"]):
            api_files.append(path)

        if any(x in rel for x in ["model", "schema", "migration", "entity", "prisma", "migrations"]):
            data_files.append(path)

        if any(x in rel for x in ["ml", "notebook", "train", "predict", "pipeline"]):
            ml_files.append(path)

        if any(x in rel for x in ["docker", "compose", "k8s", "kubernetes", "terraform", "cloudformation", ".github/workflows"]):
            infra_files.append(path)

    return {
        "api_files": api_files,
        "data_files": data_files,
        "ml_files": ml_files,
        "infra_files": infra_files,
    }


def _guess_tech_stack(repo_path: Path) -> List[str]:
    exts = set(p.suffix.lower() for p in repo_path.rglob("*") if p.is_file())
    stack: List[str] = []

    if ".py" in exts:
        stack.append("Python")
    if ".js" in exts or ".jsx" in exts:
        stack.append("JavaScript")
    if ".ts" in exts or ".tsx" in exts:
        stack.append("TypeScript")
    if ".java" in exts:
        stack.append("Java")
    if ".go" in exts:
        stack.append("Go")
    if ".rs" in exts:
        stack.append("Rust")

    if any("fastapi" in p.name.lower() for p in repo_path.rglob("requirements.txt")):
        stack.append("FastAPI")
    if any("flask" in p.read_text(errors="ignore").lower() for p in repo_path.rglob("requirements.txt")):
        stack.append("Flask")

    if (repo_path / "Dockerfile").exists():
        stack.append("Docker")
    if any("k8s" in str(p).lower() or "kubernetes" in str(p).lower() for p in repo_path.rglob("*")):
        stack.append("Kubernetes")

    return list(dict.fromkeys(stack))


def build_repo_context(repo_path: Path) -> Dict[str, str]:
    classified = _classify_files(repo_path)

    api_context = _read_snippets(classified["api_files"])
    data_context = _read_snippets(classified["data_files"])
    ml_context = _read_snippets(classified["ml_files"])
    infra_context = _read_snippets(classified["infra_files"])

    security_signals_parts: List[str] = []
    for path in repo_path.rglob("*"):
        if not path.is_file():
            continue
        name = path.name.lower()
        if name in [".env", ".env.local", ".env.production"]:
            security_signals_parts.append(f"Potential committed environment file: {path}")

        if name.endswith((".yml", ".yaml", ".json", ".py", ".js", ".ts")):
            try:
                text = path.read_text(errors="ignore")
            except Exception:
                continue
            lower = text.lower()
            if any(k in lower for k in ["secret", "apikey", "access_key"]):
                security_signals_parts.append(f"Suspicious possible secret usage in: {path}")

    security_signals = "\n".join(security_signals_parts) or "No obvious static security signals found."

    tech_stack = _guess_tech_stack(repo_path)
    repo_summary = f"Detected tech stack: {', '.join(tech_stack) if tech_stack else 'Unknown'}."

    return {
        "repo_summary": repo_summary,
        "api_context": api_context,
        "data_context": data_context,
        "ml_context": ml_context,
        "infra_context": infra_context,
        "security_signals": security_signals,
    }

from pathlib import Path
from typing import Dict, List


def _read_snippets(files: List[Path], max_chars: int = 6000) -> str:
    content = ""
    for f in files:
        try:
            text = f.read_text(errors="ignore")
        except Exception:
            continue

        header = f"\n\n# FILE: {f}\n"
        if len(content) + len(header) + len(text) > max_chars:
            content += f"\n\n# [TRUNCATED DUE TO LENGTH]: {f}\n"
            break

        content += header + text

    return content[:max_chars] if content else "No relevant files found."


def _classify_files(repo_path: Path) -> Dict[str, List[Path]]:
    api_files: List[Path] = []
    data_files: List[Path] = []
    ml_files: List[Path] = []
    infra_files: List[Path] = []

    for path in repo_path.rglob("*"):
        if not path.is_file():
            continue

        rel = str(path.relative_to(repo_path)).lower()

        # crude heuristics, but good enough for v1
        if any(x in rel for x in ["route", "controller", "api", "view", "endpoints"]):
            api_files.append(path)

        if any(x in rel for x in ["model", "schema", "migration", "entity", "prisma", "migrations"]):
            data_files.append(path)

        if any(x in rel for x in ["ml", "notebook", "train", "predict", "pipeline"]):
            ml_files.append(path)

        if any(x in rel for x in ["docker", "compose", "k8s", "kubernetes", "terraform", "cloudformation", ".github/workflows"]):
            infra_files.append(path)

    return {
        "api_files": api_files,
        "data_files": data_files,
        "ml_files": ml_files,
        "infra_files": infra_files,
    }


def _guess_tech_stack(repo_path: Path) -> List[str]:
    exts = set(p.suffix.lower() for p in repo_path.rglob("*") if p.is_file())
    stack = []

    if ".py" in exts:
        stack.append("Python")
    if ".js" in exts or ".jsx" in exts:
        stack.append("JavaScript")
    if ".ts" in exts or ".tsx" in exts:
        stack.append("TypeScript")
    if ".java" in exts:
        stack.append("Java")
    if ".go" in exts:
        stack.append("Go")
    if ".rs" in exts:
        stack.append("Rust")

    if any("fastapi" in p.name.lower() for p in repo_path.rglob("requirements.txt")):
        stack.append("FastAPI")
    if any("flask" in p.read_text(errors="ignore").lower() for p in repo_path.rglob("requirements.txt")):
        stack.append("Flask")

    if (repo_path / "Dockerfile").exists():
        stack.append("Docker")
    if any("k8s" in str(p).lower() or "kubernetes" in str(p).lower() for p in repo_path.rglob("*")):
        stack.append("Kubernetes")

    return list(dict.fromkeys(stack))  # dedupe, preserve order


def build_repo_context(repo_path: Path) -> Dict[str, str]:
    classified = _classify_files(repo_path)

    api_context = _read_snippets(classified["api_files"])
    data_context = _read_snippets(classified["data_files"])
    ml_context = _read_snippets(classified["ml_files"])
    infra_context = _read_snippets(classified["infra_files"])

    # Very basic security signals for now – you can expand later
    security_signals_parts = []

    # Check for .env or obvious secret leaks
    for path in repo_path.rglob("*"):
        if not path.is_file():
            continue
        name = path.name.lower()
        if name in [".env", ".env.local", ".env.production"]:
            security_signals_parts.append(f"Potential committed environment file: {path}")

        if name.endswith((".yml", ".yaml", ".json", ".py", ".js", ".ts")):
            try:
                text = path.read_text(errors="ignore")
            except Exception:
                continue
            if "secret" in text.lower() or "apikey" in text.lower() or "access_key" in text.lower():
                security_signals_parts.append(f"Suspicious possible secret usage in: {path}")

    security_signals = "\n".join(security_signals_parts) or "No obvious static security signals found."

    tech_stack = _guess_tech_stack(repo_path)
    repo_summary = f"Detected tech stack: {', '.join(tech_stack) if tech_stack else 'Unknown'}."

    return {
        "repo_summary": repo_summary,
        "api_context": api_context,
        "data_context": data_context,
        "ml_context": ml_context,
        "infra_context": infra_context,
        "security_signals": security_signals,
    }
