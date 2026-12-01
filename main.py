#!/usr/bin/env python3
"""One-line programmer horoscope.

Writes a single-line horoscope for a programmer to /output/entry.txt.
Deterministic, no network, no environment access, no dynamic code.
"""

import os

HOROSCOPE = (
    "The stars say your 'quick question' in standup will last 45 minutes "
    "\u2014 and the answer was in the README the whole time."
)

# The gate requires 1-159 characters, non-blank. Fail loudly if violated.
assert 1 <= len(HOROSCOPE) <= 159, "horoscope out of gate range"
assert HOROSCOPE.strip(), "horoscope must not be blank"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)
    print(HOROSCOPE)


if __name__ == "__main__":
    main()
