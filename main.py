#!/usr/bin/env python3
"""Entry program for the make.fun "One-Line Memecoin Pitch" bounty.

The program produces one text artifact: a single-line pitch for a made-up
memecoin, written to ``entry.txt`` inside the output directory named by
``MAKEFUN_OUTPUT_DIR`` (falling back to ``OUT`` and then ``/output``).

Runs are fully deterministic: stdlib only, no network, no randomness, and
the only file touched is the single entry.txt the bounty gate reads.
"""

import os
import sys

# The pitch itself: an invented coin, pitched with a straight face.
COIN_PITCH = "ProcrastiCoin launches tomorrow — it's been launching tomorrow since 2021."

MAX_PITCH_CHARS = 160


def build_entry() -> str:
    """Return the entry text after checking it against the bounty gate."""
    line = COIN_PITCH
    if not line.strip():
        raise ValueError("entry text must contain non-whitespace characters")
    if len(line) > MAX_PITCH_CHARS or len(line) < 1:
        raise ValueError(
            "entry text must be 1-160 characters; got %d" % len(line)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry text must fit on one line")
    return line


def resolve_output_dir() -> str:
    """Pick the output directory from the environment, in priority order."""
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        os.environ.get("OUT"),
    ):
        if candidate:
            return candidate
    return "/output"


def emit(text: str, directory: str) -> str:
    """Write ``text`` to ``entry.txt`` in ``directory`` and return its path."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return target


def run() -> int:
    text = build_entry()
    destination = emit(text, resolve_output_dir())
    print("entry written to %s (%d chars)" % (destination, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(run())
