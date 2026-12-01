# Problem statement: https://adventofcode.com/2021/day/17

import re

day_title = "Trick Shot"

class Probe:
    def __init__(self, vx:int, vy: int):
        self.x = 0
        self.y = 0
        self.vx = vx
        self.vy = vy
    
    def step(self):
        self.x += self.vx
        self.y += self.vy
        self.vx += (-1 if self.vx > 0 else 1)
        self.vy -= 1



def part1(text_input: str) -> int:
    x1, x2, y1, y2 = map(int, re.findall(r'(\d+)', text_input))

    return 0


def part2(text_input: str) -> int:
    return 0


test_input = """
target area: x=20..30, y=-10..-5
""".strip("\n")


def test_part1():
    assert part1(test_input) == 40


def test_part2():
    assert part2(test_input) == 315
