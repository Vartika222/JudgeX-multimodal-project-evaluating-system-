import shutil
import subprocess
import tempfile
from pathlib import Path


class GitCloneError(Exception):
    """Raised when cloning a Git repository fails."""
    pass


def clone_repo(repo_url: str, branch: str = "main") -> Path:
    """
    Clone a Git repository into a temporary directory and return the path.

    Args:
        repo_url: HTTPS Git URL of the repository to clone.
        branch: Branch to clone (default 'main').

    Returns:
        Path to the cloned repository directory.

    Raises:
        GitCloneError: If the git clone command fails.
    """
    tmp_dir = Path(tempfile.mkdtemp(prefix="arch_judge_repo_"))

    cmd = [
        "git", "clone",
        "--depth", "1",
        "--branch", branch,
        repo_url,
        str(tmp_dir),
    ]

    try:
        subprocess.run(
            cmd,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError as e:
        # Clean up partial directory on failure
        shutil.rmtree(tmp_dir, ignore_errors=True)
        stderr_text = e.stderr.decode("utf-8", errors="ignore")
        raise GitCloneError(
            f"Failed to clone repository: {repo_url}\nError: {stderr_text}"
        ) from e

    return tmp_dir


def cleanup_repo(path: Path) -> None:
    """Safely delete a cloned repository directory if it exists."""
    try:
        p = Path(path)
        if p.exists():
            shutil.rmtree(p, ignore_errors=True)
    except Exception:
        # Best-effort cleanup; ignore errors
        pass

import shutil
import subprocess
import tempfile
from pathlib import Path


class GitCloneError(Exception):
    """Raised when cloning a Git repository fails."""
    pass


def clone_repo(repo_url: str, branch: str = "main") -> Path:
    """
    Clone a GitHub repository into a temporary directory and return the repo path.
    
    Args:
        repo_url (str): HTTPS Git URL of the repo to clone
        branch (str): Branch to clone (default 'main')

    Returns:
        Path: Path to the cloned repo directory

    Raises:
        GitCloneError: If cloning fails
    """
    
    # Temporary directory to clone into
    tmp_dir = Path(tempfile.mkdtemp(prefix="arch_judge_repo_"))

    # Build the git clone command
    cmd = [
        "git", "clone",
        "--depth", "1",
        "--branch", branch,
        repo_url,
        str(tmp_dir)
    ]

    try:
        result = subprocess.run(
            cmd,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError as e:
        # Clean up if cloning fails
        shutil.rmtree(tmp_dir, ignore_errors=True)

        stderr_text = e.stderr.decode("utf-8", errors="ignore")

        raise GitCloneError(
            f"Failed to clone repository: {repo_url}\n"
            f"Error: {stderr_text}"
        ) from e

    return tmp_dir


def cleanup_repo(path: Path) -> None:
    """
    Safely delete a cloned repository directory.

    Args:
        path (Path): Path to the cloned directory
    """
    if path.exists():
        shutil.rmtree(path, ignore_errors=True)
