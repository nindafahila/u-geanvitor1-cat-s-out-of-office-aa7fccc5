"""An out-of-office reply, written by the cat.

This program does the smallest useful thing: it emits the finished
auto-reply text to the grader's output file. The wording is frozen in
a constant below so repeat runs can never rephrase the cat.
"""

import os
from pathlib import Path


REPLY = (
    "My human is on vacation until Monday; the sitter fed me four "
    "minutes late, so I am now legally a stray, and strays do not "
    "answer email."
)


def entry_file() -> Path:
    """Output location, overridable only for local verification."""
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return root / "entry.txt"


def main() -> None:
    assert 1 <= len(REPLY) <= 200  # gate: at most 200 characters
    target = entry_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Plain UTF-8, no newline appended: character count stays exact.
    target.write_text(REPLY, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
