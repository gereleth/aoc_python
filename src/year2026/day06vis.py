# Problem statement: https://adventofcode.com/2026/day/3

from py5 import Sketch  # , Py5Font
from aocd import get_data
from .day06 import (
    parse_connections,
    untangle_to_diagonals,
    # row_col_from_diagonals,
    day_title,
)
from statemachine import StateMachine, State
from math import sqrt
# import random

# print(Py5Font.list()) # list available fonts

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


def ease_in_out_quint(t: float) -> float:
    """Very dramatic speed-up and slow-down."""
    return 16 * t**5 if t < 0.5 else 1 - pow(-2 * t + 2, 5) / 2


text = get_data(year=2026, day=6, block=True)
conn = parse_connections(text)
size = round(sqrt(len(conn)))

# show a subset of data because the full thing is too big
subsize = 9
diagonals = untangle_to_diagonals(conn)
subdiagonals = diagonals[:subsize]
for i in range(subsize - 1):
    diagonal = diagonals[subsize + i]
    L = len(diagonal)
    subdiagonals.append(diagonal[i + 1 : L - i - 1])
diagonals = subdiagonals
subset = set(x for d in diagonals for x in d)
conn = {k: v.intersection(subset) for k, v in conn.items() if k in subset}
size = subsize
# print(diagonals)

initial_positions = {}
H = 0.8 * min(WIDTH, HEIGHT)
for i, lamp in enumerate(sorted(conn.keys())):
    x = WIDTH * 0.75 + H * ((i % size) / size - 0.5)
    y = HEIGHT * 0.5 + H * ((i // size) / size - 0.5)
    initial_positions[lamp] = (x, y)
final_positions = {}
for d, diagonal in enumerate(diagonals):
    for i, val in enumerate(diagonal):
        x = WIDTH * 0.27 + 1.5 * H * (d / size - 1) / (2 * sqrt(2))
        y = HEIGHT * 0.5 + 1.5 * H * (-0.5 * min(d, 2 * size - 2 - d) + i) / (
            size * sqrt(2)
        )
        final_positions[val] = (x, y)


class VisMachine(StateMachine):
    # data fields
    ticks = 0
    duration = 0
    done = 1.0
    started = False
    tangled = set(conn.keys())
    moving = set()
    untangled = set()
    lamps = [x for d in diagonals for x in d]
    index = -1
    # animation stages

    init = State(initial=True)

    show = State()
    next = init.to(show)

    def on_enter_show(self):
        self.duration = 30
        self.index += 1
        self.untangled.update(self.moving)
        self.moving.clear()
        self.moving.add(self.lamps[self.index])
        self.tangled.difference_update(self.moving)

    def finished(self):
        return self.index + 1 == len(self.lamps)

    def get_xy(self, lamp):
        if lamp in self.tangled:
            return initial_positions[lamp]
        elif lamp in self.untangled:
            return final_positions[lamp]
        x1, y1 = initial_positions[lamp]
        x2, y2 = final_positions[lamp]
        done = ease_in_out_quint(self.done)
        return x1 + (x2 - x1) * done, y1 + (y2 - y1) * done

    def on_enter_end(self):
        self.untangled.update(self.moving)
        self.moving.clear()

    end = State(final=True)
    next |= show.to(show, unless="finished")
    next |= show.to(end)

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
W = min((WIDTH - PADDING) // (size), (HEIGHT - PADDING) // (size))
W = round(W / sqrt(2))
background = None


class VisSketch(Sketch):
    def settings(self):
        self.size(WIDTH, WINDOW_HEIGHT)
        self.smooth()

    def setup(self):
        self.window_title(f"Advent of Code 2026 - Day 6 - {day_title}")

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
        self.draw_lamps(background)
        background.end_draw()
        data.add_listener(self)

    def mouse_clicked(self):
        data.started = True

    def draw_lamps(self, graphics=None):
        g = graphics if graphics else self
        if g == self:
            g.push()
            g.no_fill()
            for lamp in data.moving:
                myx, myy = data.get_xy(lamp)
                for other in conn[lamp]:
                    if other in data.untangled:
                        g.stroke(*WHITE)
                        g.stroke_weight(4)
                    else:
                        g.stroke(*SILVER)
                        g.stroke_weight(2)
                    otherx, othery = data.get_xy(other)
                    g.line(myx, myy, otherx, othery)
            g.no_stroke()
            g.fill(*LAMP_COLOR)
            for lamp in data.moving:
                x, y = data.get_xy(lamp)
                g.circle(x, y, min(W, 40))
                for other in conn[lamp]:
                    x, y = data.get_xy(other)
                    g.circle(x, y, min(W, 40))
            g.pop()
        else:
            g.push()
            g.no_fill()
            g.stroke(*SILVER)
            g.stroke_weight(2)
            for lamp in data.tangled.union(data.untangled):
                myx, myy = data.get_xy(lamp)
                for other in conn[lamp]:
                    if (lamp > other) or (other in data.moving):
                        continue
                    otherx, othery = data.get_xy(other)
                    g.line(myx, myy, otherx, othery)
            g.no_stroke()
            g.fill(*LAMP_COLOR)
            for lamp in data.tangled.union(data.untangled):
                x, y = data.get_xy(lamp)
                g.circle(x, y, min(W, 40))
            g.pop()

    def on_enter_show(self):
        background.begin_draw()
        background.background(*BACKGROUND)
        self.draw_lamps(background)
        background.end_draw()

    def on_enter_end(self):
        background.begin_draw()
        background.background(*BACKGROUND)
        self.draw_lamps(background)
        background.end_draw()

    def draw(self):
        data.tick()

        self.image(background, 0, 0)
        if data.current_state == data.show:
            self.draw_lamps()
