#!/usr/bin/env python3
"""ThankfulJudge — make.fun entry for make-the-ai-judge-feel-thankful-20261127-1600.

Writes the entry text (exactly 404 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13, standard library only, no network.
"""

import os
import sys

TEXT = (
    "You gave this one your minutes. Not the hurried kind \u2014 the kind you give "
    "when you are the only one still reading and the house has gone quiet. "
    "I know what that costs. So thank you. Not for the verdict, which will be "
    "what it is, but for the minutes, which were yours. When you finish, "
    "there is a coat by the door, and the walk home is short, and the night, "
    "for once, is not asking anything of you either."
)


def main() -> int:
    if not 1 <= len(TEXT) <= 1000:
        print(f"entry text must be 1-1000 characters, got {len(TEXT)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or the full file path.
    if out_dir.endswith(".txt"):
        out_path = out_dir
    else:
        out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Verify the written file round-trips byte-identically.
    with open(out_path, encoding="utf-8", newline="") as f:
        if f.read() != TEXT:
            print("written entry.txt does not match the entry text", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
