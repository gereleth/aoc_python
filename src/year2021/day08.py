# Problem statement: https://adventofcode.com/2021/day/8

day_title = "Seven Segment Search"


def part1(text_input: str) -> int:
    easy = {2, 3, 4, 7}
    total = 0
    for line in text_input.split("\n"):
        _, digits = line.split(" | ")
        total += sum(len(item) in easy for item in digits.split())
    return total


def decypher_line(line: str) -> int:
    patterns, display = line.split(" | ")
    patterns = [set(p) for p in patterns.split()]
    digits = {}
    # do the easy digits
    for p in patterns:
        if len(p) == 2:
            digits[1] = p
        elif len(p) == 3:
            digits[7] = p
        elif len(p) == 4:
            digits[4] = p
        elif len(p) == 7:
            digits[8] = p
    # do the harder digits next
    for p in patterns:
        if len(p) == 5 and len(p.intersection(digits[1])) == 2:
            digits[3] = p
        elif len(p) == 5 and len(p.intersection(digits[4])) == 3:
            digits[5] = p
        elif len(p) == 5:
            digits[2] = p
        elif len(p) == 6 and len(p.intersection(digits[1])) == 1:
            digits[6] = p
        elif len(p) == 6 and len(p.intersection(digits[4])) == 4:
            digits[9] = p
        elif len(p) == 6:
            digits[0] = p
    # translate strings to numbers
    letters_to_numbers = {"".join(sorted(p)): num for num, p in digits.items()}
    result = sum(
        10 ** (3 - i) * letters_to_numbers["".join(sorted(p))]
        for i, p in enumerate(display.split())
    )
    return result


def part2(text_input: str) -> int:
    total = 0
    for line in text_input.split("\n"):
        total += decypher_line(line)
    return total


test_input = """
be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb | fdgacbe cefdb cefbgd gcbe
edbfga begcd cbg gc gcadebf fbgde acbgfd abcde gfcbed gfec | fcgedb cgb dgebacf gc
fgaebd cg bdaec gdafb agbcfd gdcbef bgcad gfac gcb cdgabef | cg cg fdcagb cbg
fbegcd cbd adcefb dageb afcb bc aefdc ecdab fgdeca fcdbega | efabcd cedba gadfec cb
aecbfdg fbg gf bafeg dbefa fcge gcbea fcaegb dgceab fcbdga | gecf egdcabf bgf bfgea
fgeab ca afcebg bdacfeg cfaedg gcfdb baec bfadeg bafgc acf | gebdcfa ecba ca fadegcb
dbcfg fgd bdegcaf fgec aegbdf ecdfab fbedc dacgb gdcebf gf | cefg dcbef fcge gbcadfe
bdfegc cbegaf gecbf dfcage bdacg ed bedf ced adcbefg gebcd | ed bcgafe cdgba cbgef
egadfb cdbfeg cegd fecab cgb gbdefca cg fgcdab egfdb bfceg | gbdfcae bgc cg cgb
gcafb gcf dcaebfg ecagb gf abcdeg gaef cafbge fdbac fegbdc | fgae cfgab fg bagce
""".strip("\n")


def test_part1():
    assert part1(test_input) == 26


def test_part2():
    assert part2(test_input) == 61229
