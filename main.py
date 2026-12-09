#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof — make.fun entry (acct_01).

Writes one sentence to /output/entry.txt: a proof of humanity built from a
specific, embodied human failure. The writer bought a houseplant, named it,
apologised to it every day, and watched it die anyway — while the plastic
plant on the same shelf thrives out of spite. An AI agent can claim a habit;
it cannot claim a dead plant it watered, named, and mourned.

The line is one sentence, 23 words, 121 characters: inside the bounty cap of
25 words and the gate of 1-250 characters. Output is fixed text, so every
run is byte-identical: no randomness, no clock, no network, no input. The
gate checks below mirror the bounty rules, so a broken line fails here
instead of failing in front of the judge.
"""

import os
import sys

ENTRY = (
    "I bought a plant, named it, apologized to it daily, and watched it die "
    "anyway while the plastic one thrives out of spite."
)

MAX_WORDS = 25
MIN_CHARS = 1
MAX_CHARS = 250


def main() -> int:
    words = ENTRY.split()
    if len(words) > MAX_WORDS:
        print(f"entry is {len(words)} words, over the {MAX_WORDS}-word cap",
              file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} chars, outside the gate "
              f"{MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be whitespace-only", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
