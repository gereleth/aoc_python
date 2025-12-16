# Problem statement: https://adventofcode.com/2021/day/6

from collections import Counter

day_title = "Lanternfish"


def fish_growth_day(counts: Counter[int]) -> Counter[int]:
    new_counts = Counter()
    for timer, count in counts.items():
        if timer == 0:
            new_counts[6] += count
            new_counts[8] += count
        else:
            new_counts[timer - 1] += count
    return new_counts


def part1(text_input: str, days=80) -> int:
    fish_counts = Counter(map(int, text_input.split(",")))
    for _ in range(days):
        fish_counts = fish_growth_day(fish_counts)
    return sum(fish_counts.values())


def part2(text_input: str) -> int:
    return part1(text_input, days=256)


test_input = """
3,4,3,1,2
""".strip("\n")


def test_part1():
    assert part1(test_input, days=18) == 26
    assert part1(test_input, days=80) == 5934


def test_part2():
    assert part1(test_input, days=256) == 26984457539
