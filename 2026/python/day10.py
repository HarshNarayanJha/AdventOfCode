from heapq import heappop, heappush


def min_instructions(grid: list[list[str]]) -> int:
    r_starts = []
    shelters = []

    total = 0

    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == "@":
                r_starts.append((i, j))
            if c == "S":
                shelters.append((i, j))

    if len(r_starts) != len(shelters):
        raise ValueError("Unmatched count of shelters")

    # UDLR
    dirs = [(-1, 0, "U"), (1, 0, "D"), (0, -1, "L"), (0, 1, "R")]

    for rx, ry in r_starts:
        seen = set()
        pq = []
        heappush(pq, (0, rx, ry, ""))

        shortest = None
        sx, sy = (None, None)
        path = None

        while pq:
            dist, cx, cy, code = heappop(pq)
            if grid[cx][cy] == "S" and (cx, cy) in shelters:
                shortest = dist
                sx, sy = cx, cy
                path = code
                break

            if (cx, cy) in seen:
                continue

            seen.add((cx, cy))

            for dx, dy, dc in dirs:
                nx, ny = cx + dx, cy + dy
                if not (0 <= nx < len(grid) and 0 <= ny < len(grid[0])):
                    continue
                if grid[nx][ny] == "#":
                    continue

                heappush(pq, (dist + 1, nx, ny, code + dc))

        # print(shortest, path)
        shelters.remove((sx, sy))
        total += shortest

    return total


def part1() -> int:
    with open("2026/data/input10.txt") as fp:
        regions = fp.read().split("\n\n")
    regions = [x.splitlines() for x in regions]

    total = 1
    for grid in regions:
        grid = [list(r) for r in grid]

        min_i = min_instructions(grid)
        # print(min_i)
        total *= min_i

    return total


def part2() -> int: ...


print(part1())
print(part2())
