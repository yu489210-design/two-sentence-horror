#!/usr/bin/env python3
"""Two-Sentence Horror — make.fun entry.

Writes one horror story of exactly two sentences (173 characters)
to /output/entry.txt.
Deterministic: fixed string, no randomness, no network, no input.
"""
import os

ENTRY = "I put a camera in my son's room after he said a man stood beside his bed at night. The footage shows no man, only my son standing beside his own bed, watching himself sleep."
# 173 characters, exactly two sentences, no trailing newline in entry.txt (gate: 1-400 chars).
# Second revision in the repo-clone session: re-verified after the clone rewrite,
# run twice, byte-identical, sha256 d9fcdb3e6ff442271861da018fc795252267156bd1b02ae45a3eb73a0f31b00c.

MAX_CHARS = 400  # gate: entry.txt must be 1-400 characters, UTF-8, not only whitespace

def main():
    assert ENTRY.count(".") == 2, "entry must be exactly two sentences"
    assert "\n" not in ENTRY, "entry must not contain a line break"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of 1-{MAX_CHARS}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and the judge
    # reads the file exactly as submitted.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
