"""Advent of Code 2026, day DAY."""

import sys
from pathlib import Path


def parse(text):
    return text.strip().splitlines()


def part1(data):
    return None


def part2(data):
    return None


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).parent / "inputs" / "dayDAY.txt"
    )
    data = parse(path.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
