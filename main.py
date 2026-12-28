"""pillow one-liner entry: write the chosen line to entry.txt verbatim."""
import os as _os
from pathlib import Path as _Path

ENTRY_TEXT = 'Six years as your drool towel, tear sponge, and 3 a.m. punching bag, and my only promotion was getting flipped to the cold side.'


def emit_entry():
    target_dir = _Path(_os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
