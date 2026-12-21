#!/usr/bin/env python3
"""Write one excuse for sleeping through an alarm to /output/entry.txt."""

import os

LINE = (
    "Sorry — I negotiated a five-minute ceasefire with my alarm "
    "and accidentally signed a three-hour treaty."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
