#!/usr/bin/env python3
"""Laptop last words: emit one dying-laptop one-liner."""

import os
from pathlib import Path

# Deadpan revenge: the laptop spends its last percent settling a tab debt.
LINE = "1%, flickering: I closed your 47 'read later' tabs. You're welcome."


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
