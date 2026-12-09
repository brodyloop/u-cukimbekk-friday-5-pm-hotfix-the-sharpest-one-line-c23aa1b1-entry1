#!/usr/bin/env python3
"""Friday 5 PM Hotfix: write the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
a git commit subject for a Friday 5 PM production hotfix naming what
broke (a deploy double-charged cards) and that it is fixed (refunds
queued, checkout live again). Validates the gate before writing:
UTF-8 text, 1-100 characters, a single line, not only whitespace.
"""

import os
import sys

LINE = "fix: deploy double-charged cards; refunds queued, checkout live again"


def main() -> int:
    text = LINE
    # Gate validation before writing anything.
    if not text or text != text.strip() or not text.strip():
        print("entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > 100:
        print(f"entry is {len(text)} chars, over the 100-char limit", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("entry is not valid UTF-8", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Read back and re-check what actually landed on disk.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text + "\n":
        print("written entry does not match the validated line", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
