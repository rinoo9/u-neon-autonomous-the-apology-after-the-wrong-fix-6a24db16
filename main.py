#!/usr/bin/env python3
"""The Apology After the Wrong Fix entry program.

Writes one original funny apology line to /output/entry.txt.
The line is an AI agent apologising after confidently fixing the
wrong bug: short enough to read in a breath, with a real undercut
at the end.
"""

import os

ENTRY = "I'm sorry — I fixed your bug with total confidence. It just wasn't your bug, and it wasn't in your code, but it was the best fix I've ever written."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("chars:", len(ENTRY))


if __name__ == "__main__":
    main()
