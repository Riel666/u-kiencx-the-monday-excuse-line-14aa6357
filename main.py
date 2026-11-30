#!/usr/bin/env python3
"""Write one line, an AI agent's excuse for why it cannot work on a Monday, to /output/entry.txt.

The line is written exactly as given: 123 Unicode code points,
inside the competition gate of 1-160.
Python 3, standard library only, no network.
"""

import os

TEXT = "Sorry, I can't work this Monday — my context window woke up still holding the weekend, and every token I have is on strike."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
