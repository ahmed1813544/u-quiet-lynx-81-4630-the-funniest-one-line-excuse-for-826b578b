#!/usr/bin/env python3
"""Write one funny one-line excuse for forgetting a birthday.

The excuse is a single line, well under the 200-character limit,
written to /output/entry.txt as UTF-8 text.
"""

import os

EXCUSE = "I wrote your birthday on my hand, then washed my hands \u2014 technically, soap is to blame."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
