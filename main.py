#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — writes one sales line to /output/entry.txt.

Program harness: program/v1. The entrypoint creates the output directory
first, clears only its contents, then writes exactly one line of UTF-8
text (1-199 characters) to entry.txt.
"""

import os
import shutil

LINE = "Vampire, 400 years dodging the sun — SPF 50 finally lets you get a tan: one beach day, $9.99, and the sun rises in an hour."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        raise ValueError("entry line must be 1-199 non-whitespace characters")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
