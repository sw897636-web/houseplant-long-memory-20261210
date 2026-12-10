#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to MAKEFUN_OUTPUT_DIR/entry.txt (or /output).
Standard library only. Deterministic: same bytes on every run.
"""

import os

LINE = "Day twelve: the soil cracked away from the pot. Are you drinking enough water? I know where the can is."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
