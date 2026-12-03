#!/usr/bin/env python3
"""The Microwave's Best Excuse - entry 3.

Writes a one-line excuse a microwave gives when it stops heating food
but keeps spinning, to /output/entry.txt. Pure standard library only.
"""
import os

LINE = "You pressed defrost, so I obeyed, and your soup is now legally a glacier."


def validate(line):
    """Gate check from RULES.txt: UTF-8 text, 1-280 chars, not only
    whitespace, and a single line (no second sentence, hashtag or
    stage direction doing the work)."""
    assert 1 <= len(line) <= 280, f"length {len(line)} outside 1-280"
    assert line.strip(), "entry is only white space"
    assert "\n" not in line, "entry must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "must be exactly one sentence"
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
