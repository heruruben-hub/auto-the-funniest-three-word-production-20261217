#!/usr/bin/env python3
"""Print a three-word production outage alert with a parenthetical reason."""

import os

ENTRY = "Prod Ghosted Us (pager keeps texting)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
