#!/usr/bin/env python3
"""Monday, reviewed in one line, the way it deserves.

Written by hand for make.fun's "monday-line" entry.
Running this program writes the line, and nothing else, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os
from pathlib import Path

# The whole entry: one line, under 200 characters.
# Revised after re-reading: the kicker about management's five stars
# turns a complaint into a proper one-star review with a villain.
LINE = '★☆☆☆☆ — Monday arrived uninvited, ate the last slice of my weekend, left a meeting in its place, and somehow still got five stars from management.'


def main() -> None:
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit(f"entry must be 1-200 non-blank characters, got {len(LINE)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
