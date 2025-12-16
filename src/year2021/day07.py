# Problem statement: https://adventofcode.com/2021/day/7

day_title = "The Treachery of Whales"


def part1(text_input: str) -> int:
    positions = [int(i) for i in text_input.split(",")]
    median_position = sorted(positions)[len(positions) // 2]
    return sum(abs(p - median_position) for p in positions)


def part2(text_input: str) -> int:
    positions = [int(i) for i in text_input.split(",")]

    def cost(p0: int) -> int:
        return sum(abs(p - p0) * (abs(p - p0) + 1) for p in positions) // 2

    # mean position should be a good initial assumption
    p0 = sum(positions) // len(positions)
    # travel a little right or left to decrease the cost
    c0 = cost(p0)
    c1 = cost(p0 + 1)
    if c1 > c0:
        c1 = cost(p0 - 1)
        delta = -1
    else:
        delta = 1
    while c1 < c0:
        c0 = c1
        p0 += delta
        c1 = cost(p0 + delta)
    return c0


test_input = """
16,1,2,0,4,2,7,1,2,14
""".strip("\n")


def test_part1():
    assert part1(test_input) == 37


def test_part2():
    assert part2(test_input) == 168
