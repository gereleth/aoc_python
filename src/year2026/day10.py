# Problem statement: https://adventofcode.com/2026/day/10
from math import prod, inf
import heapq

day_title = "Icy Expanse"

DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


class RoboMap:
    def __init__(self, text: str):
        self.lines = text.split()
        self.R = len(self.lines)
        self.C = len(self.lines[0])
        self.starts = []
        self.shelters = []
        for r, line in enumerate(self.lines):
            for c, char in enumerate(line):
                if char == "@":
                    self.starts.append((r, c))
                elif char == "S":
                    self.shelters.append((r, c))

    def flood_fill(self, r: int, c: int):
        check = set([(r, c)])
        flooded = {}
        step = 0
        while check:
            next_check = set()
            for r, c in check:
                flooded[(r, c)] = step
                for dr, dc in DIRECTIONS:
                    rn, cn = r + dr, c + dc
                    if (
                        self.lines[rn][cn] != "#"
                        and (rn, cn) not in flooded
                        and (rn, cn) not in check
                    ):
                        next_check.add((rn, cn))
            check = next_check
            step += 1
        return flooded


def part1(text_input: str) -> int:
    totals = []
    for grid in text_input.split("\n\n"):
        rg = RoboMap(grid)
        total = 0
        for r, c in rg.starts:
            flooded = rg.flood_fill(r, c)
            total += sum(flooded.get(s, 0) for s in rg.shelters)
        totals.append(total)
        # print(totals)
    return prod(totals)


def part2(text_input: str) -> int:
    totals = []
    for grid in text_input.split("\n\n"):
        lines = grid.split()
        walls = [
            c for c in range(len(lines[0])) if all(line[c] == "#" for line in lines)
        ]
        partitions = [
            [line[wa : wb + 1] for line in lines]
            for wa, wb in zip(walls[:-1], walls[1:])
        ]
        # could have searched for chars but they're always in these positions
        start = (1, 1)
        finish = (len(partitions[0]) - 2, len(partitions[0][0]) - 2)
        positions = tuple(start for p in partitions)
        lower_bound = max(
            abs(pos[0] - finish[0]) + abs(pos[1] - finish[1]) for pos in positions
        )
        cost = 0
        state = (lower_bound, cost, positions)
        queue = [state]
        min_pos_cost = {positions: 0}
        i = 0
        while queue:
            i += 1
            last_lb, last_cost, last_positions = heapq.heappop(queue)
            # if (i % 10_000) == 0:
            #     print(len(queue), last_lb, last_cost, last_positions)
            if all(p == finish for p in last_positions):
                totals.append(last_cost)
                # print(totals)
                break
            for dr, dc in DIRECTIONS:
                positions = tuple(
                    (last_r + dr, last_c + dc)
                    if partitions[i][last_r + dr][last_c + dc] != "#"
                    else (last_r, last_c)
                    for i, (last_r, last_c) in enumerate(last_positions)
                )
                cost = last_cost + 1
                lower_bound = cost + max(
                    abs(pos[0] - finish[0]) + abs(pos[1] - finish[1])
                    for pos in positions
                )
                if min_pos_cost.get(positions, inf) <= cost:
                    continue
                min_pos_cost[positions] = cost
                heapq.heappush(queue, (lower_bound, cost, positions))
    return prod(totals)


test_input = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
""".strip()


def test_part1():
    assert part1(test_input) == 48384


def test_part2():
    assert part2(test_input) == 21 * 16 * 34
