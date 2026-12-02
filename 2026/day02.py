"""Advent of Code 2026, day 02."""

import sys
from pathlib import Path

waypoints = "roygbv"


def parse(text):
    return text.strip().splitlines()


def part1(data):
    program = data[0]
    current_position = 0
    result = 0

    for instruction in program:
        position = waypoints.find(instruction)

        distance = (position - current_position) % len(waypoints)

        if distance == 0:
            distance = len(waypoints)

        result += distance
        current_position = position

    return result


def part2(data):
    program = data[0]
    result = 1  # no pre-move for first position

    for i in waypoints:
        result += 6 * program.count(i) - 1

    return result


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).parent / "inputs" / "day02.txt"
    )
    data = parse(path.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
