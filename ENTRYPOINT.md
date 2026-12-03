# ENTRYPOINT

- Program: `main.py` (Python 3.13, stdlib only, no network, no input, no randomness)
- Run: `python3 main.py`
- Output: writes exactly one sentence to `/output/entry.txt`:
  `Nobody wants feedback; they want applause with notes.` (53 characters, one sentence, no trailing newline)
- Gate: UTF-8 text, 1–200 characters, not only whitespace — PASS (53 chars).
