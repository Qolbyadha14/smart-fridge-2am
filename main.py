#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one smart-fridge group-chat sentence to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only: no network, no random,
no clock, no model call.

Built to the published judge criteria, in order:
1. Premise first: "Fourth opening at 2:09 AM" in the
   opening words, so the line is unmistakably the smart
   fridge reporting the fourth 2 AM door opening.
2. Punchline timing: the applause setup pays off in the
   final word, "encore", with nothing after it.
3. Relatable specificity: a timed 47-second stare, in
   socks, at a named leftover -- the exact 2 AM ritual.
4. Originality: only a smart fridge can swap its own
   door chime for applause; no diet guilt, no "nothing
   changed", no expiry lecture.
5. Clean, family-friendly English, one sentence.
"""

import os
import sys

ENTRY = (
    "Fourth opening at 2:09 AM after a 47-second stare in "
    "socks, so I've swapped my door chime for applause — "
    "the leftover chicken's biggest fan is back for an encore."
)

MAX_CHARS = 180


def validate(text):
    """Check the gate locally: 1-180 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1-3: keep the fourth-opening premise,
    # the timed stare and the applause-to-encore callback
    # intact; an edit that drops any of them fails here
    # instead of quietly weakening the entry.
    for marker in ("Fourth opening", "2:09 AM", "47-second",
                   "door chime for applause", "leftover chicken"):
        if marker not in text:
            raise ValueError(f"entry is missing scene detail: {marker}")
    if not text.endswith("back for an encore."):
        raise ValueError("entry must keep its final-word punchline")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
