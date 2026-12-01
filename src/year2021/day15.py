# Problem statement: https://adventofcode.com/2021/day/15

from util.grid2d import GridBase
import heapq
from math import inf

day_title = "Chiton"


class ChitonCave(GridBase):
    def __init__(self, text: str, expand=False):
        super().__init__(text)
        self.lines = [[int(i) for i in line] for line in self.lines]
        if expand:

            def increase(n):
                return n % 9 + 1

            lines = []
            for line in self.lines:
                lines.append(list(line))
                for _ in range(1, 5):
                    lines[-1].extend(map(increase, lines[-1][-self.C :]))
            for _ in range(1, 5):
                for line in lines[-self.R :]:
                    lines.append(list(map(increase, line)))
            self.R = len(lines)
            self.C = len(lines[0])
            self.lines = lines
        self.start = (0, 0)
        self.finish = (self.R - 1, self.C - 1)
        self.cost_of_reaching = {self.start: 0}

    def search(self):
        # state is (cost_so_far, last_point)
        # I couldn't find a good A* heuristic
        queue = [(0, self.start)]
        while queue:
            cost_so_far, (r, c) = heapq.heappop(queue)
            for rn, cn, hn in self.iter_neighbours(r, c):
                if self.cost_of_reaching.get((rn, cn), inf) > cost_so_far + hn:
                    self.cost_of_reaching[(rn, cn)] = cost_so_far + hn
                    if (rn, cn) == self.finish:
                        continue
                    heapq.heappush(
                        queue,
                        (
                            cost_so_far + hn,
                            (rn, cn),
                        ),
                    )
        return self.cost_of_reaching[self.finish]


def part1(text_input: str) -> int:
    cave = ChitonCave(text_input)
    risk = cave.search()
    return risk


def part2(text_input: str) -> int:
    cave = ChitonCave(text_input, expand=True)
    risk = cave.search()
    return risk


test_input = """
1163751742
1381373672
2136511328
3694931569
7463417111
1319128137
1359912421
3125421639
1293138521
2311944581
""".strip("\n")


def test_part1():
    assert part1(test_input) == 40


def test_part2():
    assert part2(test_input) == 315
