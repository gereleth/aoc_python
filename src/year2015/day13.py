# Problem statement: https://adventofcode.com/2015/day/13
from collections import defaultdict
from itertools import permutations, pairwise
import re

day_title = "Knights of the Dinner Table"

pattern = re.compile(
    r"(\w+) would (gain|lose) (\d+) happiness units? by sitting next to (\w+)."
)


def parse_input(text_input: str):
    edges = defaultdict(int)
    persons = set()
    for line in text_input.split("\n"):
        person1, gain, amount, person2 = re.findall(pattern, line)[0]
        delta = int(amount)
        if gain != "gain":
            delta = -delta
        edges[(person1, person2)] += delta
        edges[(person2, person1)] += delta
        persons.add(person1)
    return edges, persons


def max_happiness_seating(text_input: str, seat_yourself=False) -> int:
    total = 0
    edges, persons = parse_input(text_input)
    if not seat_yourself:
        person1 = persons.pop()
    for ls in permutations(persons, len(persons)):
        result = 0
        for a, b in pairwise(ls):
            result += edges[(a, b)]
        if not seat_yourself:
            result += edges[(ls[0], person1)]
            result += edges[(ls[-1], person1)]
        if result > total:
            total = result
    return total


test_input = """
Alice would gain 54 happiness units by sitting next to Bob.
Alice would lose 79 happiness units by sitting next to Carol.
Alice would lose 2 happiness units by sitting next to David.
Bob would gain 83 happiness units by sitting next to Alice.
Bob would lose 7 happiness units by sitting next to Carol.
Bob would lose 63 happiness units by sitting next to David.
Carol would lose 62 happiness units by sitting next to Alice.
Carol would gain 60 happiness units by sitting next to Bob.
Carol would gain 55 happiness units by sitting next to David.
David would gain 46 happiness units by sitting next to Alice.
David would lose 7 happiness units by sitting next to Bob.
David would gain 41 happiness units by sitting next to Carol.
""".strip()


def part1(text_input: str):
    return max_happiness_seating(text_input, seat_yourself=False)


def part2(text_input: str):
    return max_happiness_seating(text_input, seat_yourself=True)


def test_part1():
    assert part1(test_input) == 330


def test_part2():
    assert part2(test_input) == 286
