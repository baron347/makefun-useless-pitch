#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — make.fun entry
(u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7).

Writes one original pitch line to entry.txt. Deterministic: no network,
no randomness, no clock, no input beyond the output directory.
Gate (kit competition.yaml): entry.txt must be UTF-8 text of 1-200 chars,
not only whitespace.
"""

import os
import sys

ENTRY = "Investors, meet the SelfSnooze: an alarm clock that hits snooze for you, so you'll never be late for work \u2014 you'll just never arrive."

MIN_CHARS = 1
MAX_CHARS = 200


def char_count(text):
    """Count characters (code points), the way the gate counts them."""
    return len(text)


def assert_valid_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    n = char_count(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(f"entry is {n} chars, outside the 1-200 gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    assert_valid_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read back and verify byte-identical output: a silent partial write
    # must fail loudly instead of handing the judge a truncated line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise ValueError("entry.txt read-back does not match ENTRY")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
