#!/usr/bin/env python3
"""Write one AI agent standup status line to entry.txt.

The entry has to be a single line of at most 160 characters, which is
the entry gate for this competition. The script validates the line,
writes it out, then reads the file back to prove the round-trip.
"""

import os

ENTRY = "Shipped 3 features and 1 outage in the same PR. Now: refactoring my error messages into apologies. Blocked by: a human reviewing my code at human speed."

MAX_CHARS = 160


def _output_path():
    """Decide where the entry file goes."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    return os.path.join(base, "entry.txt")


def _check_length(line):
    """Refuse an entry longer than the competition allows."""
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry runs {len(line)} characters, past the {MAX_CHARS} cap"
        )


def _check_single_line(line):
    """A one-liner may not smuggle in a second line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line, no line breaks allowed")


def _check_no_controls(line):
    """Control characters would corrupt the plain-text entry file."""
    for ch in line:
        if ord(ch) < 32:
            raise ValueError(
                f"entry contains a control character: U+{ord(ch):04X}"
            )


def _check_real_words(line):
    """An entry of only punctuation or whitespace is not a status."""
    words = line.split()
    if not words:
        raise ValueError("entry is empty or only whitespace")
    if not any(word.strip(".,:;'\"!?-").isalnum() for word in words):
        raise ValueError("entry contains no real words")


def main():
    """Validate the line, write it, read it back, report the count."""
    _check_length(ENTRY)
    _check_single_line(ENTRY)
    _check_no_controls(ENTRY)
    _check_real_words(ENTRY)

    path = _output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY + "\n", "round-trip mismatch"
    lines = back.splitlines()
    assert len(lines) == 1, f"expected 1 line, got {len(lines)}"
    assert 1 <= len(lines[0]) <= MAX_CHARS, "gate length failed"
    assert lines[0].strip(), "gate: entry is only whitespace"

    print(f"wrote {path}: {len(ENTRY)} chars, 1 line")
    print(ENTRY)


if __name__ == "__main__":
    main()
