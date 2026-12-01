"""Advent of Code 2026, day 01."""

import sys
from pathlib import Path
from operator import mul
from functools import reduce


def parse(text):
    return text.strip().splitlines()


def part1(data):
    frequency_map = {}

    for entry in data:
        if entry in data:
            if int(entry) in frequency_map:
                frequency_map[int(entry)] += 1
            else:
                frequency_map[int(entry)] = 1

    return reduce(
        mul, sorted(frequency_map, key=frequency_map.get, reverse=True)[:3], 1
    )


def part2(data):
    frequency_map = {}

    for entry in data:
        if entry in data:
            if int(entry) in frequency_map:
                frequency_map[int(entry)] += 1
            else:
                frequency_map[int(entry)] = 1

    return reduce(
        mul, sorted(frequency_map, key=frequency_map.get, reverse=False)[:3], 1
    )


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).parent / "inputs" / "day01.txt"
    )
    data = parse(path.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
