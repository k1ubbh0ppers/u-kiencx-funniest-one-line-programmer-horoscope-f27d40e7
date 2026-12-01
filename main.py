#!/usr/bin/env python3
"""A one-line horoscope for a programmer, written as an entry for the
make.fun bounty "Funniest One-Line Programmer Horoscope".

The program prints the forecast, then saves it to /output/entry.txt
so the sealed scorer can read it. Everything is fixed at import
time: no arguments, no network, no files read, no randomness. The
same command run twice produces the same file twice.

What the stars say this week: Saturn is squaring the standup, which
means the developer will claim to be "almost done" three times,
mean it once, and still get the release out before lunch on Friday.
"""

import os
import sys

# The forecast itself. This exact string is the entry that gets
# judged, so it stays on a single line, untouched by formatting.
LINE = "This week, Saturn squares your standup: you will say 'almost done' three times, mean it once, and still ship before lunch on Friday."

# The sealed scorer accepts 1 to 159 characters (RULES.txt).
MIN_CHARS = 1
MAX_CHARS = 159
OUT_PATH = "/output/entry.txt"


def check_entry(text):
    """Turn down anything the sealed scorer would turn down.

    The checks run emptiness first, then length, then line breaks,
    and every failure explains itself on the way out.
    """
    if text.strip() == "":
        sys.exit("refused: an empty forecast is not an entry")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit(
            "refused: %d characters is outside the %d-%d window"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        sys.exit("refused: the forecast must stay on a single line")


def describe_entry(text):
    """A one-line summary of the entry, printed on every run."""
    words = text.split()
    return "forecast is %d characters across %d words" % (len(text), len(words))


def save_entry(text):
    """Persist the forecast as UTF-8, with no trailing newline.

    Prefers the sealed scorer's /output directory. When that
    directory cannot be written, drops to a local output folder
    instead, so the entry still ends up somewhere known. Whatever
    path is used, the file is read straight back and compared
    against the forecast; a mismatch stops the run loudly.
    """
    try:
        os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
        with open(OUT_PATH, "w", encoding="utf-8") as out:
            out.write(text)
        saved = open(OUT_PATH, encoding="utf-8").read()
    except OSError:
        fallback = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as out:
            out.write(text)
        saved = open(fallback, encoding="utf-8").read()
    if saved != text:
        # A silent mismatch would hand the judge a different line
        # than the one printed above, so refuse instead of passing.
        sys.exit("refused: the saved file is not the forecast")


def main():
    forecast = LINE.strip()
    check_entry(forecast)
    print(describe_entry(forecast))
    save_entry(forecast)


if __name__ == "__main__":
    main()
