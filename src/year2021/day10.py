# Problem statement: https://adventofcode.com/2021/day/10

day_title = "Syntax Scoring"

CLOSING = dict(tuple(x) for x in "() [] {} <>".split())
CORRUPTED_SCORES = {
    ")": 3,
    "]": 57,
    "}": 1197,
    ">": 25137,
}
COMPLETION_SCORES = {
    ")": 1,
    "]": 2,
    "}": 3,
    ">": 4,
}


def score_line(line: str) -> tuple[int, bool]:
    opened = []
    for char in line:
        if char in "([{<":
            opened.append(char)
        elif char == CLOSING[opened[-1]]:
            opened.pop()
        else:
            return CORRUPTED_SCORES[char], True
    score = 0
    while opened:
        score = score * 5 + COMPLETION_SCORES[CLOSING[opened.pop()]]
    return score, False


def part1(text_input: str) -> int:
    total = sum(
        score
        for line in text_input.split("\n")
        for score, corrupted in [score_line(line)]
        if corrupted
    )
    return total


def part2(text_input: str) -> int:
    scores = [
        score
        for line in text_input.split("\n")
        for score, corrupted in [score_line(line)]
        if not corrupted
    ]
    scores.sort()
    return scores[len(scores) // 2]


test_input = """
[({(<(())[]>[[{[]{<()<>>
[(()[<>])]({[<{<<[]>>(
{([(<{}[<>[]}>{[]{[(<()>
(((({<>}<{<{<>}{[]{[]{}
[[<[([]))<([[{}[[()]]]
[{[{({}]{}}([{[{{{}}([]
{<[[]]>}<{[{[{[]{()[[[]
[<(<(<(<{}))><([]([]()
<{([([[(<>()){}]>(<<{{
<{([{{}}[<[[[<>{}]]]>[]]
""".strip("\n")


def test_part1():
    assert part1(test_input) == 26397


def test_part2():
    assert part2(test_input) == 288957
