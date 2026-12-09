# Problem statement: https://adventofcode.com/2026/day/8
from math import sqrt, floor

day_title = "Word Pass"


def parse_input(text: str):
    lines = text.splitlines()
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1]) - 1  # to zero-based index
    length = int(lines[2].split()[-1])
    return seed, start, length


def part1(text_input: str) -> int:
    seed, start, length = parse_input(text_input)
    current = seed
    step = 0
    while len(current) < start + length:
        current = current + current[step : step + (step + 1)][::-1]
        step += 1
    password = current[start : start + length]
    return password


def step_of(position: int, seed_length: int) -> int:
    """Which step produced the character at this position"""
    step = floor(sqrt(2 * (position + 1 - seed_length)))
    if seed_length - 1 + step * (step + 1) // 2 < position:
        step += 1
    return step


def source_position_of(position: int, seed_length: int) -> int:
    """Which position was copied into this one"""
    step = step_of(position, seed_length)
    first_index = seed_length + step * (step - 1) // 2
    index_in_step = position - first_index
    return 2 * (step - 1) - index_in_step


def part2(text_input: str) -> int:
    seed, start, length = parse_input(text_input)
    start += 100_000_000_000_000
    L = len(seed)
    password = ""
    for i in range(length):
        position = start + i
        while position >= len(seed):
            position = source_position_of(position, L)
        password += seed[position]
    return password


test_input = """
Seed: abcde
Password start: 60
Password length: 8
""".strip()


def test_part1():
    assert part1(test_input) == "dceacbed"


def test_part2():
    assert part2(test_input) == "edebcaac"


def test_step_of():
    seed, _, _ = parse_input(test_input)
    current = seed
    L = len(seed)
    for step in range(1, 10):
        append = current[step - 1 : step - 1 + step][::-1]
        for i, _ in enumerate(append):
            position = len(current) + i
            assert step_of(position, L) == step, f"step {step}\tpos {position}"
        current = current + append


def test_source_position_of():
    seed, _, _ = parse_input(test_input)
    current = seed
    L = len(seed)
    for step in range(1, 10):
        append = current[step - 1 : step - 1 + step][::-1]
        for i, char in enumerate(append):
            position = len(current) + i
            source = source_position_of(position, L)
            assert char == current[source], (
                f"step {step}\tpos {position}\tsource {source}"
            )
        current = current + append
