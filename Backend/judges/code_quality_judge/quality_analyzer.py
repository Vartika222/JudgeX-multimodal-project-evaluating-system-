from pathlib import Path
from typing import Dict


def analyze_code_quality(repo_path: Path) -> Dict:
    files = list(repo_path.rglob("*"))
    code_files = [p for p in files if p.suffix in {".py", ".js", ".ts", ".java", ".go"}]

    total_files = len(code_files)
    total_lines = 0
    long_files = 0
    TODOs = 0
    try_except_blocks = 0
    tests_present = False
    docs_present = False

    for path in code_files:
        try:
            text = path.read_text(errors="ignore")
        except Exception:
            continue

        lines = text.splitlines()
        total_lines += len(lines)

        if len(lines) > 400:
            long_files += 1

        TODOs += text.lower().count("todo")
        try_except_blocks += text.lower().count("try:")

    # Testing signals
    if any("test" in p.name.lower() for p in files):
        tests_present = True

    # Docs signals
    if (repo_path / "README.md").exists():
        docs_present = True

    return {
        "total_code_files": total_files,
        "total_lines": total_lines,
        "long_files": long_files,
        "todos": TODOs,
        "try_except_blocks": try_except_blocks,
        "tests_present": tests_present,
        "docs_present": docs_present,
    }
