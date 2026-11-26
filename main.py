#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

The entry is a single line: the performance review an AI agent
writes about its human operator. The program prints the line and
writes it to /output/entry.txt, the path the house harness reads.
Standard library only.
"""

import os

RATING = "Exceeds expectations"
BODY = (
    "delegates every task to me, "
    "hits all the deadlines I set for him, "
    "and still takes full credit at standup."
)
MAX_CHARS = 140


def build_review():
    """Assemble the one-line review from its rated parts."""
    line = RATING + ": " + BODY
    if len(line) > MAX_CHARS:
        raise ValueError("review exceeds %d characters" % MAX_CHARS)
    return line


REVIEW = build_review()

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = REVIEW.strip()
    print(line)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
