# Problem statement: https://adventofcode.com/2026/day/7
# %%
from collections import defaultdict

day_title = "Lava Flows"

# Weird stuff that gets me a correct answer
# Should have probably used sympy instead


class LinearEquation:
    def __init__(self, terms):
        self.terms = defaultdict(float)
        self.terms.update(terms)

    def __repr__(self):
        parts = []
        for var, coef in self.terms.items():
            if var == 1:
                parts.append(("+ " if coef > 0 else "- ") + str(abs(coef)))
            else:
                parts.append(("+ " if coef > 0 else "- ") + f"{abs(coef)} * {var}")
        res = " ".join(parts).strip("+") + " = 0"
        return res

    def variables(self):
        return list(var for var in self.terms.keys() if var != 1)

    def solve_for(self, var):
        coef = self.terms[var]
        expr = {}
        for other_var, other_coef in self.terms.items():
            if other_var == var:
                continue
            expr[other_var] = -other_coef / coef
        return expr

    def substitute(self, var, expr):
        coef = self.terms.pop(var)
        for v, c in expr.items():
            self.terms[v] += c * coef
            if (self.terms[v]) == 0:
                self.terms.pop(v)


def solve(text_input: str, query="SHOVEL"):
    equations: dict[int, LinearEquation] = {}
    var_to_eq_index = defaultdict(set)
    solution = {}
    eliminate = set()
    # parse input into a system of equations
    for i, line in enumerate(text_input.split("\n")):
        if " is at " in line:
            name, coords = line.split(" is at ")
            x, y = map(int, coords.split(","))
            var_to_eq_index[name].add(i)
            equations[i] = LinearEquation({1: complex(x, y), name: -1})
            eliminate.add(i)
        elif "from" in line:
            name, _, deltas, _, other = line.split()
            dx, dy = map(int, deltas.split(","))
            equations[i] = LinearEquation(
                {
                    1: complex(dx, dy),
                    name: -1,
                    other: 1,
                }
            )
            var_to_eq_index[name].add(i)
            var_to_eq_index[other].add(i)
        elif "between" in line:
            name, _, _, a, _, b = line.split()
            equations[i] = LinearEquation({name: 2, a: -1, b: -1})
            var_to_eq_index[name].add(i)
            var_to_eq_index[a].add(i)
            var_to_eq_index[b].add(i)
    # eliminate vars one by one
    while eliminate:
        eqi = eliminate.pop()
        equation = equations.pop(eqi)
        vars = equation.variables()
        var = vars[0] if len(vars) == 1 else next(v for v in vars if v != query)
        expr = equation.solve_for(var)
        solution[var] = expr
        if var == query:
            return solution
        for subeqi in var_to_eq_index[var]:
            if subeqi not in equations:
                continue
            subeq = equations[subeqi]
            if var not in subeq.terms:
                continue
            subeq.substitute(var, expr)
            for nvar in subeq.variables():
                var_to_eq_index[nvar].add(subeqi)
            if len(subeq.variables()) == 1:
                eliminate.add(subeqi)
        if eliminate:
            continue
        # now there are no more direct facts? eliminate something more adventurous then
        if len(equations) > 0:
            index = next(i for i in equations.keys())
            eliminate.add(index)
    return solution


def part1(text_input: str):
    coord = solve(text_input, query="SHOVEL")["SHOVEL"].pop(1)
    return f"{int(coord.real)},{int(coord.imag)}"


def part2(text_input: str) -> int:
    coord = solve(text_input, query="X")["X"].pop(1)
    return f"{int(coord.real)},{int(coord.imag)}"


test_input = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".strip()


def test_part1():
    assert part1(test_input) == "10185,13797"
