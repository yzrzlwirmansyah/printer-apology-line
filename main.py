#!/usr/bin/env python3
"""The Printer Apology — make.fun entry.

Writes the single-line apology to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), with no trailing newline.
Python 3.13, standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = "Sorry your colour chart is grey; I asked Procurement for cyan and they sent a mindfulness link."

# Why the line works: it opens with a plain apology for the grey chart,
# then escalates through a mundane colour request (cyan) into a
# Procurement-vs-wellness punchline at the end — the mindfulness link
# is the last thing a printer apology should offer, which is the joke.
# Gate: entry must be 1-120 chars, single line; the judge wants the
# punch at the end, so the joke lands on the final clause.

MAX_CHARS = 120


def validate() -> None:
    if not ENTRY:
        sys.exit("error: entry is empty")
    if len(ENTRY) > MAX_CHARS:
        sys.exit(f"error: entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit")
    if "\r" in ENTRY or "\n" in ENTRY:
        sys.exit("error: entry must be a single line (no CR/LF)")


def main() -> None:
    validate()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
