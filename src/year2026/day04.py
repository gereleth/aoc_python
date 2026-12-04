# Problem statement: https://adventofcode.com/2026/day/4

day_title = "Perilous Pier"


def min_instructions(barcode: str) -> int:
    q = set("?")
    nunique = len(set(barcode) - q)
    if nunique == 0:
        return 1
    for length in range(nunique, len(barcode)):
        parts = [barcode[i : i + length] for i in range(0, len(barcode), length)]
        parts[-1] += "?" * (length - len(parts[-1]))
        if all(len(set(p[i] for p in parts) - q) <= 1 for i in range(length)):
            return length
    return len(barcode)


def part1(text_input: str) -> int:
    total = 0
    for barcode in text_input.split():
        total += min_instructions(barcode)
    return total


def part2(text_input: str) -> int:
    barcode = "".join(text_input.split())
    total = min_instructions(barcode)
    return total


test_input = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""".strip()


def test_min_instructions():
    assert min_instructions("rgbrgbrgbr") == 3
    assert min_instructions("?rv") == 2
    assert min_instructions("o??v???y") == 5
    assert min_instructions("??bg?v??") == 4
    assert min_instructions("??b?????") == 1
    assert min_instructions("???") == 1


def test_part1():
    assert part1(test_input) == 16


def test_part2():
    assert part2(test_input) == 16
