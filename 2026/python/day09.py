def part1() -> int:
    with open("2026/data/input09.txt", "r") as fp:
        grid = fp.read().splitlines()

    grid = [list(x.strip()) for x in grid if x.strip()]
    m, n = len(grid), len(grid[0])

    traces = {"|", "-", "F", "7", "L", "J"}

    # tile: TBLR
    connectors: dict[str, list[set[str]]] = {
        "|": [{"|", "F", "7"}, {"|", "L", "J"}, {"|", "J", "7"}, {"|", "L", "F"}],
        "-": [{"-", "L", "J"}, {"-", "F", "7"}, {"-", "L", "F"}, {"-", "7", "J"}],
        "F": [{"L", "J", "-"}, {"|", "J", "L"}, {"|", "7", "J"}, {"-", "7", "J"}],
        "7": [{"-", "L", "J"}, {"|", "J", "L"}, {"-", "L", "F"}, {"|", "F", "L"}],
        "L": [{"|", "7", "F"}, {"-", "F", "7"}, {"|", "7", "J"}, {"-", "7", "J"}],
        "J": [{"|", "7", "F"}, {"-", "F", "7"}, {"-", "L", "F"}, {"|", "F", "L"}],
        "#": [{"-", "L", "J"}, {"-", "F", "7"}, {"|", "7", "J"}, {"|", "L", "F"}],
        ".": [traces.copy() for _ in range(4)],
    }

    # T -> B, B -> T, L -> R, R -> L
    # BTRL
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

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
                    dir_options = connectors[grid[rx][ry]][idx]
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

    print(grid)

    # grid is built now, calculate cost

    usp = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    total_cost = 0
    for i in range(m):
        for j in range(n):
            base = usp.get(grid[i][j])
            if base is None:
                continue

            factor = 1 + i + j * 1000

            total_cost += base * factor

    return total_cost


def part2() -> int: ...


print(part1())
print(part2())
