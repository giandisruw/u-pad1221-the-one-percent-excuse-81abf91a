#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line — the excuse a laptop gives as it dies at
one percent battery — to /output/entry.txt. Deterministic, no network,
no input, no secrets.
"""

import os

LINE = "One percent left, and I'm spending it telling you this was a group project and I did all the work."


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
