# Problem statement: https://adventofcode.com/2026/day/6
from collections import defaultdict
from math import sqrt

day_title = "Obscured Airfield"


def parse_connections(text: str) -> dict[int : set[int]]:
    conn = defaultdict(set)
    for line in text.split():
        a, bs = line.split("-")
        a = int(a)
        for b in bs.split(","):
            b = int(b)
            conn[a].add(b)
            conn[b].add(a)
    return conn


def untangle_to_diagonals(conn: dict[int : set[int]]) -> list[list[int]]:
    corner = next(k for k, v in conn.items() if len(v) == 2)
    size = round(sqrt(len(conn)))
    diagonals = [[corner], list(conn[corner])[::-1]]
    seen = set((corner,))
    for d in range(2, 2 * size - 1):
        diagonal = diagonals[-1]
        next_diagonal = []
        seen.update(diagonal)
        for a, b in zip(diagonal[:-1], diagonal[1:]):
            common = conn[a].intersection(conn[b]) - seen
            if len(diagonals) < size and len(next_diagonal) == 0:
                wall_element = next(i for i in conn[a] - common - seen)
                next_diagonal.append(wall_element)
            mid_element = next(i for i in common)
            next_diagonal.append(mid_element)
            if len(diagonals) < size and len(next_diagonal) == len(diagonal):
                wall_element = next(i for i in conn[b] - common - seen)
                next_diagonal.append(wall_element)
        diagonals.append(next_diagonal)
    return diagonals


def row_col_from_diagonals(diagonals: list[list[int]], element: int) -> tuple[int, int]:
    size = len(diagonals) // 2 + 1
    d, i = next(
        (d, i)
        for d, diagonal in enumerate(diagonals)
        for i, val in enumerate(diagonal)
        if val == element
    )
    r0 = 0 if d < size else d - size + 1
    c0 = d if d < size else size - 1
    return r0 + i, c0 - i


def part1(text_input: str) -> int:
    conn = parse_connections(text_input)
    diagonals = untangle_to_diagonals(conn)
    middle_diagonal = diagonals[len(diagonals) // 2]
    middle_element = middle_diagonal[len(middle_diagonal) // 2]
    return middle_element


def part2(text_input: str) -> int:
    conn = parse_connections(text_input)
    diagonals = untangle_to_diagonals(conn)
    r1, c1 = row_col_from_diagonals(diagonals, 1)
    r2, c2 = row_col_from_diagonals(diagonals, 2)
    # r3, c3 = row_col_from_diagonals(diagonals, 3)
    rx, cx = row_col_from_diagonals(diagonals, 2026)
    x1, y1 = 47, 30
    x2, y2 = 29, 59
    # x3, y3 = 56, 35
    if abs(x2 - x1) == abs(r2 - r1):
        # x = x0 + Ar, y = y0 + Bc
        A = int((x2 - x1) / (r2 - r1))
        B = int((y2 - y1) / (c2 - c1))
        x0 = x1 - A * r1
        y0 = y1 - B * c1
        return f"{x0 + A * rx},{y0 + B * cx}"
    elif abs(x2 - x1) == abs(c2 - c1):
        # x = x0 + Ac, y = y0 + Br
        A = int((x2 - x1) / (c2 - c1))
        B = int((y2 - y1) / (r2 - r1))
        x0 = x1 - A * c1
        y0 = y1 - B * r1
        return f"{x0 + A * cx},{y0 + B * rx}"
    else:
        raise NotImplementedError("We were not prepared for this situation")


test_input = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()


def test_part1():
    assert part1(test_input) == 6
