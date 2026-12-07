# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "z3-solver>=5.5.0.0",
# ]
# ///
from collections import defaultdict, deque

from z3 import FreshReal, Solver


def part1() -> tuple[int, int]:
    with open("2026/data/input07.txt", "r") as fp:
        data = fp.read().splitlines()

    coords = {}
    instructions = {}

    for line in data:
        match line.strip().split():
            case [name, _, _, coord]:
                x, y = map(int, coord.split(","))
                instructions[name] = (int(x), int(y))
            case [name, _, coord, _, base]:
                dx, dy = map(int, coord.split(","))
                instructions[name] = ((dx, dy), base)
            case [name, _, _, first, _, second]:
                instructions[name] = (first, second)
            case _:
                if line.strip():
                    raise ValueError("Unknown")

    q = deque(["SHOVEL"])
    while q:
        cd = q.popleft()
        nxt = instructions[cd]
        if isinstance(nxt[0], str):
            # between
            c1, c2 = nxt
            if c1 in coords and c2 in coords:
                x1, y1 = coords[c1]
                x2, y2 = coords[c2]
                cx = (x1 + x2) / 2
                cy = (y1 + y2) / 2
                coords[cd] = (int(cx), int(cy))
            else:
                if c1 not in coords:
                    q.append(c1)
                if c2 not in coords:
                    q.append(c2)
        elif isinstance(nxt[0], int):
            # direct
            cx, cy = nxt
            coords[cd] = (cx, cy)
        elif isinstance(nxt[0], tuple):
            # delta coord
            if nxt[1] in coords:
                dx, dy = nxt[0]
                x, y = coords[nxt[1]]
                coords[cd] = (x + dx, y + dy)
            else:
                q.append(nxt[1])
        else:
            raise TypeError("Unknown")

        if cd not in coords:
            q.append(cd)

    return coords.get("SHOVEL")


def part2() -> tuple[int, int]:
    with open("2026/data/input07.txt", "r") as fp:
        data = fp.read().splitlines()

    solver = Solver()
    ps = defaultdict(lambda: (FreshReal(), FreshReal()))

    for line in data:
        match line.strip().split():
            case [name, _, _, coord]:
                x, y = map(int, coord.split(","))
            case [name, _, coord, _, base]:
                dx, dy = map(int, coord.split(","))
                bx, by = ps[base]
                x, y = bx + dx, by + dy
            case [name, _, _, first, _, second]:
                ax, ay = ps[first]
                bx, by = ps[second]
                x, y = (ax + bx) / 2, (ay + by) / 2

        px, py = ps[name]
        solver.add(px == x, py == y)

    solver.check()
    model = solver.model()
    return tuple(model[coord] for coord in ps["X"])


print(part1())
print(part2())
