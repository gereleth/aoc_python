# Problem statement: https://adventofcode.com/2026/day/7

from py5 import Sketch  # , Py5Font
from aocd import get_data
from .day09 import solve, day_title, DIRS, DRDC
from statemachine import StateMachine, State
from math import sin, cos, pi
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

text = get_data(year=2026, day=9, block=True)
grid = solve(text, track_connections=True)
R = len(grid)
C = len(grid[0])
W = min((WIDTH - PADDING) // C, (HEIGHT - PADDING) // R)


def sx(c):
    return WIDTH // 2 + (c - C // 2) * W


def sy(r):
    return HEIGHT // 2 - (r - R // 2) * W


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
        background.end_draw()

    def draw(self):
        # data.tick()
        self.image(background, 0, 0)
        self.push()
        self.stroke(*GOLD)
        self.stroke_weight(2)
        for r, row in enumerate(grid):
            for c, tile in enumerate(row):
                if tile.to_char() == "#":
                    continue
                for dir in DIRS[:2]:
                    if dir & tile.connections > 0:
                        dr, dc = DRDC[dir]
                        self.line(sx(c), sy(r), sx(c + dc), sy(r + dr))
        self.pop()
