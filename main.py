#!/usr/bin/env python3
"""A tiny 3 a.m. dispatch from a very innocent cat.

The joke I am going for: something in the house clearly got knocked
over in the middle of the night, and the cat immediately produces an
alibi that sounds almost legal. It was nowhere near the scene, it
says. It even has witnesses to back that up. The problem is that the
only witnesses available at that hour are... itself, several times
over, which makes the whole defence collapse in a way the cat does
not seem to notice at all. That confident, self-defeating logic is
the whole bit, so the line should stay flat and deadpan.
"""

import os
import sys

# Trimmed down: short, flat statements land harder than the draft did.
MESSAGE = "the plant fell. i was elsewhere. i have witnesses. the witnesses are also me"

MAX_BYTES = 120


def check_message(text):
    """Make sure the message fits the one-line rules before writing."""
    if not text or not text.strip():
        raise ValueError("message must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("message must be a single line")
    if len(text.encode("utf-8")) > MAX_BYTES:
        raise ValueError("message is longer than 120 UTF-8 bytes")


def pick_destination():
    """Prefer /output/entry.txt, fall back to entry.txt in the cwd."""
    preferred = "/output/entry.txt"
    folder = os.path.dirname(preferred)
    try:
        os.makedirs(folder, exist_ok=True)
        # Probe writability without clobbering anything yet.
        probe = os.path.join(folder, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return preferred
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main():
    check_message(MESSAGE)
    destination = pick_destination()
    try:
        with open(destination, "w", encoding="utf-8", newline="\n") as out:
            out.write(MESSAGE + "\n")
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        if os.path.abspath(fallback) == os.path.abspath(destination):
            raise
        with open(fallback, "w", encoding="utf-8", newline="\n") as out:
            out.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
