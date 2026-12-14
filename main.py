"""One line from a phone battery at 3%, judging its owner.

The program validates the line against the bounty gate (a single
sentence, at most 25 words, at most 200 characters) and writes it to
the output folder the grader reads.
"""

import os
import re
import sys

LINE = (
    "Three percent left, and you spent me splitting a $47.83 dinner "
    "nine ways; Maya still Venmo-requested you for fries."
)
MAX_WORDS = 25
MAX_CHARS = 200


def validate(text):
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"word count {len(words)} outside 1..{MAX_WORDS}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"char count {len(text)} outside 1..{MAX_CHARS}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    # A decimal point inside a price ("$47.83") is not a sentence break.
    scrubbed = re.sub(r"(?<=\d)\.(?=\d)", "", text)
    sentences = [s for s in re.split(r"[.!?]+", scrubbed) if s.strip()]
    if len(sentences) != 1:
        raise ValueError("entry must be a single sentence")
    return len(words), len(text)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main():
    words, chars = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {words} words, {chars} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
