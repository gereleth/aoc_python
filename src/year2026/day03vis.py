# Problem statement: https://adventofcode.com/2026/day/3

from py5 import Sketch  # , Py5Font
from aocd import get_data
from .day03 import day_title
from statemachine import StateMachine, State

# print(Py5Font.list()) # list available fonts

WIDTH = 1920
HEIGHT = 1080
PADDING = 36
WINDOW_HEIGHT = HEIGHT + 37

SILVER = (153, 153, 204)
GOLD = (230, 230, 94)
TEXT_COLOR = (204, 204, 204)
BACKGROUND = (15, 15, 35)
BACKGROUND_2 = (25, 25, 55)
WHITE = (255, 255, 255)

FONT_SIZE = 16
LEADING = FONT_SIZE


text = get_data(year=2026, day=3, block=True)
text = """
#.###
.##.#
##.##
.#.#.
.##.#
""".strip()
lines = [line for line in text.split()]
size = 40
R = min(size, len(lines))
C = min(size, len(lines[0]))
trees = [(r, c) for r in range(R) for c in range(C) if lines[r][c] == "#"]
trees_set = set(trees)


class VisMachine(StateMachine):
    # data fields
    ticks = 0
    duration = 0
    done = 1.0
    total_1 = 0
    total_2 = 0
    started = False
    tree_one_index = -1
    tree_two_index = -1
    R = R
    C = C
    trees = trees
    trees_set = trees_set
    valid_square = False

    # animation stages

    init = State(initial=True)

    start_tree_one = State()
    next = init.to(start_tree_one)

    def on_enter_start_tree_one(self):
        self.duration = 1
        self.tree_one_index += 1
        self.tree_two_index = self.tree_one_index

    start_tree_two = State()
    next |= start_tree_one.to(start_tree_two)

    def on_enter_start_tree_two(self):
        r1, c1 = self.trees[self.tree_one_index]
        while self.tree_two_index < len(self.trees) - 1:
            self.tree_two_index += 1
            r2, c2 = self.trees[self.tree_two_index]
            if c2 > c1 or True:
                break
        dr, dc = r2 - r1, c2 - c1
        r3, c3 = r2 + dc, c2 - dr
        r4, c4 = r1 + dc, c1 - dr
        self.valid_square = (r3, c3) in self.trees_set and (r4, c4) in self.trees_set
        self.duration = 50 if self.valid_square else 20

    def has_next_tree_two(self):
        return self.tree_two_index + 1 < len(self.trees)

    def has_next_tree_one(self):
        return self.tree_one_index + 2 < len(self.trees)

    next |= start_tree_two.to(start_tree_two, cond="has_next_tree_two")
    next |= start_tree_two.to(start_tree_one, cond="has_next_tree_one")
    # finish animation
    end = State(final=True)

    next |= start_tree_two.to(end, unless="has_next_tree_one")

    # timer to change stages
    def tick(self):
        if not self.started:
            return
        self.ticks += 1
        if self.ticks >= self.duration and not self.current_state.final:
            self.ticks = 0
            self.done = 0.0
            self.next()
        elif self.duration > 0:
            self.done = self.ticks / self.duration


data = VisMachine()
W = min((WIDTH - PADDING) // (data.C), (HEIGHT - PADDING) // (data.R))
background = None


class VisSketch(Sketch):
    def settings(self):
        self.size(WIDTH, WINDOW_HEIGHT)
        self.smooth()

    def setup(self):
        self.window_title(f"Advent of Code 2026 - Day 3 - {day_title}")

        # prepare and measure font
        font = self.create_font("Liberation Mono", FONT_SIZE)
        self.text_font(font)
        self.text_leading(LEADING)

        self.rect_mode(self.CENTER)
        self.text_align(self.CENTER, self.CENTER)

        global background
        background = self.create_graphics(WIDTH, HEIGHT)
        background.begin_draw()
        background.rect_mode(self.CENTER)
        background.background(*BACKGROUND)
        self.draw_walls(graphics=background)
        self.draw_trees(graphics=background)
        background.end_draw()
        data.add_listener(self)

    def mouse_clicked(self):
        data.started = True

    def x(self, c):
        if data.C % 2 == 0:
            x = WIDTH // 2 - W * (data.C // 2) + W * (c + 0.5)
        else:
            x = WIDTH // 2 + W * (c - data.C // 2)
        return x

    def y(self, r):
        if data.R % 2 == 0:
            y = HEIGHT // 2 - W * (data.R // 2) + W * (r + 0.5)
        else:
            y = HEIGHT // 2 + W * (r - data.R // 2)
        return y

    def draw_walls(self, graphics=None):
        g = graphics if graphics else self
        g.push()
        g.fill(*BACKGROUND_2)
        g.stroke(*TEXT_COLOR, 128)
        g.rect(WIDTH // 2, HEIGHT // 2, W * data.C, W * data.R)
        g.pop()

    def draw_trees(self, graphics=None):
        g = graphics if graphics else self
        g.push()
        g.no_stroke()
        for r, c in data.trees:
            g.fill(*TEXT_COLOR, 128)
            g.circle(self.x(c), self.y(r), min(W, 40))
        g.pop()

    def draw_square(self):
        self.push()
        r1, c1 = data.trees[data.tree_one_index]
        r2, c2 = data.trees[data.tree_two_index]
        dr, dc = r2 - r1, c2 - c1
        r3, c3 = r2 + dc, c2 - dr
        r4, c4 = r1 + dc, c1 - dr
        self.fill(*WHITE)
        self.no_stroke()
        self.circle(self.x(c1), self.y(r1), min(W, 40))
        self.circle(self.x(c2), self.y(r2), min(W, 40))
        if (r3, c3) in data.trees_set and (r4, c4) in data.trees_set:
            self.stroke(*GOLD)
            self.stroke_weight(6)
        else:
            self.stroke(*TEXT_COLOR)
            self.stroke_weight(3)
        self.line(self.x(c1), self.y(r1), self.x(c2), self.y(r2))
        self.line(self.x(c2), self.y(r2), self.x(c3), self.y(r3))
        self.line(self.x(c3), self.y(r3), self.x(c4), self.y(r4))
        self.line(self.x(c4), self.y(r4), self.x(c1), self.y(r1))
        self.pop()

    def on_exit_start_tree_two(self):
        if not data.valid_square:
            return
        # background.begin_draw()
        # background.stroke(*GOLD)
        # background.stroke_weight(1)
        # background.no_fill()
        # r1, c1 = data.trees[data.tree_one_index]
        # r2, c2 = data.trees[data.tree_two_index]
        # dr, dc = r2 - r1, c2 - c1
        # r3, c3 = r2 + dc, c2 - dr
        # r4, c4 = r1 + dc, c1 - dr
        # background.line(self.x(c1), self.y(r1), self.x(c2), self.y(r2))
        # background.line(self.x(c2), self.y(r2), self.x(c3), self.y(r3))
        # background.line(self.x(c3), self.y(r3), self.x(c4), self.y(r4))
        # background.line(self.x(c4), self.y(r4), self.x(c1), self.y(r1))
        # background.end_draw()

    def draw(self):
        data.tick()

        self.image(background, 0, 0)
        self.draw_square()
