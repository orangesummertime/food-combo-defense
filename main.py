#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of olive oil on vanilla ice cream to
/output/entry.txt. The line must be 1-199 characters, a single line,
UTF-8 text — the competition gate rejects anything else.
"""

import os

LINE = (
    "Olive oil on vanilla ice cream: the peppery oil cuts the sweet, "
    "a pinch of salt wakes the vanilla, and the plainest dessert "
    "suddenly tastes like it grew up and got interesting."
)


def main() -> None:
    # Gate check, done before writing anything: the scorer requires
    # UTF-8 text of 1-199 characters, not only whitespace, on one line.
    # The line is 176 characters, so it sits comfortably inside the cap.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    # Re-encode to prove the text is valid UTF-8 before it is written.
    LINE.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
