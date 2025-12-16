# Problem statement: https://adventofcode.com/2021/day/9

from util.grid2d import GridBase

day_title = "Smoke Basin"


class SmokeBasin(GridBase):
    def __init__(self, text: str):
        super().__init__(text)
        self.lines = [[int(i) for i in line] for line in self.lines]

    def iter_low_points(self):
        for r, c, height in self.iter_points():
            if all(h > height for _, _, h in self.iter_neighbours(r, c)):
                yield r, c, height


def part1(text_input: str) -> int:
    basin = SmokeBasin(text_input)
    risk = sum(h + 1 for _, _, h in basin.iter_low_points())
    return risk


def part2(text_input: str) -> int:
    basin = SmokeBasin(text_input)

    def can_go(r, c, h, r1, c1, h1):
        return h1 < 9 and h1 > h

    sizes = []
    for r, c, _ in basin.iter_low_points():
        flooded = basin.flood_fill(r, c, can_go)
        sizes.append(len(flooded))
    sizes.sort()
    return sizes[-1] * sizes[-2] * sizes[-3]


test_input = """
2199943210
3987894921
9856789892
8767896789
9899965678
""".strip("\n")


def test_part1():
    assert part1(test_input) == 15


def test_part2():
    assert part2(test_input) == 1134
