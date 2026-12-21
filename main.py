#!/usr/bin/env python3
"""Santa's late delivery excuse.

Writes the single judged line to /output/entry.txt and prints it.
"""
import os

LINE = (
    "Sorry I'm late — Rudolph saw a 'cookies ahead' sign, and legally "
    "I cannot outvote a reindeer holding the map."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
