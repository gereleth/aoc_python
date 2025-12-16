# Problem statement: https://adventofcode.com/2021/day/11

from util.grid2d import GridBase

day_title = "Dumbo Octopus"


class OctopusGrid(GridBase):
    def __init__(self, text: str):
        super().__init__(text)
        self.lines = [[int(i) for i in line] for line in self.lines]

    def step(self):
        will_flash = set()
        for r, c, height in self.iter_points():
            self.lines[r][c] = height + 1
            if height == 9:
                will_flash.add((r, c))
        flashed = set()
        while will_flash:
            r, c = will_flash.pop()
            flashed.add((r, c))
            for rn, cn, hn in self.iter_neighbours(r, c, False):
                self.lines[rn][cn] = hn + 1
                if hn == 9:
                    will_flash.add((rn, cn))
        for r, c in flashed:
            self.lines[r][c] = 0
        return len(flashed)


def part1(text_input: str) -> int:
    grid = OctopusGrid(text_input)
    flashes = sum(grid.step() for _ in range(100))
    return flashes


def part2(text_input: str) -> int:
    grid = OctopusGrid(text_input)
    step = 1
    while grid.step() < 100:
        step += 1
    return step


test_input = """
5483143223
2745854711
5264556173
6141336146
6357385478
4167524645
2176841721
6882881134
4846848554
5283751526
""".strip("\n")


def test_part1():
    assert part1(test_input) == 1656


def test_part2():
    assert part2(test_input) == 195
