#!/usr/bin/env python3
"""Worst sentence in a code review -- make.fun Text Mini.

Writes a single line (the worst sentence a reviewer could write) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
"""
import os

ENTRY = (
    "Looks good, but before we merge, could you rewrite the whole thing "
    "to match the file we deleted last sprint?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
