# Problem statement: https://adventofcode.com/2026/day/7

from py5 import Sketch  # , Py5Font
from aocd import get_data
from .day07 import (
    solve,
    day_title,
)
from math import sin, cos, pi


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

text = get_data(year=2026, day=7, block=True)
solution = solve(text, "X")

print(len(solution.keys()), "variables in solution")
free_points = set(
    key
    for expr in solution.values()
    for key in expr.keys()
    if key != 1 and key not in solution
)
print(len(free_points), "free variables")
for key in ["QBGSH", "RVPWKC", "PVFR"]:
    print(key, solution.get(key, "free"))
static_points = {}
dep_points = {}
free_pos = {}
dep_pos = {}

for var, expr in solution.items():
    replace = set()
    for key in expr.keys():
        if key == 1 or key in free_points:
            continue
        replace.add(key)
    while replace:
        key = replace.pop()
        coef = expr.pop(key)
        replace_with = solution[key]
        for rkey, rcoef in replace_with.items():
            expr[rkey] = expr.get(rkey, 0) + coef * rcoef
            if rkey in solution:
                replace.add(rkey)
    expr = {k: v for k, v in expr.items() if v != 0}
    if len(expr) == 1 and 1 in expr:
        # this point is static
        coord = expr[1]
        static_points[var] = (coord.real, coord.imag)
    else:
        dep_points[var] = expr
print(len(static_points), "static points")
print(len(dep_points), "dependent points")

betweens = []
offsets = []
for line in text.splitlines():
    if "between" in line:
        name, _, _, a, _, b = line.split()
        if all(n in static_points for n in [name, a, b]):
            continue
        betweens.append((name, a, b))
    if "from" in line:
        name, _, _, _, other = line.split()
        if all(n in static_points for n in [name, other]):
            continue
        offsets.append((name, other))
print(len(betweens), "betweens")
print(len(offsets), "offsets")
# betweens = betweens[:100]


X0 = 13_091
Y0 = 14_091
XC = 13_600
YC = 13_600
R = 2_000
SXY = 10_000


def sx(wx):
    return WIDTH // 2 + HEIGHT * (wx - X0) / SXY


def sy(wy):
    return HEIGHT // 2 - HEIGHT * (wy - Y0) / SXY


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

    def mouse_dragged(self):
        screen_x = self._get_mouse_x()
        world_x = (screen_x - WIDTH // 2) * SXY / HEIGHT + X0
        # print("x=", world_x)
        screen_y = self._get_mouse_y()
        world_y = -(screen_y - HEIGHT // 2) * SXY / HEIGHT + Y0
        # print("y=", world_y)
        global XC, YC
        XC, YC = world_x, world_y

    def draw_static_points(self):
        self.push()
        self.fill(*TEXT_COLOR)
        for x, y in static_points.values():
            self.circle(sx(x), sy(y), 10)
        self.pop()

    def draw_free_points(self):
        self.push()
        self.fill(*SILVER)
        for x, y in free_pos.values():
            self.circle(sx(x), sy(y), 10)
        self.pop()

    def draw_dep_points(self):
        self.push()
        self.fill(*GOLD)
        for x, y in dep_pos.values():
            self.circle(sx(x), sy(y), 10)
        self.pop()

    def draw_between_edges(self):
        self.push()
        self.no_fill()
        self.stroke(*SILVER, 128)
        self.stroke_weight(1)
        for n, a, b in betweens:
            posn = dep_pos.get(n, static_points.get(n, free_pos.get(n, None)))
            posa = dep_pos.get(a, static_points.get(a, free_pos.get(a, None)))
            posb = dep_pos.get(b, static_points.get(b, free_pos.get(b, None)))
            self.line(
                sx(posa[0]),
                sy(posa[1]),
                sx(posn[0]),
                sy(posn[1]),
            )
            self.line(
                sx(posn[0]),
                sy(posn[1]),
                sx(posb[0]),
                sy(posb[1]),
            )
            # if self.frame_count % 503 == 0:
            #     print(posa, posn, posb)
        self.pop()

    def draw_offset_edges(self):
        self.push()
        self.no_fill()
        self.stroke(*SILVER)
        self.stroke_weight(2)
        for a, b in offsets:
            posa = dep_pos.get(a, static_points.get(a, free_pos.get(a, None)))
            posb = dep_pos.get(b, static_points.get(b, free_pos.get(b, None)))
            self.line(
                sx(posa[0]),
                sy(posa[1]),
                sx(posb[0]),
                sy(posb[1]),
            )
        self.pop()

    def draw_targets(self):
        self.push()
        x, y = static_points["SHOVEL"]
        self.no_fill()
        self.stroke_weight(5)
        self.stroke(*SILVER)
        self.circle(sx(x), sy(y), 20)
        x, y = static_points["X"]
        self.stroke(*GOLD)
        self.circle(sx(x), sy(y), 20)
        self.pop()

    def draw(self):
        # data.tick()
        self.image(background, 0, 0)

        nf = len(free_points)
        phase = pi * self.frame_count / 150
        for i, key in enumerate(free_points):
            angle = 2 * pi * i / nf
            free_pos[key] = (XC + R * cos(angle + phase), YC + R * sin(angle + phase))

        for var, expr in dep_points.items():
            coord = sum(
                coef if var == 1 else coef * (free_pos[var][0] + 1j * free_pos[var][1])
                for var, coef in expr.items()
            )
            dep_pos[var] = (coord.real, coord.imag)
        self.draw_between_edges()
        self.draw_offset_edges()
        self.draw_static_points()
        self.draw_dep_points()
        self.draw_free_points()
        self.draw_targets()
