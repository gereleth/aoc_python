# Problem statement: https://adventofcode.com/2026/day/9
# %%
from operator import iand, ior
from functools import reduce

day_title = "Peaceful Parlour"
E, N, W, S = 1, 2, 4, 8
DIRS = [E, N, W, S]
FULL = sum(DIRS)
OPPOSITE = {N: S, S: N, E: W, W: E}
CHAR_TO_DIRS = {"-": E + W, "|": N + S, "F": E + S, "J": W + N, "7": W + S, "L": E + N}
DIRS_TO_CHARS = {v: k for k, v in CHAR_TO_DIRS.items()}
DIRS_TO_CHARS[0] = "#"
DRDC = {N: (-1, 0), S: (1, 0), E: (0, 1), W: (0, -1)}
PRINT_MS = {"-": 3, "|": 2, "F": 5, "J": 13, "7": 7, "L": 11}

test_input = """
...#..
......
F...F.
L..7..
......
...#..
""".strip()


test_input_1 = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""".strip()


class Tile:
    def __init__(self, char: str, r: int, c: int):
        dirs = CHAR_TO_DIRS.get(char, 0)
        self.r = r
        self.c = c
        self.walls = 0
        self.connections = 0
        if char == ".":
            self.possible = set(CHAR_TO_DIRS.values())
        elif char == "#":
            self.possible = set((0,))
        else:
            self.possible = set((dirs,))

    def add_walls(self, dirs):
        self.walls |= dirs
        return self

    def add_connections(self, dirs):
        self.connections |= dirs
        return self

    def apply_constraints(self):
        self.possible = set(
            p
            for p in self.possible
            if ((p & self.walls) == 0) and ((p & self.connections) == self.connections)
        )
        new_walls = FULL & ~reduce(ior, self.possible)
        new_connections = reduce(iand, self.possible)
        added_walls = new_walls & ~self.walls
        added_connections = new_connections & ~self.connections
        self.walls = new_walls
        self.connections = new_connections
        return added_walls, added_connections

    def to_char(self):
        if len(self.possible) > 1:
            return "."
        return DIRS_TO_CHARS[self.connections]

    def print_ms(self):
        base = PRINT_MS.get(self.to_char(), 0)
        return base * (1 + self.r + 1000 * self.c)


def solve(text: str, track_connections=False) -> list[list[Tile]]:
    grid: list[list[Tile]] = []
    dirty = set()
    unsolved = set()
    components = {}
    for r, line in enumerate(text.splitlines()):
        row = []
        for c, char in enumerate(line):
            tile = Tile(char, r, c)
            row.append(tile)
            if len(tile.possible) == 1:
                dirty.add((r, c))
            if char != "#":
                components[(r, c)] = set(((r, c),))
                unsolved.add((r, c))
        grid.append(row)
    R = len(grid)
    C = len(grid[0])
    for c in range(C):
        grid[0][c].add_walls(N)
        dirty.add((0, c))
        grid[R - 1][c].add_walls(S)
        dirty.add((R - 1, c))
    for r in range(R):
        grid[r][0].add_walls(W)
        dirty.add((r, 0))
        grid[r][C - 1].add_walls(E)
        dirty.add((r, C - 1))
    while dirty:
        r, c = dirty.pop()
        tile = grid[r][c]
        # print(r, c, tile.possible, tile.walls, tile.connections, end="-> ")
        added_walls, added_connections = tile.apply_constraints()
        for dir in DIRS:
            if added_walls & dir > 0:
                dr, dc = DRDC[dir]
                grid[r + dr][c + dc].add_walls(OPPOSITE[dir])
                dirty.add((r + dr, c + dc))
            if added_connections & dir > 0:
                dr, dc = DRDC[dir]
                grid[r + dr][c + dc].add_connections(OPPOSITE[dir])
                dirty.add((r + dr, c + dc))
                if track_connections:
                    mycomp = components[(r, c)]
                    othercomp = components[(r + dr, c + dc)]
                    if len(mycomp) < len(components):
                        assert mycomp != othercomp, (
                            f"loop detected between {r, c} and {r + dr, c + dc}"
                        )
                        mycomp.update(othercomp)
                        for _r, _c in othercomp:
                            components[(_r, _c)] = mycomp
        if len(tile.possible) == 1 and tile.connections > 0:
            unsolved.discard((r, c))
            components.pop((r, c)).discard((r, c))
        # print(tile.possible)
        if track_connections and len(unsolved) > 0 and len(dirty) == 0:
            # avoid premature closing - put walls between same-component tiles
            for r, c in unsolved:
                tile = grid[r][c]
                mycomp = components[(r, c)]
                for dir in DIRS:
                    if (dir & tile.walls) > 0 or (dir & tile.connections) > 0:
                        continue
                    dr, dc = DRDC[dir]
                    if mycomp == components[(r + dr, c + dc)] and len(mycomp) < len(
                        components
                    ):
                        tile.add_walls(dir)
                        dirty.add((r, c))
                        othertile = grid[r + dr][c + dc]
                        othertile.add_walls(OPPOSITE[dir])
                        dirty.add((r + dr, c + dc))
    return grid


def part1(text_input: str) -> int:
    grid = solve(text_input)
    return sum(tile.print_ms() for row in grid for tile in row)


def part2(text_input: str) -> int:
    grid = solve(text_input, track_connections=True)
    return sum(tile.print_ms() for row in grid for tile in row)


def test_part1():
    assert part1(test_input) == 290521
    assert part1(test_input_1) == 1853455


def test_part2():
    assert part2(test_input) == 662985
    assert part2(test_input_1) == 2663193


# %%
