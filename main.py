#!/usr/bin/env python3
"""Write one broken-resolution confession to /output/entry.txt."""

import os

ENTRY = "I resolved to practice Spanish daily; by January 3 my perfect streak was whispering 'mañana' to the Duolingo owl—who has stopped believing me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
