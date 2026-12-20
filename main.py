#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply — make.fun entry.

Writes one out-of-office auto-reply line to entry.txt.
"""

import os
from pathlib import Path

LINE = "Out of office until Thursday: I'm Juror #7, the judge confiscated my phone at 9:03 a.m., and if you need a character witness, call my boss — he'll lie."


def main() -> None:
    assert LINE.strip(), "LINE must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be a single line"
    assert 1 <= len(LINE) <= 200, f"LINE must be 1-200 chars, got {len(LINE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
