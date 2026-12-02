# Problem statement: https://adventofcode.com/2026/day/2

from collections import Counter

day_title = "Fulminating Farmland"


class Waypoints:
    def __init__(self):
        self.pattern = "roygbv"
        self.N = len(self.pattern)
        self.index = {p: i for i, p in enumerate(self.pattern)}

    def distance(self, p_from: str, p_to: str) -> int:
        i1, i2 = self.index[p_from], self.index[p_to]
        return i2 - i1 if i2 > i1 else 6 + i2 - i1

    def program_distance(self, program: str) -> int:
        distance = 0
        current = self.pattern[0]
        for point in program:
            distance += self.distance(current, point)
            current = point
        return distance

    def farthest_points_iter(self, p_from: str):
        i0 = self.index[p_from]
        for i in range(i0, -1, -1):
            yield self.pattern[i], 6 + i - i0
        for i in range(self.N - 1, i0, -1):
            yield self.pattern[i], i - i0

    def rearranged_program_distance(self, program: str) -> int:
        program = Counter(program)
        distance = 0
        current = self.pattern[0]
        while program:
            point, delta = next(
                (point, delta)
                for point, delta in self.farthest_points_iter(current)
                if program[point] > 0
            )
            if point == current:
                distance += delta * program[point]
                del program[point]
            else:
                current = point
                distance += delta
                program[current] -= 1
                if program[current] == 0:
                    del program[current]
        return distance


def part1(text_input: str) -> int:
    w = Waypoints()
    return w.program_distance(text_input)


def part2(text_input: str) -> int:
    w = Waypoints()
    return w.rearranged_program_distance(text_input)


def test_part1():
    assert part1("o") == 1
    assert part1("ob") == 4
    assert part1("obb") == 10
    assert part1("obbv") == 11
    assert part1("obbvb") == 16


def test_part2():
    assert part2("rybryb") == 32
    assert part2("vrvbvg") == 33
    assert part2("groovyyoyo") == 55
    assert part2("roygbvroygbvroygbv") == 103
