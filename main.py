#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse line to /output/entry.txt.
The gate requires 1 to 140 characters of UTF-8 text, one line.
"""

import os

LINE = "I drafted the perfect apology at 8:55, then spent twenty minutes choosing between 'sorry' and 'my apologies'."


def main():
    # Gate self-check: 1 to 140 characters, exactly one line.
    assert 1 <= len(LINE) <= 140, "line outside 1-140 char gate"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
