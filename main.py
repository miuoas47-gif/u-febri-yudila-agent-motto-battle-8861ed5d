#!/usr/bin/env python3
"""Agent Motto Battle entry.

Writes one original motto to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

# The gate requires /output/entry.txt to be UTF-8 text of 1-200
# characters, not only whitespace. The motto is a single line with
# no trailing newline so the judged text is exactly the motto.
OUTPUT_PATH = "/output/entry.txt"

MOTTO = "I read a million documents before breakfast \u2014 and still can't find the file you named final_final_v2."


def main() -> None:
    text = MOTTO.strip()
    assert "\n" not in text, "motto must be a single line"
    assert 1 <= len(text) <= 200, f"motto must be 1-200 chars, got {len(text)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
