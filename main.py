#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one excuse for arriving late: a single sentence under 140
characters, funny on first read and still plausible enough that a real
person could say it walking through the door.

The program keeps a small hand-written shortlist of candidate excuses,
scores each one on a few plain signals (a surprise pivot, a concrete
image, no filler), picks the best-scoring line, validates it against
the gate (1-140 characters, one line, one sentence, not blank) and
writes it to /output/entry.txt.
"""

import os
import sys

# (line, surprise_words, concrete_image)
CANDIDATES = [
    (
        "Sorry I'm late \u2014 I got stuck behind a hearse and it felt rude to overtake.",
        ["hearse", "rude"],
        True,
    ),
    (
        "Sorry I'm late \u2014 my train arrived on time, so I assumed it was going the wrong way.",
        ["wrong way"],
        True,
    ),
    (
        "Sorry I'm late \u2014 the lift and I disagreed about which floor counts as the ground floor.",
        ["disagreed"],
        True,
    ),
]


def score(line, surprise_words, concrete_image):
    """Rank a candidate: surprise first, then a concrete image, then brevity."""
    points = 0
    lowered = line.lower()
    for word in surprise_words:
        if word in lowered:
            points += 3
    if concrete_image:
        points += 2
    # Shorter lines land harder; reward staying well under the cap.
    points += max(0, (140 - len(line)) // 20)
    # A single sentence ends with exactly one full stop.
    if line.count(".") == 1 and line.endswith("."):
        points += 1
    return points


def pick():
    ranked = sorted(
        CANDIDATES, key=lambda c: score(c[0], c[1], c[2]), reverse=True
    )
    return ranked[0][0]


def validate(line):
    if not line or not line.strip():
        raise ValueError("excuse is empty")
    if "\n" in line.strip():
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("excuse must be 1-140 characters, got %d" % len(line))
    if line.count(".") != 1:
        raise ValueError("excuse must be exactly one sentence")
    return line


def output_path():
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return override
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main():
    line = validate(pick())
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print("wrote %d chars to %s" % (len(line), path))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
