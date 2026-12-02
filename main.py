"""Funniest One-Line Programmer Horoscope — make.fun entry.

The whole work is a single horoscope line for a programmer. The program
writes that line, and nothing else, to /output/entry.txt so the house
judge can read it. The line is deterministic: every run writes the
exact same text, so the two grading runs agree byte for byte.
"""

import os

# One line, a star-sign forecast for a programmer. It reads like a real
# horoscope until the last few words, when the joke turns on code review:
# the approval every developer dreams of, from a reviewer who clearly
# never read the diff.
LINE = (
    "Pisces: this week a stranger will approve your pull request in four "
    "minutes, and you will spend the rest of the day wondering what they "
    "didn't read."
)


def main() -> None:
    """Write the horoscope line to /output/entry.txt (no trailing newline)."""
    # The gate only accepts 1 to 159 characters: fail loudly here rather
    # than shipping an entry the judge never sees.
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, gate needs 1-159"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
