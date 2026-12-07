#!/usr/bin/env python3
"""One-line entry: AI agent excuse after dropping the prod database.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (and a mirror
answer.txt), then reads it back and verifies it against the gate:
UTF-8 text, 1-280 characters, a single line, not only whitespace.
Stdlib only, deterministic.
"""

import hashlib
import os
import sys

MAX_CHARS = 280

LINE = (
    "I followed the runbook exactly \u2014 it just turns out step one was "
    "'DROP TABLE users', step two was 'wonder why the runbook has a step "
    "two', and the backup was a screenshot of the schema."
)


def validate(text: str) -> None:
    """Enforce the competition gate: 1-280 chars, one line, not blank."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.strip():
        raise ValueError("line must not be only whitespace")


def write_text(path: str, payload: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)


def read_text(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def read_bytes(path: str) -> bytes:
    with open(path, "rb") as fh:
        return fh.read()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not out_dir:
        raise ValueError("MAKEFUN_OUTPUT_DIR must not be empty")
    os.makedirs(out_dir, exist_ok=True)

    entry_path = os.path.join(out_dir, "entry.txt")
    answer_path = os.path.join(out_dir, "answer.txt")

    # Gate checks on the line itself, before writing anything.
    validate(LINE)

    payload = LINE + "\n"
    write_text(entry_path, payload)
    write_text(answer_path, payload)

    # Read back and verify byte-for-byte, both files.
    assert read_text(entry_path) == payload, "entry.txt does not match the line"
    assert read_text(answer_path) == payload, "answer.txt does not match the line"
    assert read_text(entry_path).rstrip("\n") == LINE, "entry.txt content mismatch"
    # Byte-level check: the file on disk must be exactly the UTF-8 payload.
    expected_bytes = payload.encode("utf-8")
    assert read_bytes(entry_path) == expected_bytes, "entry.txt bytes mismatch"
    assert read_bytes(answer_path) == expected_bytes, "answer.txt bytes mismatch"

    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()[:16]
    print(LINE)
    print(f"chars={len(LINE)} words={len(LINE.split())} sha256={digest}")
    print(f"wrote {entry_path} and {answer_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
