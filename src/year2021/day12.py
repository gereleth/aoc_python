# Problem statement: https://adventofcode.com/2021/day/12

from collections import defaultdict

day_title = "Passage Pathing"


def parse_edges(text_input: str) -> defaultdict[str, set[str]]:
    edges = defaultdict(set)
    for line in text_input.split():
        a, b = line.split("-")
        edges[a].add(b)
        edges[b].add(a)
    return edges


def count_paths(edges: defaultdict[str, set[str]], time_budget=0):
    explore = [(time_budget, "start")]
    total = 0
    while explore:
        time_budget, *path = explore.pop()
        last = path[-1]
        for nxt in edges[last]:
            if nxt == "end":
                total += 1
            elif nxt.isupper() or nxt not in path:
                explore.append(tuple((time_budget, *path, nxt)))
            elif time_budget > 0 and nxt != "start":
                explore.append(tuple((time_budget - 1, *path, nxt)))
    return total


def part1(text_input: str) -> int:
    edges = parse_edges(text_input)
    total = count_paths(edges)
    return total


def part2(text_input: str) -> int:
    edges = parse_edges(text_input)
    total = count_paths(edges, time_budget=1)
    return total


test_input = """
start-A
start-b
A-c
A-b
b-d
A-end
b-end
""".strip("\n")

test_input_2 = """
dc-end
HN-start
start-kj
dc-start
dc-HN
LN-dc
HN-end
kj-sa
kj-HN
kj-dc
""".strip("\n")

test_input_3 = """
fs-end
he-DX
fs-he
start-DX
pj-DX
end-zg
zg-sl
zg-pj
pj-he
RW-he
fs-DX
pj-RW
zg-RW
start-pj
he-WI
zg-he
pj-fs
start-RW
""".strip("\n")


def test_part1():
    assert part1(test_input) == 10
    assert part1(test_input_2) == 19
    assert part1(test_input_3) == 226


def test_part2():
    assert part2(test_input) == 36
    assert part2(test_input_2) == 103
    assert part2(test_input_3) == 3509
