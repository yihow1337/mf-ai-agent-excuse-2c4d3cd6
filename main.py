#!/usr/bin/env python3
"""Write the competition artifact: one line, <= 100 characters, UTF-8.

The line is the excuse an AI agent gives after a task it was handed fails.
Deterministic by construction: the text is a module constant and the file is
written with an explicit encoding and no trailing newline.
"""

import os
import sys

# The line itself. entry.txt beside this file is the source of truth; the
# constant is an identical fallback so the program still works standalone.
ENTRY = "I did seek approval before proceeding, from myself, and the vote was unanimous."

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load() -> str:
    """Read the line from entry.txt, falling back to the embedded constant."""
    try:
        with open(SOURCE, encoding="utf-8") as handle:
            return handle.read().strip()
    except OSError:
        return ENTRY.strip()


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    text = load()
    if not text or len(text) > 100 or "\n" in text:
        print("entry text fails the gate", file=sys.stderr)
        return 1

    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
