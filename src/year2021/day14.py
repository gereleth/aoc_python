# Problem statement: https://adventofcode.com/2021/day/14

from collections import Counter

day_title = "Extended Polymerization"


class Polymer:
    def __init__(self, text_input: str):
        template, insertions = text_input.split("\n\n")
        self.elements = Counter(template)
        self.pairs = Counter(a + b for a, b in zip(template[:-1], template[1:]))
        self.rules = {}
        for line in insertions.split("\n"):
            pair, element = line.split(" -> ")
            self.rules[pair] = element

    def step(self):
        new_pairs = Counter()
        for pair, pair_count in self.pairs.items():
            if pair not in self.rules:
                new_pairs[pair] += pair_count
                continue
            new_element = self.rules[pair]
            self.elements[new_element] += pair_count
            new_pairs[pair[0] + new_element] += pair_count
            new_pairs[new_element + pair[1]] += pair_count
        self.pairs = new_pairs

    def score(self):
        return max(self.elements.values()) - min(self.elements.values())


def part1(text_input: str) -> int:
    polymer = Polymer(text_input)
    for _ in range(10):
        polymer.step()
    return polymer.score()


def part2(text_input: str) -> int:
    polymer = Polymer(text_input)
    for _ in range(40):
        polymer.step()
    return polymer.score()


test_input = """
NNCB

CH -> B
HH -> N
CB -> H
NH -> C
HB -> C
HC -> B
HN -> C
NN -> C
BH -> H
NC -> B
NB -> B
BN -> B
BB -> N
BC -> B
CC -> N
CN -> C
""".strip("\n")


def test_part1():
    assert part1(test_input) == 1588


def test_part2():
    assert part2(test_input) == 2188189693529
