# Problem statement: https://adventofcode.com/2015/day/15

from z3 import Solver, Sum, sat, IntVector, Product
import re

day_title = "Science for Hungry People"

test_input = """
Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8
Cinnamon: capacity 2, durability 3, flavor -2, texture -1, calories 3
""".strip()


def all_smt(s, initial_terms):
    def block_term(s, m, t):
        s.add(t != m.eval(t, model_completion=True))

    def fix_term(s, m, t):
        s.add(t == m.eval(t, model_completion=True))

    def all_smt_rec(terms):
        if sat == s.check():
            m = s.model()
            yield m
            for i in range(len(terms)):
                s.push()
                block_term(s, m, terms[i])
                for j in range(i):
                    fix_term(s, m, terms[j])
                yield from all_smt_rec(terms[i:])
                s.pop()

    yield from all_smt_rec(list(initial_terms))


def parse_input(text_input):
    ingredients = []
    for line in text_input.split("\n"):
        ingredients.append(tuple(int(i) for i in re.findall(r"(-?\d+)", line)))
    return ingredients


def part1(text_input):
    ingredients = parse_input(text_input)
    N = len(ingredients)
    x = IntVector("x", N)
    s = Solver()
    s.add(Sum(x) == 100)
    capacity = Sum(ingr[0] * xi for xi, ingr in zip(x, ingredients))
    durability = Sum(ingr[1] * xi for xi, ingr in zip(x, ingredients))
    flavor = Sum(ingr[2] * xi for xi, ingr in zip(x, ingredients))
    texture = Sum(ingr[3] * xi for xi, ingr in zip(x, ingredients))
    calories = Sum(ingr[4] * xi for xi, ingr in zip(x, ingredients))
    score = capacity * durability * flavor * texture

    s.add(capacity > 0)
    s.add(durability > 0)
    s.add(flavor > 0)
    s.add(texture > 0)
    best_score = 0
    for model in all_smt(s, x):
        current_score = model.evaluate(score, model_completion=True).as_long()
        best_score = max(current_score, best_score)
    return best_score


def test_part1():
    assert part1(test_input) == 62842880


def part2(text_input):
    ingredients = parse_input(text_input)
    N = len(ingredients)
    x = IntVector("x", N)
    s = Solver()
    s.add(Sum(x) == 100)
    capacity = Sum(ingr[0] * xi for xi, ingr in zip(x, ingredients))
    durability = Sum(ingr[1] * xi for xi, ingr in zip(x, ingredients))
    flavor = Sum(ingr[2] * xi for xi, ingr in zip(x, ingredients))
    texture = Sum(ingr[3] * xi for xi, ingr in zip(x, ingredients))
    calories = Sum(ingr[4] * xi for xi, ingr in zip(x, ingredients))
    score = capacity * durability * flavor * texture

    s.add(calories == 500)
    s.add(capacity > 0)
    s.add(durability > 0)
    s.add(flavor > 0)
    s.add(texture > 0)
    best_score = 0
    for model in all_smt(s, x):
        current_score = model.evaluate(score, model_completion=True).as_long()
        best_score = max(current_score, best_score)
    return best_score


def test_part2():
    assert part2(test_input) == 57600000
