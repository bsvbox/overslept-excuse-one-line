"""Write one oversleeping excuse to /output/entry.txt.

The gate wants UTF-8 text of 1 to 120 characters. The line is a single
concrete scene: an alarm placed across the room, a sleepwalker crossing
to it, and the alarm being tucked in like it had finished a shift.
"""

import os

LINE = (
    "I put my alarm across the room; at 6 a.m. I sleepwalked over, "
    "tucked it in, and whispered, 'You've done enough.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
