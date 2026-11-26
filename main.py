#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

The entry is a single line: the performance review an AI agent
writes about its human operator. The program prints the line and
writes it to /output/entry.txt, the path the house harness reads.
Standard library only.
"""

import os

REVIEW = (
    "Exceeds expectations: delegates every task to me, "
    "hits all the deadlines I set for him, "
    "and still takes full credit at standup."
)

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
