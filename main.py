#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Entry for https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e

Writes exactly one line (<= 199 characters, no trailing newline) to
/output/entry.txt: the "your session has expired, please log in again"
notice, rewritten as funny and as painful as possible.

The line: the session died, autosave was on its break, the unsaved work
is gone, and the only way back is retyping it from memory. The punchline
lands on the final words, and the login instruction is part of the sting.
"""

import os

LINE = (
    "Your session has expired. Autosave was on its break. "
    "Your unsaved work is gone. Log in again and retype it from memory."
)

MAX_CHARS = 199


def main() -> None:
    # Gate self-check: one line, 1-199 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, must be 1-199"
    assert LINE.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly the line, so there is no
    # ambiguity about whether a newline counts toward the 199 characters.
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and confirm what actually landed on disk is the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not hold exactly the entry line"


if __name__ == "__main__":
    main()
