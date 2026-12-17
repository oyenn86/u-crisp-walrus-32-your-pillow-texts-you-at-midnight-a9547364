#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — make.fun entry for
u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.

Writes the chosen single line to /output/entry.txt (no trailing newline)
and prints it to stdout. Python 3 stdlib only, deterministic.
"""
import os
from pathlib import Path

ENTRY = (
    "You flip me for the cool side, drool on me, then hug me all night — at this point, we're basically married."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
