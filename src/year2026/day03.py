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
            for delta in range(1, min(R - r0, C - c0)):
                if (
                    lines[r0 + delta][c0] == "#"
                    and lines[r0][c0 + delta] == "#"
                    and lines[r0 + delta][c0 + delta] == "#"
                ):
                    total += 1
    return total


def part2(text_input: str) -> int:
    lines = text_input.split()
    R, C = len(lines), len(lines[0])
    total = 0
    for r0 in range(R - 1):
        for c0 in range(C - 1):
            for delta in range(1, min(R - r0, C - c0)):
                for dr in range(delta):
                    dc = delta - dr
                    if (
                        lines[r0][c0 + dr] == "#"
                        and lines[r0 + dr][c0 + dr + dc] == "#"
                        and lines[r0 + dr + dc][c0 + dc] == "#"
                        and lines[r0 + dc][c0] == "#"
                    ):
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
