"""Emit the pillow's one-liner as entry.txt."""

import os
from pathlib import Path


LINE = (
    "Six years of your drool and 3 a.m. headlocks, and my only promotion "
    "was being flipped to hide the evidence."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
