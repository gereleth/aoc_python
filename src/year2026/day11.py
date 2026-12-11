# Problem statement: https://adventofcode.com/2026/day/11
from functools import partial
from util.segments import Segment1D
from math import inf

day_title = "Sprawling Warehouse"


def part1(text_input: str) -> int:
    acc = 2026
    for line in text_input.splitlines():
        if "if" in line:
            line += " else acc"
        acc = eval(line.split(" = ")[1])  # very unsafe but eh
    return acc


def make_invert(expr: str):
    if expr.startswith("acc = acc + "):
        num = int(expr.split()[-1])
        return partial(
            lambda segment, num: Segment1D(segment.a - num, segment.b - num), num=num
        )
    else:
        num = int(expr.split()[2])
        return partial(
            lambda segment, num: Segment1D(num - segment.a, num - segment.b), num=num
        )


def fits_cond(expr: str) -> Segment1D:
    _, sign, num = expr.split()
    num = int(num)
    if sign == "<":
        return Segment1D(-inf, num - 1)
    else:
        return Segment1D(num + 1, inf)


def not_fits_cond(expr: str) -> Segment1D:
    _, sign, num = expr.split()
    num = int(num)
    if sign == "<":
        return Segment1D(num, inf)
    else:
        return Segment1D(-inf, num)


def part2(text_input: str) -> int:
    res = [Segment1D(2026, 2026)]
    for line in text_input.splitlines()[::-1]:
        if "if" in line:
            expr, cond = line.split("if")
            invert = make_invert(expr)
            fits = fits_cond(cond)
            not_fits = not_fits_cond(cond)
            newres = []
            for segment in res:
                inverted = invert(segment)
                if inverted.intersects(fits):
                    newres.append(inverted.intersection(fits))
                if segment.intersects(not_fits):
                    newres.append(segment.intersection(not_fits))
            merged = []
            for s in sorted(newres):
                if len(merged) == 0:
                    merged.append(s)
                    continue
                prev = merged[-1]
                if prev.intersects(s) or prev.borders(s):
                    merged[-1] = prev.union(s)
                else:
                    merged.append(s)
            res = merged
        else:
            invert = make_invert(line)
            res = [invert(segment) for segment in res]
    return sum(len(s) for s in res)


test_input = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
""".strip()


def test_part1():
    assert part1(test_input) == 3545


def test_part2():
    assert part2(test_input) == 40
