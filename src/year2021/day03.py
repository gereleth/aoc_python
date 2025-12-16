# Problem statement: https://adventofcode.com/2021/day/3

from collections import Counter

day_title = "Binary Diagnostic"


def part1(text_input: str) -> int:
    gamma = ""
    epsilon = ""
    lines = text_input.split("\n")
    length = len(lines[0])
    for i in range(length):
        counter = Counter(line[i] for line in lines)
        most_common, least_common = counter.most_common()
        gamma += most_common[0]
        epsilon += least_common[0]
    gamma = int(gamma, 2)
    epsilon = int(epsilon, 2)
    return gamma * epsilon


def find_symbol(ls: list[str], choose_most_common: bool) -> str:
    counter = Counter(line[0] for line in ls)
    (
        (most_common_symbol, most_common_count),
        (least_common_symbol, least_common_count),
    ) = counter.most_common()
    if most_common_count == least_common_count:
        most_common_symbol = "1"
        least_common_symbol = "0"
    return most_common_symbol if choose_most_common else least_common_symbol


def find_answer(ls: list[str], choose_most_common: bool) -> str:
    lines = list(ls)
    answer = ""
    while lines:
        symbol = find_symbol(lines, choose_most_common)
        answer += symbol
        lines = [line[1:] for line in lines if line[0] == symbol]
        if len(lines) == 1:
            answer += lines[0]
            break
    return answer


def part2(text_input: str) -> int:
    lines = text_input.split("\n")
    oxy = find_answer(lines, True)
    co2 = find_answer(lines, False)
    oxy = int(oxy, 2)
    co2 = int(co2, 2)
    return oxy * co2


test_input = """
00100
11110
10110
10111
10101
01111
00111
11100
10000
11001
00010
01010
""".strip()


def test_part1():
    assert part1(test_input) == 198


def test_part2():
    assert part2(test_input) == 230
