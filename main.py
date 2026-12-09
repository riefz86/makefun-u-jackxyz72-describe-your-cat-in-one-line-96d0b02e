"""Describe Your Cat in One Line.

Writes one hand-written line describing the cat to /output/entry.txt:
a ginger tabby named Biscuit whose 4:12 a.m. door-headbutt ritual is
the whole cat — looks, behaviour and one small crime against sleep.
The line is 147 characters, well inside the 200-character limit.
"""

import os

LINE = (
    "Every morning at 4:12, my ginger tabby Biscuit headbutts the bedroom "
    "door open, yells once into the dark, and leaves \u2014 his shift done, mine ruined."
)


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, must be 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
