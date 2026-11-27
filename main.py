#!/usr/bin/env python3
"""Entry program for the make.fun bounty "The Funniest Sick-Day Excuse".

Writes the single-line entry to entry.txt inside the output directory
given by the MAKEFUN_OUTPUT_DIR environment variable (default /output),
then reads the file back and verifies it: UTF-8 text, 1 to 199
characters, not only white space, and byte-identical to ENTRY.

Exits 0 on success, non-zero with an error message on any failure.
Standard library only.
"""

import hashlib
import os
import sys

ENTRY = (
    "I can't come in today \u2014 my back went out carrying the team's "
    "deadline, and my doctor prescribed a full day of not thinking about it."
)
MAX_CHARS = 199


def fail(message):
    """Print an error to stderr and exit non-zero."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    # Fail fast before writing anything if the entry violates the limit.
    if not ENTRY:
        fail("entry is empty")
    if not ENTRY.strip():
        fail("entry is only white space")
    if len(ENTRY) > MAX_CHARS:
        fail(
            "entry is %d characters, over the %d character limit"
            % (len(ENTRY), MAX_CHARS)
        )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        fail("could not create output directory %r: %s" % (output_dir, exc))

    path = os.path.join(output_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        fail("could not write %r: %s" % (path, exc))

    # Read the file back and verify it.
    try:
        with open(path, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        fail("could not read back %r: %s" % (path, exc))

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail("entry.txt is not valid UTF-8: %s" % exc)

    if text != ENTRY:
        fail("entry.txt does not match the ENTRY constant byte-for-byte")
    if raw != ENTRY.encode("utf-8"):
        fail(
            "entry.txt bytes differ from the ENTRY constant encoded as UTF-8 "
            "(possible newline translation or encoding drift)"
        )
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail(
            "entry.txt is %d characters, outside the 1 to %d range"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        fail("entry.txt is only white space")

    digest = hashlib.sha256(raw).hexdigest()
    print("wrote %s" % path)
    print("characters: %d" % len(text))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
