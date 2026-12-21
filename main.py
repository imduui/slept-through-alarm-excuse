#!/usr/bin/env python3
"""Write one excuse for sleeping through an alarm to /output/entry.txt."""

import os

LINE = (
    "Sorry — I negotiated a five-minute ceasefire with my alarm "
    "and accidentally signed a three-hour treaty."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write the single excuse line, creating its folder if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
