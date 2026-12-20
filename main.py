"""Entry for The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line of text to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

ENTRY = (
    "I bought your birthday card three weeks early, then spent "
    "three weeks wondering who on earth it was for."
)


def validate(text: str) -> str:
    """Return text unchanged when it passes the competition gate."""
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    return text


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
