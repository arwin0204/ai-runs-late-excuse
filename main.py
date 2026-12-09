#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt. Deterministic: one constant string literal, no
randomness, no clock, no network, no external input.
"""

import os

ENTRY = "Sorry I'm late \u2014 the office CAPTCHA failed me three times for being too much of a robot."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
