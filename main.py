import colorsys
import math
import turtle

import recorder

# ------------------------------------------------------------ settings
ORDER = 14                       # the paper is folded this many times -> 2**14 = 16,384 segments per dragon
STEP = 44                        # segments drawn before the screen refreshes (smaller = slower)
BLOCK = 64                       # the color changes every BLOCK segments
BG = "#05030f"
SIZE = 330                       # half width of the picture, in turtle units

screen = turtle.Screen()
screen.setup(720, 720)
screen.bgcolor(BG)
screen.title("Four Dragons")
screen.tracer(0)

recorder.start("four_dragons", every=1, zoom=1.5)


# ------------------------------------------------------------ one dragon = the folded paper strip
def dragon_points(order):
    """Corners of the dragon curve (unit steps). Every fold adds a copy of the path, turned 90 degrees."""
    turns = []
    for _ in range(order):
        turns = turns + [1] + [-t for t in reversed(turns)]
    x = y = 0
    dx, dy = 1, 0
    pts = [(0, 0), (1, 0)]
    x, y = 1, 0
    for t in turns:
        dx, dy = (-dy, dx) if t == 1 else (dy, -dx)
        x, y = x + dx, y + dy
        pts.append((x, y))
    return pts


base = dragon_points(ORDER)
xs, ys = [p[0] for p in base], [p[1] for p in base]
cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2


def rotated(k):
    """The dragon, turned k * 90 degrees around its start; all four meet in the centre."""
    c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
    return [(x * c - y * s, x * s + y * c) for x, y in base]


dragons = [rotated(k) for k in range(4)]
reach = max(max(abs(x), abs(y)) for d in dragons for x, y in d)
scale = SIZE / reach
dragons = [[(x * scale, y * scale) for x, y in d] for d in dragons]

# ------------------------------------------------------------ draw all four together
HUES = [0.93, 0.52, 0.12, 0.75]                    # pink, cyan, gold, violet


def colour(d, u):
    return "#%02x%02x%02x" % tuple(int(255 * v) for v in
                                   colorsys.hsv_to_rgb((HUES[d] + 0.16 * u) % 1, 0.85 - 0.25 * u, 1.0))


pens = []
for d in range(4):
    p = turtle.Turtle(visible=False)
    p.speed(0)
    p.penup()
    p.goto(dragons[d][0])
    p.width(2)
    p.pendown()
    pens.append(p)

total = len(dragons[0]) - 1
for i in range(1, total + 1):
    for d in range(4):
        if (i - 1) % BLOCK == 0:
            pens[d].pencolor(colour(d, i / total))
        pens[d].goto(dragons[d][i])
    if i % STEP == 0:
        screen.update()
screen.update()

recorder.stop(hold=3)
turtle.done()
