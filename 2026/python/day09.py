import copy
from collections import defaultdict, deque

traces = {"|", "-", "F", "7", "L", "J"}

# tile: TBLR
neighbours: dict[str, list[set[str]]] = {
    "|": [{"|", "F", "7"}, {"|", "L", "J"}, {"|", "J", "7"}, {"|", "L", "F"}],
    "-": [{"-", "L", "J"}, {"-", "F", "7"}, {"-", "L", "F"}, {"-", "7", "J"}],
    "F": [{"L", "J", "-"}, {"|", "J", "L"}, {"|", "7", "J"}, {"-", "7", "J"}],
    "7": [{"-", "L", "J"}, {"|", "J", "L"}, {"-", "L", "F"}, {"|", "F", "L"}],
    "L": [{"|", "7", "F"}, {"-", "F", "7"}, {"|", "7", "J"}, {"-", "7", "J"}],
    "J": [{"|", "7", "F"}, {"-", "F", "7"}, {"-", "L", "F"}, {"|", "F", "L"}],
    "#": [{"-", "L", "J"}, {"-", "F", "7"}, {"|", "7", "J"}, {"|", "L", "F"}],
    ".": [traces.copy() for _ in range(4)],
}

# tile: TBLR
connectors: dict[str, list[set[str]]] = {
    "|": [{"|", "F", "7"}, {"|", "L", "J"}, set(), set()],
    "-": [set(), set(), {"-", "L", "F"}, {"-", "7", "J"}],
    "F": [set(), {"|", "J", "L"}, set(), {"-", "7", "J"}],
    "7": [set(), {"|", "J", "L"}, {"-", "L", "F"}, set()],
    "L": [{"|", "7", "F"}, set(), set(), {"-", "7", "J"}],
    "J": [{"|", "7", "F"}, set(), {"-", "L", "F"}, set()],
    "#": [set(), set(), set(), set()],
    ".": [traces.copy() for _ in range(4)],
}

# T -> B, B -> T, L -> R, R -> L
# BTRL
dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def fill_grid_singles(grid: list[list[str]]) -> list[list[str]]:
    m, n = len(grid), len(grid[0])

    # fill corners
    corners: dict[tuple[int, int], set[str]] = {
        (0, 0): {"F"},
        (0, n - 1): {"7"},
        (m - 1, 0): {"L"},
        (m - 1, n - 1): {"J"},
    }

    updates = {}
    while True:
        updates.clear()

        for i in range(m):
            for j in range(n):
                if grid[i][j] != ".":
                    continue
                # try filling the current cell on basis of neighbours
                only_options = traces.copy()

                # edge cases
                if i == 0:
                    only_options.intersection_update({"F", "7", "-"})
                if i == m - 1:
                    only_options.intersection_update({"L", "J", "-"})
                if j == 0:
                    only_options.intersection_update({"F", "L", "|"})
                if j == n - 1:
                    only_options.intersection_update({"7", "J", "|"})

                # special corner case
                if (i, j) in corners:
                    only_options.intersection_update(corners[(i, j)])

                for idx, (dx, dy) in enumerate(dirs):
                    rx, ry = i + dx, j + dy
                    if not (0 <= rx < m and 0 <= ry < n):
                        continue

                    # options allowed from dir i
                    dir_options = neighbours[grid[rx][ry]][idx]
                    only_options.intersection_update(dir_options)

                if len(only_options) != 1:
                    # ambiguity, cannot fill yet
                    continue

                updates[(i, j)] = only_options.pop()

        if not updates:
            break

        # apply the updates to the grid
        for (x, y), val in updates.items():
            grid[x][y] = val

    return grid


def calc_cost(grid: list[list[str]]) -> int:
    usp = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    m, n = len(grid), len(grid[0])
    total_cost = 0
    for i in range(m):
        for j in range(n):
            base = usp.get(grid[i][j])
            if base is None:
                continue

            factor = 1 + i + j * 1000

            total_cost += base * factor

    return total_cost


def part1() -> int:
    with open("2026/data/input09.txt", "r") as fp:
        grid = fp.read().splitlines()

    grid = [list(x.strip()) for x in grid if x.strip()]
    grid = fill_grid_singles(grid)

    # print(grid)

    return calc_cost(grid)


def check_closed_loop(grid: list[list[str]]) -> bool:
    m, n = len(grid), len(grid[0])

    total = m * n
    obs_count = 0
    for row in grid:
        obs_count += row.count("#")

    seen = set()
    start = (0, 0)
    pts = 0
    curr = start
    for _ in range(total):
        cx, cy = curr
        c = grid[cx][cy]

        if c == "#" or c == ".":
            break

        seen.add((cx, cy))

        for idx, (dx, dy) in enumerate(dirs):
            nx, ny = cx + dx, cy + dy
            if not (0 <= nx < m and 0 <= ny < n):
                continue

            if (nx, ny) in seen:
                # back at start full cycle complete
                if (nx, ny) == start and len(seen) == total - obs_count:
                    pass
                else:
                    continue

            next_char = grid[nx][ny]

            if c in connectors[next_char][idx]:
                curr = (cx + dx, cy + dy)
                pts += 1
                break

    loop = curr == start
    return loop and pts + obs_count == total, loop


def fill_grid_loop(grid: list[list[str]]) -> list[list[str]]:

    m, n = len(grid), len(grid[0])

    cases = deque([grid])

    while cases:
        print(len(cases))
        grid = cases.popleft()

        completed, cycle = check_closed_loop(grid)
        if completed and cycle:
            return grid
        if cycle:
            continue

        updates: dict[tuple[int, int], set[str]] = defaultdict(set)
        while True:
            updates.clear()

            for i in range(m):
                for j in range(n):
                    if grid[i][j] != ".":
                        continue
                    # try filling the current cell on basis of neighbours
                    only_options = traces.copy()

                    for idx, (dx, dy) in enumerate(dirs):
                        rx, ry = i + dx, j + dy
                        if not (0 <= rx < m and 0 <= ry < n):
                            continue

                        # options allowed from dir i
                        dir_options = neighbours[grid[rx][ry]][idx]
                        only_options.intersection_update(dir_options)

                    # queue all options
                    updates[(i, j)].update(only_options)

                    if not updates[(i, j)]:
                        del updates[(i, j)]

            if not updates:
                break

            # queue the updates
            for (x, y), val in updates.items():
                # branch all
                for v in val:
                    tgrid = copy.deepcopy(grid)
                    tgrid[x][y] = v
                    cases.append(tgrid)

    raise ValueError("No Combo has closed loop")


def part2() -> int:
    with open("2026/data/input09.txt", "r") as fp:
        grid = fp.read().splitlines()

    grid = [list(x.strip()) for x in grid if x.strip()]
    grid = fill_grid_singles(grid)
    grid = fill_grid_loop(grid)

    return calc_cost(grid)


print(part1())
# print(part2())
