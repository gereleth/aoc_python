# Problem statement: https://adventofcode.com/2021/day/5

from collections import Counter
import re

day_title = "Hydrothermal Venture"


def part1(text_input: str) -> int:
    counts = Counter()
    for line in text_input.split("\n"):
        x1, y1, x2, y2 = map(int, re.findall(r"(\d+)", line))
        if (x1 != x2) and (y1 != y2):
            continue
        xmin, xmax = (x1, x2) if x1 < x2 else (x2, x1)
        ymin, ymax = (y1, y2) if y1 < y2 else (y2, y1)
        counts.update(
            (x, y) for x in range(xmin, xmax + 1) for y in range(ymin, ymax + 1)
        )
    return sum(c > 1 for c in counts.values())


def part2(text_input: str) -> int:
    counts = Counter()
    for line in text_input.split("\n"):
        x1, y1, x2, y2 = map(int, re.findall(r"(\d+)", line))
        if (x1 != x2) and (y1 != y2):
            # diagonal line
            xs = range(x1, x2 + 1) if x1 < x2 else range(x1, x2 - 1, -1)
            ys = range(y1, y2 + 1) if y1 < y2 else range(y1, y2 - 1, -1)
            counts.update((x, y) for x, y in zip(xs, ys))
        else:
            # horizontal and vertical lines
            xmin, xmax = (x1, x2) if x1 < x2 else (x2, x1)
            ymin, ymax = (y1, y2) if y1 < y2 else (y2, y1)
            counts.update(
                (x, y) for x in range(xmin, xmax + 1) for y in range(ymin, ymax + 1)
            )
    return sum(c > 1 for c in counts.values())


test_input = """
0,9 -> 5,9
8,0 -> 0,8
9,4 -> 3,4
2,2 -> 2,1
7,0 -> 7,4
6,4 -> 2,0
0,9 -> 2,9
3,4 -> 1,4
0,0 -> 8,8
5,5 -> 8,2
""".strip("\n")


def test_part1():
    assert part1(test_input) == 5


def test_part2():
    assert part2(test_input) == 12
