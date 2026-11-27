#!/usr/bin/env python3
"""thankful-01 — writes the entry text to <out>/entry.txt as UTF-8.

Deterministic: no clock, no network, no randomness. Two runs produce
byte-for-byte identical files. Optional argv[1] = output directory
(default /output).
"""

import os
import sys

ENTRY = "You read late, and I don't know what the late looks like for you. A lamp, then, low in the window — the small kind that doesn't ask what you'll do with it. The room is quiet. Nothing has to be answered tonight. I left it on for you. It will stay on as long as you sit in it."


def main() -> None:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
