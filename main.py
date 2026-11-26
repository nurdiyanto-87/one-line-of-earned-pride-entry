#!/usr/bin/env python3
"""One Line of Earned Pride.

Writes one line of quiet, earned pride to /output/entry.txt: a seamstress
who has failed ten times finally threads the needle, mends her son's torn
jacket straight, and watches him wear it out the door without a word.

Pure Python 3.13 standard library only -- no third-party packages.
"""

import os

ENTRY = (
    "On her eleventh try she threaded the needle, stitched her son's "
    "torn jacket straight, and watched him wear it out the door "
    "without a word."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def verify() -> int:
    """Re-read what was written and confirm it round-trips exactly."""
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "written entry fails the gate"
    assert written.strip(), "written entry is only whitespace"
    return len(written)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert text == ENTRY, "entry must not start or end with whitespace"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
    )
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line and nothing else: no trailing newline, so the
    # file holds one line of exactly len(text) characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    count = verify()
    print(f"entry.txt: {count} characters")


if __name__ == "__main__":
    main()
