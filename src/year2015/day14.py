# Problem statement: https://adventofcode.com/2015/day/14

import re
from typing import Iterator

day_title = "Reindeer Olympics"
RACE_TIME = 2503


def calc_distance(speed: int, fly_time: int, rest_time: int, total_time: int) -> int:
    cycle_time = fly_time + rest_time
    full_cycles = total_time // cycle_time
    distance = speed * fly_time * full_cycles + speed * min(
        fly_time, total_time % cycle_time
    )
    return distance


def part1(text_input: str):
    max_distance = 0
    for line in text_input.split("\n"):
        speed, fly, rest = re.findall(r"(\d+)", line)
        distance = calc_distance(int(speed), int(fly), int(rest), RACE_TIME)
        max_distance = max(max_distance, distance)
    return max_distance


test_input = """
Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.
Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.
""".strip()


def test_part1():
    assert calc_distance(14, 10, 127, 1000) == 1120
    assert calc_distance(16, 11, 162, 1000) == 1056


def reindeer_fly_iter(speed: int, fly_time: int, rest_time: int) -> Iterator[int]:
    distance = 0
    while True:
        for _ in range(fly_time):
            distance += speed
            yield distance
        for _ in range(rest_time):
            yield distance


def calc_points(reindeer: list[Iterator[int]], time: int):
    points = [0 for _ in reindeer]
    for _ in range(time):
        positions = [next(r) for r in reindeer]
        maxpos = max(positions)
        points = [
            point + 1 if position == maxpos else point
            for point, position in zip(points, positions)
        ]
    return points


def part2(text_input: str):
    reindeer = []
    for line in text_input.split("\n"):
        speed, fly, rest = re.findall(r"(\d+)", line)
        reindeer.append(reindeer_fly_iter(int(speed), int(fly), int(rest)))
    points = calc_points(reindeer, RACE_TIME)
    return max(points)


def test_part2():
    reindeer = [reindeer_fly_iter(14, 10, 127), reindeer_fly_iter(16, 11, 162)]
    points = calc_points(reindeer, 1000)
    assert points == [312, 689]
