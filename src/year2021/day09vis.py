# Problem statement: https://adventofcode.com/2021/day/9

from matplotlib import pyplot as plt
import matplotlib.animation as animation
import numpy as np

from aocd import data
from .day09 import day_title, test_input, SmokeBasin


def run():
    fig, ax = plt.subplots(figsize=(12, 9), facecolor="#08306b")
    ax.axis("off")
    ax.axis("equal")

    basin = SmokeBasin(data)
    heights = np.array(basin.lines)
    flood = heights.copy()
    lows = list(basin.iter_low_points())

    def can_go(r, c, h, r1, c1, h1):
        return h1 < 9 and h1 > h

    sizes = []
    for r, c, _ in basin.iter_low_points():
        flooded = basin.flood_fill(r, c, can_go)
        for r, c in flooded:
            flood[r, c] = 1
        sizes.append(flooded)
    sizes.sort(key=len)
    for flooded in sizes[-3:]:
        for r, c in flooded:
            flood[r, c] = 6

    im = ax.imshow(heights, interpolation="none", cmap="terrain", vmin=0, vmax=11)
    xs = [low[1] for low in lows]
    ys = [low[0] for low in lows]
    (sc,) = ax.plot(
        [],
        [],
        "w+",
        ms=6,
        mew=1.5,
    )
    fig.tight_layout()
    h0 = 0

    def animate(i):
        nonlocal h0
        h0 += 1
        if h0 > 15:
            h0 = -2
        if h0 < 0:
            sc.set_data([], [])
            im.set_array(heights)
        elif h0 <= 9:
            sc.set_data(xs, ys)
            temp = heights.copy()
            temp[temp < min(h0, 9)] = 1
            im.set_array(temp)
        else:
            sc.set_data(xs, ys)
            im.set_array(flood)
        return (im, sc)

    ani = animation.FuncAnimation(
        fig,
        animate,
        interval=500,
        blit=False,
        frames=24 * 15,
        # repeat_delay=3000,
    )

    # writer = animation.FFMpegWriter(fps=24, metadata=dict(artist="me"), bitrate=1800)
    # ani.save("day_04.mp4", writer=writer)

    plt.show()
