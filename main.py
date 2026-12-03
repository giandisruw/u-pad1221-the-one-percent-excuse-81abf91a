"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at one
percent battery. Stdlib only, deterministic, no network, no input,
no secrets. The line is a fixed constant baked into this file.

Output: /output/entry.txt (override with ENTRY_OUTPUT only for local
testing; the grader runs with the default).
"""

import hashlib
import os
import sys
from pathlib import Path

# The excuse, spoken by the laptop in its last breath: it warned the
# user at eighty, sixty and twenty percent, was ignored every time,
# and now, at one percent, it returns the favor.
LINE = "You ignored me at eighty, sixty, twenty. At one, I return the favor."

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate failed: length {len(text)} not in 1-200")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")
    if not text.strip():
        raise SystemExit("gate failed: entry must not be whitespace-only")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    check_gate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = (LINE + "\n").encode("utf-8")
    OUTPUT_PATH.write_bytes(data)
    # Round-trip check: what landed on disk must be exactly what we
    # intended, byte for byte, or the run is a failure, not a success.
    if OUTPUT_PATH.read_bytes() != data:
        raise SystemExit("gate failed: written file does not match entry")
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {OUTPUT_PATH}")
    print(f"chars: {len(LINE)}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
