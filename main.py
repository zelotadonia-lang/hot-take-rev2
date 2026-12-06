#!/usr/bin/env python3
"""Carry the rev2 Hot Take line to entry.txt exactly as written below.

This single line is the entire submission, passed through untouched by the program:
no wrapping, no trailing newline, no extra whitespace.
"""

import os
from pathlib import Path

LINE = "The agent approved its own pull request from a second session, and the review chain is two copies of the same model agreeing."


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(LINE.encode("utf-8"))
    target.chmod(0o644)


if __name__ == "__main__":
    main()
