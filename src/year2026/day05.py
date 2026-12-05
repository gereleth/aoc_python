# Problem statement: https://adventofcode.com/2026/day/5
from functools import partial

day_title = "Rhythmic Factory"


def append(x: int, a: int):
    return 10 * x + a


def divide(x: int, a: int):
    return x // a


def multiply(x: int, a: int):
    return x * a


def replace(x: int, a: str, b: str):
    return int(str(x).replace(a, b))


def button_to_fn(button: str):
    button = button[1:-1]
    if button == "bksp":
        return lambda x: x // 10
    elif button == "oct":
        return lambda x: int(str(oct(x))[2:])
    elif button.isnumeric():
        return partial(append, a=int(button))
    elif button.startswith("*"):
        return partial(multiply, a=int(button[1:]))
    elif button.startswith("/"):
        return partial(divide, a=int(button[1:]))
    elif "->" in button:
        a, b = button.split("->")
        return partial(replace, a=a, b=b)
    else:
        raise ValueError("Unknown button", button)


def clamp_decorator(fn):
    def clamped(x: int):
        result = fn(x)
        if result >= 10000:
            return x
        return result

    return clamped


def part1(text_input: str) -> int:
    fns = [button_to_fn(b) for b in text_input.split()]
    reachable = set((0,))
    seen = set((0,))
    for _ in range(3):
        next_reachable = set(fn(x) for x in reachable for fn in fns)
        seen.update(next_reachable)
        reachable = next_reachable
    return sum(seen)


def part2(text_input: str) -> int:
    fns = [clamp_decorator(button_to_fn(b)) for b in text_input.split()]
    reachable = set((0,))
    seen = set((0,))
    while True:
        next_reachable = set(fn(x) for x in reachable for fn in fns) - seen
        if len(next_reachable) == 0:
            break
        seen.update(next_reachable)
        reachable = next_reachable
    return sum(seen)


test_input_1 = """
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip()


def test_part1():
    assert part1(test_input_1) == 4268


def test_part2():
    assert part2(test_input_1) == 35332647
