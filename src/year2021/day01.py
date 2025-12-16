# Problem statement: https://adventofcode.com/2021/day/1

day_title = "Sonar Sweep"


def part1(text_input: str) -> int:
    depths = [int(i) for i in text_input.split("\n")]
    return sum(a < b for a, b in zip(depths[:-1], depths[1:]))


def part2(text_input: str) -> int:
    depths = [int(i) for i in text_input.split("\n")]
    return sum(a < b for a, b in zip(depths[:-3], depths[3:]))


test_input = """199
200
208
210
200
207
240
269
260
263"""


def test_part1():
    assert part1(test_input) == 7


def test_part2():
    assert part2(test_input) == 5
