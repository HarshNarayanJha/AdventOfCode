from dataclasses import dataclass
from heapq import heappop, heappush
from pprint import pprint


@dataclass
class Room:
    letter: str
    recursive: list[list[str]]
    mundane: list[list[str]]


Rooms = dict[str, Room]


def parse_input(sections: list[str]) -> Rooms:
    rooms = {}

    for sec in sections:
        room, recur, mund = sec.split("\n\n")
        roomname = room.split(" ")[1].strip(":").strip('"').strip()

        recursive = [list(x) for x in recur.splitlines()]
        mundane = [list(x) for x in mund.splitlines()]

        rooms[roomname] = Room(letter=roomname, recursive=recursive, mundane=mundane)

    return rooms


def fill_in(source: list[list[str]], rooms: Rooms, deploy: bool = False) -> list[list[str]]:
    N = len(source)
    assert N == len(source[0])

    final = [[None for _ in range(N * N)] for _ in range(N * N)]

    for i, row in enumerate(source):
        for j, c in enumerate(row):
            fragment = rooms[c].mundane if deploy else rooms[c].recursive
            Nn = len(fragment)

            for m in range(i * N, i * N + N):
                for n in range(j * N, j * N + N):
                    final[m][n] = fragment[m % Nn][n % Nn]

    return final


def find_path(grid: list[list[str]], start: tuple[int, int] | None = None) -> tuple[int, list[tuple[int, int]]]:
    # start at left edge finish at right edge

    pq: list[tuple[int, tuple[int, int], list[tuple[int, int]]]] = []
    seen: set[tuple[int, int]] = set()

    N = len(grid)

    if not start:
        for i in range(N):
            if grid[i][0] == ".":
                heappush(pq, (0, (i, 0), [(i, 0)]))
    else:
        heappush(pq, (0, start, [start]))

    while pq:
        cost, (cx, cy), path = heappop(pq)

        if (cx, cy) in seen:
            continue

        seen.add((cx, cy))

        if cy == N - 1 and grid[cx][cy] == ".":
            return cost, path

        for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            nx, ny = cx + dx, cy + dy
            if not (0 <= nx < N and 0 <= ny < N):
                continue
            if grid[nx][ny] != ".":
                continue

            heappush(pq, (cost + 1, (nx, ny), path + [(cx, ny)]))

    return None, []


def part1() -> int:
    with open("2026/data/input12.txt", "r") as fp:
        data = fp.read().split("\n\n\n")

    rooms: Rooms = parse_input(data)
    # print(rooms)

    room_min_dists = {}

    for r, rgrid in rooms.items():
        room_min_dists[r] = find_path(rgrid.mundane)[0]

    expansion = rooms["T"].recursive

    expansion = fill_in(source=rooms["T"].recursive, rooms=rooms)
    # for i in range(0):
    # print(i)
    # expansion = fill_in(source=expansion, rooms=rooms)

    final = fill_in(source=expansion, rooms=rooms, deploy=True)

    # pprint(["".join(x) for x in expansion], width=180)

    steps, path = find_path(final)
    print(path)

    # start = path[-1]
    # for _ in range(5):
    # steps, path = find_path(final, start)
    # start = path[-1]
    # print(path)

    # pprint(["".join(x) for x in final], width=180)

    return steps


def part2() -> int: ...


print(part1())
print(part2())
