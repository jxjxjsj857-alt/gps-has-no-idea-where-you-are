#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — writes one original GPS one-liner to
/output/entry.txt.

The joke: a navigation unit, lost, keeps its calm helpful voice and
announces the next turn with total confidence anyway. The laugh comes from
the situation itself (being lost) and the machine's cheerful confidence,
not from the well-worn "recalculating" gag.
"""

import os

LINE = (
    "In 500 feet, turn right. I have no idea what's over there, "
    "but I am going to say it with total confidence."
)

EXPECTED_LENGTH = 106
OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line and "\r" not in line, "line must be exactly one line"
    assert len(line) == EXPECTED_LENGTH, (
        f"line is {len(line)} chars, expected {EXPECTED_LENGTH}"
    )
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    # The line is one spoken GPS instruction: "In 500 feet, turn right"
    # is the unit's own voice, and the second sentence is its confession,
    # delivered with the same calm confidence. No trailing newline, so the
    # file holds exactly the line the judge reads.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        assert f.read() == line, "output file does not round-trip exactly"
    print(line)


if __name__ == "__main__":
    main()
