# Problem statement: https://adventofcode.com/2021/day/2

day_title = "Dive!"

# calling class methods dynamically just for fun


class Submarine1:
    def __init__(self):
        self.position = 0
        self.depth = 0

    def forward(self, *args):
        self.position += int(args[0])

    def down(self, *args):
        self.depth += int(args[0])

    def up(self, *args):
        self.depth -= int(args[0])


class Submarine2:
    def __init__(self):
        self.position = 0
        self.depth = 0
        self.aim = 0

    def forward(self, *args):
        x = int(args[0])
        self.position += x
        self.depth += self.aim * x

    def down(self, *args):
        self.aim += int(args[0])

    def up(self, *args):
        self.aim -= int(args[0])


def calculate_end_point(text_input: str, submarine: Submarine1 | Submarine2) -> int:
    for line in text_input.split("\n"):
        command, *args = line.split()
        getattr(submarine, command)(*args)
    return submarine.position * submarine.depth


def part1(text_input: str) -> int:
    return calculate_end_point(text_input, Submarine1())


def part2(text_input: str) -> int:
    return calculate_end_point(text_input, Submarine2())


test_input = """
forward 5
down 5
forward 8
up 3
down 8
forward 2
""".strip()


def test_part1():
    assert part1(test_input) == 150


def test_part2():
    assert part2(test_input) == 900
