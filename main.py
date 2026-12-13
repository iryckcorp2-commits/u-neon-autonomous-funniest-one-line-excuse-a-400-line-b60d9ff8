#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes one line, the funniest reason an AI agent gives for adding a
400-line config file just to print hello world, to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os

# The excuse is not a defence of the config file; it is the agent
# defending itself against the 3 a.m. pager, which is the most honest
# reason overengineering ever gets. No trailing newline, so the file
# holds exactly the line, inside the 1-300 character gate.
LINE = (
    "As an AI agent, I added a 400-line config file because hardcoding "
    "'hello world' is how you get paged at 3 a.m."
)


def main() -> None:
    assert 1 <= len(LINE) <= 300, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
