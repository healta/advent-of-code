"""Advent of Code 2026, day 03."""

import sys
from pathlib import Path


def parse(text):
    return text.strip().splitlines()


def part1(data):
    result = 0
    for row_num, row in enumerate(data):
        for cell_num, cell in enumerate(row):
            if cell == "#":
                for idx in range(cell_num + 1, len(row)):
                    if row[idx] == "#":
                        side_length = idx - cell_num
                        try:
                            if (
                                data[row_num + side_length][cell_num] == "#"
                                and data[row_num + side_length][idx] == "#"
                            ):
                                result += 1
                        except IndexError:
                            pass

    return result


def part2(data):
    return None


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).parent / "inputs" / "day03.txt"
    )
    data = parse(path.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
