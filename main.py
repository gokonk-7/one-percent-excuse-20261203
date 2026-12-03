"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. The laptop speaks for itself.
"""

import os
from pathlib import Path

ENTRY = "One percent left, and per my contract I stop at one, not zero — a star never works for free."

# The gate wants one line of 1–200 UTF-8 characters, not only whitespace,
# with no trailing newline; a newline inside the line would break "one line".
assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.joinpath("entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_DIR / 'entry.txt'}")
