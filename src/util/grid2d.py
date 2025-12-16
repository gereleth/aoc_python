class GridBase:
    NEIGHBOURHOOD_4 = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    NEIGHBOURHOOD_8 = [
        (-1, -1),
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 1),
        (1, -1),
        (1, 0),
        (1, 1),
    ]

    def __init__(self, text: str):
        self.lines = text.split("\n")
        self.R, self.C = len(self.lines), len(self.lines[0])

    def iter_points(self):
        for r, line in enumerate(self.lines):
            for c, char in enumerate(line):
                yield r, c, char

    def iter_neighbours(self, r: int, c: int, connectivity_4=True):
        directions = self.NEIGHBOURHOOD_4 if connectivity_4 else self.NEIGHBOURHOOD_8
        for dr, dc in directions:
            if r + dr >= self.R or r + dr < 0 or c + dc >= self.C or c + dc < 0:
                continue
            yield (r + dr, c + dc, self.lines[r + dr][c + dc])

    def flood_fill(self, r: int, c: int, can_go):
        check = set([(r, c)])
        flooded = set()
        while check:
            next_check = set()
            for r, c in check:
                flooded.add((r, c))
                h = self.lines[r][c]
                for rn, cn, hn in self.iter_neighbours(r, c):
                    if (
                        can_go(r, c, h, rn, cn, hn)
                        and (rn, cn) not in flooded
                        and (rn, cn) not in check
                    ):
                        next_check.add((rn, cn))
            check = next_check
        return flooded
