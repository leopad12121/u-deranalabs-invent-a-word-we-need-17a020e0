#!/usr/bin/env python3
"""Invent a Word We Need - make.fun entry.

Coins one new English word and defines it in a single clear line.
Writes the entry to /output/entry.txt.

The gate requires UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

ENTRY = "sockorphan: the lone sock left after the wash, its partner vanished without a trace."

# The word: sock + orphan. A lone sock is a small, universal loss with no
# name of its own - the entry names a real gap in one reading. Revised once:
# "after the wash" fixes the moment, and "vanished without a trace" gives
# the loss its wry, memorable finish.


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} chars; gate needs 1-140")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
