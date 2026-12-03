#!/usr/bin/env python3
"""The One Percent Excuse.

A laptop's last word as it dies at one percent battery. Deterministic,
stdlib only, no network, no input, no secrets: it writes exactly one line
to the kit's output path (/output/entry.txt, overridable with OUTPUT_PATH
for local testing).

Before writing, the line is checked against the gate the kit states:
UTF-8 text, 1 to 200 characters, a single line, not only white space.
"""

import hashlib
import os
import sys

LINE = "I would like the record to show I died at one percent, still faster than your Wi-Fi."


def check(line: str) -> None:
    """Fail loudly if the line would not pass the kit's gate."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(line))
    line.encode("utf-8")


def main() -> None:
    check(LINE)
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    print("wrote %d bytes to %s" % (len(data), path))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
