"""Typing dots, then nothing: one line, at most 140 characters.

A minute of dots, then silence; the microwave noodles at least beep
when they are finally ready.
"""

import os
from pathlib import Path

LINE = (
    "A full minute of typing dots for nothing? My noodles have been "
    "'almost ready' in the microwave longer, and at least they beep."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
