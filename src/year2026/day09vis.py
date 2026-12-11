# Problem statement: https://adventofcode.com/2026/day/9

from py5 import Sketch
from aocd import get_data
from .day09 import (
    solve,
    Tile,
    day_title,
    DIRS,
    DRDC,
    OPPOSITE,
    N,
    S,
    E,
    W,
    test_input_1,
    CHAR_TO_DIRS,
)

WIDTH = 1920
HEIGHT = 1080
PADDING = 36
WINDOW_HEIGHT = HEIGHT + 37

SILVER = (153, 153, 204)
GOLD = (230, 230, 94)
TEXT_COLOR = (204, 204, 204)
LAMP_COLOR = (170, 170, 170)
BACKGROUND = (15, 15, 35)
BACKGROUND_2 = (25, 25, 55)
WHITE = (255, 255, 255)

FONT_SIZE = 16
LEADING = FONT_SIZE

# text = get_data(year=2026, day=9, block=True)
text = test_input_1
lines = text.splitlines()
grid = solve(text, track_connections=True)
R = len(grid)
C = len(grid[0])
CELL_SIZE = min((WIDTH - PADDING) // C, (HEIGHT - PADDING) // R)


def sx(c):
    return WIDTH // 2 + (c - C // 2 + 0.5 * (C % 2 == 0)) * CELL_SIZE


def sy(r):
    return HEIGHT // 2 - (r - R // 2 + 0.5 * (R % 2 == 0)) * CELL_SIZE


def solve_with_steps(text: str, track_connections=True, ordered=True):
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
    yield (("init", dirty))
    while dirty:
        if ordered:
            r, c = max(dirty, key=lambda x: (x[0], -x[1]))
            dirty.discard((r, c))
        else:
            r, c = dirty.pop()
        yield (("process", r, c))
        tile = grid[r][c]
        added_walls, added_connections = tile.apply_constraints()
        for dir in DIRS:
            if added_walls & dir > 0:
                dr, dc = DRDC[dir]
                grid[r + dr][c + dc].add_walls(OPPOSITE[dir])
                yield (("wall", r, c, dir, False))
                dirty.add((r + dr, c + dc))
                yield ("dirty", r + dr, c + dc)
            if added_connections & dir > 0:
                dr, dc = DRDC[dir]
                grid[r + dr][c + dc].add_connections(OPPOSITE[dir])
                yield (("conn", r, c, dir))
                dirty.add((r + dr, c + dc))
                yield ("dirty", r + dr, c + dc)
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
            yield (("part2",))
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
                        yield (("wall", r, c, dir, True))
                        tile.add_walls(dir)
                        dirty.add((r, c))
                        yield (("dirty", r, c))
                        othertile = grid[r + dr][c + dc]
                        yield (("dirty", r + dr, c + dc))
                        othertile.add_walls(OPPOSITE[dir])
                        dirty.add((r + dr, c + dc))


BIG_MODE = CELL_SIZE < 20
search = solve_with_steps(text, track_connections=True, ordered=not BIG_MODE)
background = None
dirty = set()
spotlight = None


class VisSketch(Sketch):
    def settings(self):
        self.size(WIDTH, WINDOW_HEIGHT)
        self.smooth()

    def setup(self):
        self.window_title(f"Advent of Code 2026 - Day 9 - {day_title}")

        self.rect_mode(self.CENTER)
        self.text_align(self.CENTER, self.CENTER)

        global background
        background = self.create_graphics(WIDTH, HEIGHT)
        self.draw_initial()

    def draw_initial(self):
        background.begin_draw()
        background.rect_mode(self.CENTER)
        background.background(*BACKGROUND)
        background.stroke(*TEXT_COLOR)
        background.stroke_weight(2)
        background.fill(*BACKGROUND_2)
        background.rect(WIDTH // 2, HEIGHT // 2, CELL_SIZE * C, CELL_SIZE * R)
        if not BIG_MODE:
            # grid lines
            background.stroke_weight(2)
            background.stroke(*TEXT_COLOR, 128)
            for r in range(R - 1):
                background.line(sx(0 - 0.5), sy(r + 0.5), sx(C - 0.5), sy(r + 0.5))
            for c in range(C - 1):
                background.line(sx(c + 0.5), sy(0 - 0.5), sx(c + 0.5), sy(R - 0.5))
        for r, line in enumerate(lines):
            for c, char in enumerate(line):
                if char == "#":
                    background.push()
                    background.fill(*TEXT_COLOR, 128)
                    background.stroke(*TEXT_COLOR)
                    background.stroke_weight(2)
                    background.rect(sx(c), sy(r), CELL_SIZE, CELL_SIZE)
                    background.pop()
                elif char != ".":
                    background.push()
                    background.stroke(*TEXT_COLOR)
                    background.stroke_weight(3 if BIG_MODE else 6)
                    dirs = CHAR_TO_DIRS[char]
                    for dir in DIRS:
                        if dir & dirs > 0:
                            dr, dc = DRDC[dir]
                            background.line(
                                sx(c), sy(r), sx(c + dc / 2), sy(r + dr / 2)
                            )
                    background.pop()

        background.end_draw()

    def draw_conn(self, r, c, dir):
        background.begin_draw()
        background.push()
        background.stroke(*SILVER)
        background.stroke_weight(3 if BIG_MODE else 12)
        dr, dc = DRDC[dir]
        background.line(sx(c), sy(r), sx(c + dc), sy(r + dr))
        background.pop()
        background.end_draw()

    def draw_wall(self, r, c, dir, is_part_2):
        background.begin_draw()
        background.push()
        if is_part_2:
            background.stroke(*GOLD)
            background.stroke_weight(4)
        else:
            background.stroke(*SILVER)
            background.stroke_weight(3)
        dr, dc = DRDC[dir]
        x1, y1 = sx(c), sy(r)
        x2, y2 = sx(c + dc), sy(r + dr)
        x0, y0 = (x1 + x2) / 2, (y1 + y2) / 2
        dl = CELL_SIZE / 10
        background.line(x0 - dl, y0 + dl, x0 + dl, y0 - dl)
        background.line(x0 - dl, y0 - dl, x0 + dl, y0 + dl)
        background.pop()
        background.end_draw()

    def draw_dirty(self):
        self.push()
        self.stroke_weight(2)
        self.stroke(*SILVER)
        self.no_fill()
        for r, c in dirty:
            self.circle(sx(c), sy(r), CELL_SIZE / 2)
        self.pop()

    def draw_spotlight(self):
        if spotlight is None:
            return
        self.push()
        self.stroke_weight(2)
        self.stroke(*GOLD)
        self.no_fill()
        r, c = spotlight
        self.circle(sx(c), sy(r), CELL_SIZE / 2)
        self.circle(sx(c), sy(r), 1.5 * CELL_SIZE / 2)
        self.pop()

    def draw(self):
        # data.tick()
        global spotlight
        self.image(background, 0, 0)
        if BIG_MODE:
            try:
                for _ in range(200):
                    step = next(search)
                    if step[0] == "conn":
                        self.draw_conn(*step[1:])
                    elif step[0] == "wall" and step[-1]:
                        self.draw_wall(*step[1:])
            except StopIteration:
                pass
        else:
            if self.frame_count > 300 and self.frame_count % 10 == 0:
                try:
                    step = next(search)
                    if step[0] == "init":
                        dirty.update(step[1])
                    elif step[0] == "process":
                        dirty.discard(step[1:])
                        spotlight = step[1:]
                    elif step[0] == "conn":
                        self.draw_conn(*step[1:])
                    elif step[0] == "wall":
                        self.draw_wall(*step[1:])
                    elif step[0] == "dirty":
                        dirty.add(step[1:])
                    elif step[0] == "part2":
                        spotlight = None
                except StopIteration:
                    spotlight = None
                    pass
            self.draw_dirty()
            self.draw_spotlight()
