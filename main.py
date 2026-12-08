#!/usr/bin/env python3
"""Write one funny sentence in the voice of a leftover pizza slice.

Deterministic: no randomness, no network, no wall clock. The text is a
fixed literal; the program only writes it to /output/entry.txt.
"""

import os

ENTRY = (
    "I've spent three days rehearsing my best angle in this box, and when "
    "that fridge door opens, I'm going to look so good they'll call it "
    "lunch, not leftovers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
