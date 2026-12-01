# Problem statement: https://adventofcode.com/2021/day/9

from matplotlib import pyplot as plt
import matplotlib.animation as animation
import numpy as np
import heapq
from math import inf

from aocd import data
from .day15 import day_title, ChitonCave


class ChitonCaveVis(ChitonCave):
    def search(self):
        # state is (cost_so_far, last_point)
        queue = [(0, self.start)]
        while queue:
            cost_so_far, (r, c) = heapq.heappop(queue)
            for rn, cn, hn in self.iter_neighbours(r, c):
                if self.cost_of_reaching.get((rn, cn), inf) > cost_so_far + hn:
                    yield ((rn, cn, cost_so_far + hn))
                    self.cost_of_reaching[(rn, cn)] = cost_so_far + hn
                    if (rn, cn) == self.finish:
                        continue
                    heapq.heappush(
                        queue,
                        (
                            cost_so_far + hn,
                            (rn, cn),
                        ),
                    )
        return self.cost_of_reaching[self.finish]


def run():
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12, 9), facecolor="#222", width_ratios=[0.2, 0.8]
    )
    for ax in (ax1, ax2):
        ax.axis("off")
        ax.axis("equal")

    cave1 = ChitonCaveVis(data, expand=False)
    cave2 = ChitonCaveVis(data, expand=True)
    risks1 = np.array(cave1.lines)
    costs1 = np.zeros_like(risks1) + np.nan
    costs1[0, 0] = 0
    search1 = iter(cave1.search())
    risks2 = np.array(cave2.lines)
    costs2 = np.zeros_like(risks2) + np.nan
    costs2[0, 0] = 0
    search2 = iter(cave2.search())

    ax1.imshow(risks1, interpolation="none", cmap="gray", vmin=0, vmax=20)
    im1 = ax1.imshow(costs1, cmap="viridis", vmin=0, vmax=400)

    ax2.imshow(risks2, interpolation="none", cmap="gray", vmin=0, vmax=20)
    im2 = ax2.imshow(costs2, cmap="viridis", vmin=0, vmax=3000)

    fig.tight_layout()

    def animate(i):
        try:
            for _ in range(max(1, cave1.R * cave1.C // 200)):
                r, c, h = next(search1)
                costs1[r, c] = h
        except StopIteration:
            pass
        try:
            for _ in range(max(1, cave2.R * cave2.C // 200)):
                r, c, h = next(search2)
                costs2[r, c] = h
        except StopIteration:
            pass
        im1.set_array(costs1)
        im2.set_array(costs2)
        return (im1, im2)

    ani = animation.FuncAnimation(
        fig,
        animate,
        interval=40,
        blit=False,
        frames=24 * 15,
        # repeat_delay=3000,
    )

    # writer = animation.FFMpegWriter(fps=24, metadata=dict(artist="me"), bitrate=1800)
    # ani.save("day_04.mp4", writer=writer)

    plt.show()
