from collections import deque
from heapq import heappop, heappush
from itertools import count


def min_instructions(grid: list[list[str]]) -> int:
    r_starts = []
    shelters = []

    total = 0
    rows, cols = len(grid), len(grid[0])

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
                if not (0 <= nx < rows and 0 <= ny < cols):
                    continue
                if grid[nx][ny] == "#":
                    continue

                heappush(pq, (dist + 1, nx, ny, code + dc))

        # print(shortest, path)
        shelters.remove((sx, sy))
        total += shortest

    return total


def min_instructions_together(grid: list[list[str]]) -> int:
    robot_starts = []
    shelters = []

    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == "@":
                robot_starts.append((i, j))
            if c == "S":
                shelters.append((i, j))

    if len(robot_starts) != len(shelters):
        raise ValueError("Unmatched count of shelters")

    # UDLR
    dirs = [(-1, 0, "U"), (1, 0, "D"), (0, -1, "L"), (0, 1, "R")]

    # precompute exact (shortest) distance from each shelter
    rows, cols = len(grid), len(grid[0])
    dist_to_s = [[float("inf")] * cols for _ in range(rows)]
    q = deque(shelters)
    for sx, sy in shelters:
        dist_to_s[sx][sy] = 0

    while q:
        cx, cy = q.popleft()
        d = dist_to_s[cx][cy] + 1
        for dx, dy, _ in dirs:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] != "#" and d < dist_to_s[nx][ny]:
                dist_to_s[nx][ny] = d
                q.append((nx, ny))

    # never overestimate, max distance for all robots
    initial_remaining_dist = max(dist_to_s[rx][ry] for rx, ry in robot_starts)

    visited = set()
    pq: list[tuple[int, int, int, int, tuple[tuple[int, int]], str]] = []

    counter = count()

    # steps + heuristic dist (for A*), heuristic dist, counter(tie breaker), steps (covered so far), robot state, code followed
    heappush(pq, (0 + initial_remaining_dist, initial_remaining_dist, next(counter), 0, tuple(robot_starts), ""))

    shortest = None
    path = None

    while pq:
        _, rem_dist, _, dist, robots, code = heappop(pq)

        if robots in visited:
            continue

        visited.add(robots)

        if rem_dist == 0 and len(set(robots)) == len(robots):
            shortest = dist
            path = code
            break

        next_dist = dist + 1

        for dx, dy, dc in dirs:
            rem_dist = 0
            robot_next = []
            # for each robot
            for cx, cy in robots:
                nx, ny = cx + dx, cy + dy

                # if cannot move, stay
                if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] != "#":
                    robot_next.append((nx, ny))
                    d = dist_to_s[nx][ny]
                else:
                    robot_next.append((cx, cy))
                    d = dist_to_s[cx][cy]

                if d > rem_dist:  # noqa: PLR1730
                    rem_dist = d

            robot_next = tuple(robot_next)

            if robot_next in visited:
                continue

            heappush(
                pq,
                (
                    next_dist + rem_dist,
                    rem_dist,
                    next(counter),
                    next_dist,
                    robot_next,
                    code + dc,
                ),
            )
    else:
        raise ValueError("NO One FOund Sheleter", heuristic, code)

    return shortest


def part1() -> int:
    with open("2026/data/input10.txt") as fp:
        regions = fp.read().split("\n\n")
    regions = [x.splitlines() for x in regions]

    total = 1
    for grid in regions:
        grid = [list(r) for r in grid if r.strip()]

        min_i = min_instructions(grid)
        # print(min_i)
        total *= min_i

    return total


def part2() -> int:
    with open("2026/data/input10.txt") as fp:
        regions = fp.read().split("\n\n")
    regions = [x.splitlines() for x in regions]

    total = 1
    for grid in regions:
        grid = [list(r) for r in grid if r.strip()]

        min_i = min_instructions_together(grid)
        # print(min_i)
        total *= min_i

    return total


print(part1())
print(part2())
