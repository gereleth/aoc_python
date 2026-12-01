# Problem statement: https://adventofcode.com/2021/day/13

day_title = "Transparent Origami"


def fold_paper(dots: set[tuple[int, int]], axis: str, value: int):
    new_dots = set()
    if axis == "x":
        x0 = value
        for x, y in dots:
            new_dots.add((x, y) if x < x0 else (x0 - (x - x0), y))
    elif axis == "y":
        y0 = value
        for x, y in dots:
            new_dots.add((x, y) if y < y0 else (x, y0 - (y - y0)))
    return new_dots


def to_str(dots):
    xmax = max(dot[0] for dot in dots)
    ymax = max(dot[1] for dot in dots)
    res = "\n"
    for r in range(ymax + 1):
        for c in range(xmax + 1):
            res += "#" if (c, r) in dots else "."
        res += "\n"
    return res


def parse_input(text_input: str):
    dots_text, folds_text = text_input.split("\n\n")
    dots = set()
    for point in dots_text.split():
        x, y = map(int, point.split(","))
        dots.add((x, y))
    folds = []
    for fold in folds_text.split()[2::3]:
        axis, value = fold.split("=")
        folds.append((axis, int(value)))
    return dots, folds


def part1(text_input: str) -> int:
    dots, folds = parse_input(text_input)
    axis, value = folds[0]
    dots = fold_paper(dots, axis, value)
    return len(dots)


def part2(text_input: str) -> int:
    dots, folds = parse_input(text_input)
    for axis, value in folds:
        dots = fold_paper(dots, axis, value)
    return to_str(dots)


test_input = """
6,10
0,14
9,10
0,3
10,4
4,11
6,0
6,12
4,1
0,13
10,12
3,4
3,0
8,4
1,10
2,14
8,10
9,0

fold along y=7
fold along x=5
""".strip("\n")

test_output = """
#####
#...#
#...#
#...#
#####
"""


def test_part1():
    assert part1(test_input) == 17


def test_part2():
    assert part2(test_input) == test_output
