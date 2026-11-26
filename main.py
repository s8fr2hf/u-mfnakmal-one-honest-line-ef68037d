#!/usr/bin/env python3
"""Write the one honest line to /output/entry.txt.

Reads the line from entry.txt next to this script, validates it, and
writes exactly that line (plus a trailing newline) to /output/entry.txt,
creating the output directory if needed. Deterministic: two runs produce
byte-identical output.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    out_dir = "/output"
    dst = os.path.join(out_dir, "entry.txt")

    # The competition requires a single line of 1-200 characters.
    with open(src, "r", encoding="utf-8") as f:
        line = f.read().strip()
    if not (1 <= len(line) <= 200):
        sys.exit("entry.txt must be 1-200 characters, got %d" % len(line))

    os.makedirs(out_dir, exist_ok=True)
    # Write the validated line itself (not a raw copy) so the output is
    # byte-identical on every run, whatever whitespace entry.txt carries.
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(dst, 0o644)
    print("Wrote one honest line to " + dst)


if __name__ == "__main__":
    main()
