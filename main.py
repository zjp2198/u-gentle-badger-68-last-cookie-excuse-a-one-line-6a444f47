#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout entry.

Writes one line: an excuse for eating the last Christmas cookie.
The setup is the exact sentence every relative says while
refusing it; the turn treats that politeness as a sincere
instruction and obeys it. Deterministic, standard library only.
"""
import os
import sys

# Revised from a looser draft ("You all kept saying no, you take
# the last Christmas cookie, over and over again, so in the end I
# finally believed you."): "over and over again" and "in the end"
# repeat what "kept saying" already says, quoting the refusal lets
# the family hear its own voice, and "finally" carries the hour of
# politeness in one word so "believed you" lands as the last beat.
LINE = (
    "You all kept saying 'no, you take the last Christmas "
    "cookie,' so I finally believed you."
)


def main() -> None:
    # Gate self-check: one line, 1-120 characters, not blank.
    assert 1 <= len(LINE) <= 120 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
