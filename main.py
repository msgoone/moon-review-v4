#!/usr/bin/env python3
"""Moon's Review of Earth — V4 entry.

Angle: the recession. The Moon drifts 3.8 cm farther from Earth every
year, so the review is framed as the slowest breakup in history —
4.5 billion years together, leaving at fingernail speed, unnoticed.
"""

LINE = (
    "4.5 billion years together and I'm leaving at 3.8cm a year. "
    "Slowest breakup in history. You still haven't noticed."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
