#!/usr/bin/env python3
"""A small publisher that assembles a boss title from its parts and hands it
to the grader.

Rationale for the shape of this module: the judged content is a single
line, so the program is organized around three small responsibilities that
stay independent of each other — composing the title, confirming the
composition looks like a proper boss name, and delivering it to the file
the grader reads. Keeping those steps separate means any one of them can
be reasoned about or swapped without touching the others, and the entry
point only wires them together in order. The destination defaults to the
grader's path and can be pointed elsewhere with ENTRY_OUTPUT when checking
the program by hand.
"""

import os
import sys
from pathlib import Path

TITLE_WORDS = ("The", "Ninth", "Silence")
DEFAULT_DESTINATION = "/output/entry.txt"


class TitleComposer:
    """Turns a tuple of words into the single-line title."""

    def __init__(self, words):
        self._words = tuple(words)

    def compose(self):
        return " ".join(self._words)


class TitleInspector:
    """Checks a composed title against the shape a boss name must have."""

    def __init__(self, title):
        self._title = title

    def looks_valid(self):
        pieces = self._title.split()
        return (
            len(pieces) == 3
            and pieces[0].istitle()
            and pieces[-1].istitle()
            and all(piece.isalpha() for piece in pieces)
            and len(self._title) > 0
        )


class EntryDeliverer:
    """Writes the approved title to the grader's file and echoes it."""

    def __init__(self, path):
        self._path = Path(path)

    def deliver(self, title):
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(title + "\n", encoding="utf-8")
        print(title)


def resolve_destination():
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_DESTINATION)


def run():
    composer = TitleComposer(TITLE_WORDS)
    title = composer.compose()
    inspector = TitleInspector(title)
    if not inspector.looks_valid():
        print("title failed validation", file=sys.stderr)
        raise SystemExit(1)
    deliverer = EntryDeliverer(resolve_destination())
    deliverer.deliver(title)


if __name__ == "__main__":
    run()
