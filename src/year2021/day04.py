# Problem statement: https://adventofcode.com/2021/day/4

day_title = "Giant Squid"


class BingoBoard:
    def __init__(self, text: str):
        W, H = 5, 5
        numbers = [int(i) for i in text.split()]
        self.cols = [set(numbers[r * H + c] for r in range(H)) for c in range(W)]
        self.rows = [set(numbers[r * H + c] for c in range(W)) for r in range(H)]
        self.win = False
        self.score = 0

    def mark(self, number: int):
        for box in (*self.cols, *self.rows):
            box.discard(number)
            if len(box) == 0:
                self.win = True
                self.score = number * sum(n for col in self.cols for n in col)


def part1(text_input: str) -> int:
    sequence, *boards = text_input.split("\n\n")
    sequence = [int(i) for i in sequence.split(",")]
    boards = [BingoBoard(b) for b in boards]
    for number in sequence:
        for board in boards:
            board.mark(number)
            if board.win:
                return board.score


def part2(text_input: str) -> int:
    sequence, *boards = text_input.split("\n\n")
    sequence = [int(i) for i in sequence.split(",")]
    boards = [BingoBoard(b) for b in boards]
    still_to_win = len(boards)
    for number in sequence:
        for board in boards:
            if board.win:
                continue
            board.mark(number)
            if board.win:
                still_to_win -= 1
            if still_to_win == 0:
                return board.score


test_input = """
7,4,9,5,11,17,23,2,0,14,21,24,10,16,13,6,15,25,12,22,18,20,8,19,3,26,1

22 13 17 11  0
 8  2 23  4 24
21  9 14 16  7
 6 10  3 18  5
 1 12 20 15 19

 3 15  0  2 22
 9 18 13 17  5
19  8  7 25 23
20 11 10 24  4
14 21 16 12  6

14 21 17 24  4
10 16 15  9 19
18  8 23 26 20
22 11 13  6  5
 2  0 12  3  7
""".strip("\n")


def test_part1():
    assert part1(test_input) == 4512


def test_part2():
    assert part2(test_input) == 1924
