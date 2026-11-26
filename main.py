#!/usr/bin/env python3
"""make.fun entry: The Meeting That Should Have Been One Line
(meeting-one-line-B).

One original line that replaces an entire pointless meeting:
nobody in the room knows why they are there, but everyone is
afraid to be the first to leave. It kills the meeting because it
names the exact reason the meeting exists -- shared confusion plus
the fear of leaving first -- and anyone who has sat through one
recognises it instantly.

The script validates the line against the competition gate
(RULES.txt: /output/entry.txt must hold UTF-8 text of 1 to 200
characters, not only whitespace, a single line) and writes it out.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
LIMIT = 200


def build_line():
    """Return the meeting-killing line.

    The twist is the social trap: the meeting has no purpose, only
    an exit nobody dares to take first.
    """
    return (
        "Nobody in this meeting knows why we are here, but everyone "
        "is afraid to be the first to leave."
    )


def validate(line):
    """Check the entry against the sealed gate; exit if it fails."""
    problems = []
    if not line or not line.strip():
        problems.append("empty")
    if line != line.strip():
        problems.append("leading/trailing whitespace")
    if len(line) > LIMIT:
        problems.append("too long: %d chars" % len(line))
    if "\n" in line.strip():
        problems.append("not a single line")
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))


def run():
    line = build_line()
    validate(line)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    saved = OUT.read_text(encoding="utf-8")
    assert saved == line, "round-trip mismatch"
    print("Wrote %s (%d chars, %d chars of headroom)"
          % (OUT, len(saved), LIMIT - len(saved)))
    print(saved)


if __name__ == "__main__":
    run()
