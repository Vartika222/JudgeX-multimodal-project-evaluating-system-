from pathlib import Path
from typing import str

from pptx import Presentation


def extract_ppt_text(ppt_path: Path) -> str:
    prs = Presentation(str(ppt_path))
    text_blocks = []

    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                t = shape.text.strip()
                if t:
                    text_blocks.append(t)

    return "\n".join(text_blocks)[:8000] or "No readable text extracted."
