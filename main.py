#!/usr/bin/env python3
"""Late Line, Big Laugh.

Writes a single short line -- a funny excuse for being late to work --
to entry.txt inside the output directory the harness provides.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my alarm went off, I hit snooze, "
    "and my bed made me a counteroffer I couldn't refuse."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
