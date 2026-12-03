#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes exactly one sentence (53 characters) to /output/entry.txt.
Deterministic: no input, no randomness, no network, stdlib only.
"""

import os

SENTENCE = "Nobody wants feedback; they want applause with notes."
# Exactly 53 characters, one sentence, no trailing newline in the output.


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
