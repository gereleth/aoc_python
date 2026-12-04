# Problem statement: https://adventofcode.com/2026/day/3

day_title = "Foggy Forest"


def part1(text_input: str) -> int:
    lines = text_input.split()
    R, C = len(lines), len(lines[0])
    total = 0
    for r0 in range(R - 1):
        for c0 in range(C - 1):
            if lines[r0][c0] == ".":
                continue
            for square_size in range(1, min(R - r0, C - c0)):
                if (
                    lines[r0 + square_size][c0] == "#"
                    and lines[r0][c0 + square_size] == "#"
                    and lines[r0 + square_size][c0 + square_size] == "#"
                ):
                    total += 1
    return total


# Rotation around the square for part 2
# .......................
# ........dr...dc........
# .r0,c0.+--#-----+......
# .......|........|.dr...
# .......|........|......
# ....dc.|........#......
# .......|........|......
# .......|........|......
# .......#........|.dc...
# ....dr.|........|......
# .......|........|......
# .......+-----#--+......
# .........dc...dr.......


def part2_slow(text_input: str) -> int:
    lines = text_input.split()
    R, C = len(lines), len(lines[0])
    total = 0
    for r0 in range(R - 1):
        for c0 in range(C - 1):
            for square_size in range(1, min(R - r0, C - c0)):
                for dr in range(square_size):
                    dc = square_size - dr
                    if (
                        lines[r0][c0 + dr] == "#"
                        and lines[r0 + dr][c0 + dr + dc] == "#"
                        and lines[r0 + dr + dc][c0 + dc] == "#"
                        and lines[r0 + dc][c0] == "#"
                    ):
                        total += 1
    return total


def part2(text_input: str) -> int:
    lines = text_input.split()
    R, C = len(lines), len(lines[0])
    total = 0
    trees = [(r, c) for r in range(R) for c in range(C) if lines[r][c] == "#"]
    trees_set = set(trees)
    for i, (r1, c1) in enumerate(trees):
        for r2, c2 in trees[i + 1 :]:
            dr, dc = r2 - r1, c2 - c1
            # prevent double counting: if we already have ABCD we don't want BCDA
            if dc <= 0:
                continue
            # third and fourth trees making a square with these two
            if (r2 + dc, c2 - dr) in trees_set and (r1 + dc, c1 - dr) in trees_set:
                total += 1
    return total


test_input_1 = """
1
#...#
.....
.....
.....
#...#

1
.#..#
.....
.....
.#..#
.....

1
.....
.....
.##..
.##..
.....

1
#.###
.##.#
##.##
.#.#.
.##.#

2
#..#
.##.
.##.
#..#

2
#...#
.....
..#.#
.....
#.#.#

2
#...#..
.......
..#...#
.......
#...#..
.......
..#...#

2
.##..
.##.#
.....
#.##.
..##.

5
#.#.#
.....
#.#.#
.....
#.#.#

30
#####
#####
#####
#####
#####
""".strip()

test_input_2 = """
1
#...#
.....
.....
.....
#...#

1
.#...
....#
.....
#....
...#.

1
..#..
.....
#...#
.....
..#..

1
....#..
.......
#......
.......
......#
.......
..#....

6
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

6
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

5
#.###
.##.#
##.##
.#.#.
.##.#

196
#######
#######
#######
#######
#######
#######
#######
""".strip()


def test_part1():
    tasks = test_input_1.split("\n\n")
    for task in tasks:
        answer, problem = task.split("\n", 1)
        assert part1(problem) == int(answer)


def test_part2():
    tasks = test_input_2.split("\n\n")
    for task in tasks:
        answer, problem = task.split("\n", 1)
        assert part2(problem) == int(answer)


def test_part2_slow():
    tasks = test_input_2.split("\n\n")
    for task in tasks:
        answer, problem = task.split("\n", 1)
        assert part2_slow(problem) == int(answer)
