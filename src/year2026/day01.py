# Problem statement: https://adventofcode.com/2026/day/1

from collections import Counter

day_title = "Dusty Shed"


def part1(text_input: str) -> int:
    counter = Counter(int(i) for i in text_input.split())
    x, y, z = [key for key, _ in counter.most_common(3)]
    return x * y * z


def part2(text_input: str) -> int:
    counter = Counter(int(i) for i in text_input.split())
    x, y, z = [key for key, _ in counter.most_common()[-3:]]
    return x * y * z


test_input = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip()


def test_part1():
    assert part1(test_input) == 186276


def test_part2():
    assert part2(test_input) == 193050
