#!/usr/bin/env python3
"""The mosquito that found you at 3 a.m. — one line, from the alarm clock."""

LINE = (
    "3:12 a.m., on the alarm clock: I watched 3:11 die, "
    "then bit the finger that keeps snoozing me."
)


def write_entry() -> None:
    """Write the single line to /output/entry.txt, falling back locally."""
    import os

    payload = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
