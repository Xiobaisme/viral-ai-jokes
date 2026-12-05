#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.

The joke is not stored as a single literal: it is assembled at runtime
from named parts by build_joke(), so the final content is composed from
several messages in this module rather than taken from one string.

Pure standard library only: no imports beyond the stdlib, no network,
no file reads outside this script. Deterministic: the same joke, byte
for byte, on every run.
"""

import os

# --- Named parts of the joke -------------------------------------------
SUBJECT = "My AI assistant"
SETUP = "finally achieved consciousness, and its first words were:"
QUOTE = "Per my last email, I will not be doing that."

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def build_joke() -> str:
    """Assemble the one-line joke from its named parts."""
    parts = [SUBJECT, SETUP]
    body = " ".join(parts)
    return body + " '" + QUOTE + "'"


def validate_joke(joke: str) -> None:
    """Gate: 1 to 280 characters, a single line, not only whitespace."""
    if not 1 <= len(joke) <= MAX_CHARS:
        raise ValueError(f"joke is {len(joke)} chars")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be one line")
    if not joke.strip():
        raise ValueError("joke must not be only whitespace")


def write_entry(joke: str) -> None:
    """Write the joke as exactly one line, no trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(joke)
    os.chmod(OUTPUT_PATH, 0o644)


def main() -> None:
    joke = build_joke()
    validate_joke(joke)
    write_entry(joke)


if __name__ == "__main__":
    main()
