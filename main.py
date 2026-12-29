#!/usr/bin/env python3
"""Print the umbrella's one-sentence excuse and save it to /output/entry.txt."""

from pathlib import Path

SENTENCE = (
    "After a hundred drizzles of bending backwards for you, I took that gust "
    "outside your meeting as permission to finally do it literally."
)
EXPECTED_LENGTH = 134
MAX_LENGTH = 200
OUTPUT_PATH = Path("/output/entry.txt")


def validate(sentence: str) -> None:
    """Guard the contest rules: one line, one sentence, at most 200 chars."""
    if sentence != sentence.strip() or "\t" in sentence or "  " in sentence:
        raise ValueError("entry must have no stray or doubled whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if len(sentence) > MAX_LENGTH:
        raise ValueError(f"entry is {len(sentence)} chars, over the {MAX_LENGTH} limit")
    if len(sentence) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry length changed: expected {EXPECTED_LENGTH}, got {len(sentence)}"
        )
    if not sentence.endswith("."):
        raise ValueError("entry must end with a full stop")
    if sentence.count(".") != 1:
        raise ValueError("entry must be exactly one sentence (one full stop)")
    if any(mark in sentence for mark in "!?"):
        raise ValueError("entry must not contain extra sentence terminators")


def main() -> None:
    validate(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE + "\n", encoding="utf-8")
    # Read back so a truncated or altered write fails loudly instead of
    # silently submitting something different from what was printed.
    if OUTPUT_PATH.read_text(encoding="utf-8") != SENTENCE + "\n":
        raise OSError(f"{OUTPUT_PATH} does not contain the exact entry")
    print(SENTENCE)


if __name__ == "__main__":
    main()
