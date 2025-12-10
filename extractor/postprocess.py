# extractor/postprocess.py
from __future__ import annotations
import re

def _basic_cleanup(text: str) -> str:
    # normalize newlines and spaces
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    text = text.replace('\t', '    ')
    # kill trailing spaces on each line
    lines = [ln.rstrip() for ln in text.splitlines()]
    # remove leading/trailing completely empty lines
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def _format_python_code(text: str) -> str:
    """
    Very simple heuristic formatter for Python-like code.
    It:
      - adds blank lines before def/class blocks
      - indents lines after def/class / if __name__ == "__main__"
    """
    lines = [ln.rstrip() for ln in text.splitlines()]
    out: list[str] = []
    indent_level = 0

    for raw in lines:
        stripped = raw.strip()

        # keep empty lines
        if stripped == "":
            out.append("")
            continue

        # imports stay at top-level
        if stripped.startswith("import ") or stripped.startswith("from "):
            indent_level = 0
            out.append(stripped)
            continue

        # new function / class
        if stripped.startswith("def ") or stripped.startswith("class "):
            if out and out[-1] != "":
                out.append("")  # blank line before new block
            indent_level = 0
            out.append(stripped)
            indent_level = 1
            continue

        # if __name__ == "__main__":
        if stripped.startswith("if __name__"):
            if out and out[-1] != "":
                out.append("")
            indent_level = 0
            out.append(stripped)
            indent_level = 1
            continue

        # everything else: treat as inside current block
        out.append("    " * indent_level + stripped)

    return "\n".join(out).strip() + "\n"


def clean_code_text(raw_text: str, language: str = "python") -> str:
    """
    Cleanup + language-aware formatting.
    For now we focus on Python since that's what I'm using in class.
    """
    text = _basic_cleanup(raw_text)

    if language.lower() == "python":
        text = _format_python_code(text)

    return text




