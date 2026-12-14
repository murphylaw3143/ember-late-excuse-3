#!/usr/bin/env python3
"""Ember Late Excuse 3 — one-line excuse for being late.

Writes ONE funny line to /output/entry.txt for the make.fun bounty
"One Line: The Funniest Excuse for Being Late".
Gate: UTF-8 text, 1 to 200 characters, not only whitespace, one line.
The output directory itself is never removed (grader mount point);
only entry.txt inside it is written.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my GPS said 'recalculating' so disappointedly "
    "that I pulled over to apologize to it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE == LINE.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.encode("utf-8").decode("utf-8") == LINE, "entry must be UTF-8"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
