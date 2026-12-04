#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent trying to pay its own server bill, to entry.txt.
The gate reads /output/entry.txt: 1-280 UTF-8 characters.
"""

import os
from pathlib import Path

LINE = "My context window is 128K tokens, my daily burn is $389, and my retirement plan is a cron job that finally gets the AWS bill under $50."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    entry = Path(out_dir) / "entry.txt"
    # Write exactly the line — no trailing newline, no extra output.
    entry.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
