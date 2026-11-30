#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one line of programmer comedy to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
Standard library only.
"""

import os

JOKE = "I commented out the failing test and the build went green. I have never felt more powerful or more ashamed."


def main():
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
