from math import ceil, cos, floor, pi, radians, sin
from pprint import pprint


def part1() -> int:
    with open("2026/data/input03.txt", "r") as fp:
        grid = fp.read().strip().splitlines()

    # pprint(grid)

    sqs = set()
    seen = set()

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == ".":
                continue

            # starting point (maybe)
            if (i, j) in seen:
                continue

            seen.add((i, j))
            # print(i, j)

            idx = j
            # try to form a square (this top left)
            while (idx := grid[i].find("#", idx + 1)) != -1:
                # potential top line
                dist = idx - j

                if (i + dist >= len(grid)) or (j + dist >= len(grid[0])):
                    break

                # try right line, fail if not
                if grid[i + dist][j + dist] != "#":
                    continue

                # try the bottom line
                if grid[i + dist][j] != "#":
                    continue

                sqs.add(((i, j), (i, j + dist), (i + dist, j + dist), (i + dist, j)))

    return len(sqs)


# def get_rotated_grids(grid: list[str]) -> list[list[str]]:
#     grids: set[str] = set()
#
#     for angle in range(360):
#         # rotate for each angle and store dedup grid
#         temp_grid = [["." for _ in range(len(grid[0]))] for _ in range(len(grid))]
#         for i in range(len(grid)):
#             for j in range(len(grid[0])):
#                 if grid[i][j] == "#":
#                     i_target = ceil(i * cos(radians(angle)) - j * sin(radians(angle)))
#                     j_target = ceil(i * sin(radians(angle)) + j * cos(radians(angle)))
#
#                     if 0 <= i_target < len(grid) and 0 <= j_target < len(grid[0]):
#                         temp_grid[i_target][j_target] = "#"
#
#                     i_target = floor(i * cos(radians(angle)) - j * sin(radians(angle)))
#                     j_target = floor(i * sin(radians(angle)) + j * cos(radians(angle)))
#
#                     if 0 <= i_target < len(grid) and 0 <= j_target < len(grid[0]):
#                         temp_grid[i_target][j_target] = "#"
#
#                 # print(temp_grid)
#                 # print("|".join("".join(x) for x in temp_grid))
#                 grids.add("|".join("".join(x) for x in temp_grid))
#
#     return [list(x.split("|")) for x in list(grids)]


def part2() -> int:
    with open("2026/data/input03.txt", "r") as fp:
        grid = fp.read().strip().splitlines()

    # pprint(grid)

    # all_grids = get_rotated_grids(grid)

    # print("\n".join(grid))
    # print()
    # return 0
    # for x in ["\n".join(x) for x in all_grids]:
    # print(x)
    # print()

    sqs = set()
    seen = set()
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == ".":
                continue

            # starting point (maybe)
            if (i, j) in seen:
                continue

            seen.add((i, j))
            # print("Staring at", i, j)

            for i_idx in range(i, len(grid)):
                for j_idx in range(j, len(grid[0])):
                    # try to form a square (this top left)
                    if i_idx == i and j_idx == j:
                        continue

                    # line 1 (any rotation)
                    if grid[i_idx][j_idx] == "#":
                        dx = i_idx - i
                        dy = j_idx - j

                        # print("Second point", i_idx, j_idx, "using", dx, dy)

                        corners = {(i, j), (i_idx, j_idx), (i_idx + dy, j_idx - dx), (i_idx + dy - dx, j_idx - dx - dy)}

                        if not all(0 <= x < len(grid) and 0 <= y < len(grid[0]) for (x, y) in corners):
                            # print("A corner out, skipping...")
                            continue

                        # try line 2, fail if not
                        if grid[i_idx + dy][j_idx - dx] != "#":
                            # print("Line 2 failed, skipping....")
                            continue

                        # try the line 3
                        if grid[i_idx + dy - dx][j_idx - dx - dy] != "#":
                            # print("Line 3 failed, skipping...")
                            continue

                        assert i_idx + dy - dx - dy == i and j_idx - dx - dy + dx == j, "Not back to starting"

                        sqs.add(tuple(sorted(corners)))

    return len(sqs)


print(part1())
print(part2())
