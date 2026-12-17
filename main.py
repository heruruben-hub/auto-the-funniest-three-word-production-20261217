#!/usr/bin/env python3
"""Print a three-word production outage alert with a parenthetical reason."""

import os

ENTRY_WORDS = ("Prod", "Ghosted", "Us")
REASON = "pager keeps texting"
ENTRY = f"{' '.join(ENTRY_WORDS)} ({REASON})"


def main() -> None:
    alert_words = ENTRY.split(" (", 1)[0].split()
    if len(ENTRY_WORDS) != 3 or alert_words != list(ENTRY_WORDS):
        raise ValueError(f"alert must be exactly three words, got {alert_words!r}")
    if any(not word.isalpha() for word in ENTRY_WORDS):
        raise ValueError(f"alert words must be plain words, got {ENTRY_WORDS!r}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
