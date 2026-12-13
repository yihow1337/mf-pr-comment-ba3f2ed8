#!/usr/bin/env python3
"""Emit the entry's one-line pull-request review comment.

The comment lives in entry.txt (the single source of truth); this program
copies it, byte for byte, into the competition output directory. Reading a
fixed sibling file makes every run produce identical bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def main() -> int:
    with open(SOURCE, "r", encoding="utf-8") as fh:
        comment = fh.read().strip("\n")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(comment + "\n")

    print(comment)
    print("chars: %d -> %s" % (len(comment), out_path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
