#!/usr/bin/env python3
"""Office One-Liner Open — make.fun entry.

Writes a single original joke about office life to /output/entry.txt.
The joke is held in JOKE so the program is deterministic: every run
produces the same one line, exactly as written below.
"""

import os
import sys

JOKE = (
    "My coworker's out-of-office says 'limited access to email' "
    "\u2014 office code for 'I saw your message and chose peace.'"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> int:
    text = JOKE.strip()

    if not text:
        print("error: joke is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: joke must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: joke is {len(text)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
