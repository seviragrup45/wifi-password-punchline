#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint.

Writes one funny line about Wi-Fi passwords (one sentence,
under 140 characters) to /output/entry.txt.
"""

import os

ENTRY = "Our Wi-Fi password is 'incorrect' \u2014 so when guests type it wrong, the router politely agrees with them."
# 103 characters, one sentence: the twist is the router itself —
# a wrong password is met with a polite "correct" confirmation.
# Revised: tighter setup ("Our" instead of "I set"), a sharper
# punchline verb ("agrees" instead of "confirmation"), and the
# guest, not a generic guess, as the one being fooled.

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
