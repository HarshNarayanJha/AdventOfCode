from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass
from functools import cache
from heapq import heappop, heappush


@dataclass
class Room:
    letter: str
    recursive: list[list[str]]
    mundane: list[list[str]]
    grid: set[complex]


Rooms = dict[str, Room]

DIRS = [-1, 1, -1j, 1j]
SIZE = None

onedge: Callable[[complex, int], bool] = lambda p, size: (
    p.real == 0 or p.real == size - 1 or p.imag == 0 or p.imag == size - 1
)


def parse_input(sections: list[str]) -> Rooms:
    global SIZE

    rooms = {}

    for sec in sections:
        room, recur, mund = sec.split("\n\n")
        roomname = room.split('"')[1].strip()

        recursive = [list(x) for x in recur.splitlines()]
        mundane = [list(x) for x in mund.splitlines()]
        grid = {x + y * 1j for x, r in enumerate(mundane) for y, c in enumerate(r) if c != "#"}

        rooms[roomname] = Room(letter=roomname, recursive=recursive, mundane=mundane, grid=grid)

        SIZE = len(mundane)

    return rooms


def dijkstra(start: complex, adj: Callable) -> dict[complex, int]:
    qu = [(0, (int(start.real), int(start.imag)))]
    dists = {}
    while qu:
        dist, node = heappop(qu)
        node = node[0] + node[1] * 1j
        if node not in dists:
            dists[node] = dist
            for cost, child in adj(node):
                # print(cost, child)
                heappush(qu, (dist + cost, (int(child.real), int(child.imag))))

    return dists


def alldijkstra(endpoints: list[complex], adj: Callable) -> dict[complex, list[tuple[int, int]]]:
    res = {}
    for start in endpoints:
        dists = dijkstra(start, adj)
        res[start] = [(dists[p], p) for p in dists if p in endpoints and p != start]
    return res


def part1() -> int:
    with open("2026/data/input12.txt", "r") as fp:
        data = fp.read().split("\n\n\n")

    rooms: Rooms = parse_input(data)

    @cache
    def get_graph(name: str, depth: int) -> None:
        if depth == 0:
            grid = rooms[name].grid
            adj = lambda p: [(1, p + dir) for dir in DIRS if p + dir in grid]
            endpoints = {p for p in grid if onedge(p, SIZE)}
            return alldijkstra(endpoints, adj)

        size = SIZE**depth
        graph = defaultdict(list)

        for x in range(SIZE):
            for y in range(SIZE):
                offset = size * (x + y * 1j)
                subgraph = get_graph(rooms[name].recursive[x][y], depth - 1)
                for sub_x, sub_ys in subgraph.items():
                    for dist, sub_y in sub_ys:
                        graph[offset + sub_x].append((dist, offset + sub_y))

        for p in graph:
            graph[p] += [(1, p + dir) for dir in DIRS if p + dir in graph]

        endpoints = [p for p in graph if onedge(p, size * SIZE)]
        return alldijkstra(endpoints, lambda p: graph[p])

    graph = get_graph("T", 9)

    ans = min(dist for p in graph for dist, q in graph[p] if p.imag == 0 and q.imag == SIZE**10 - 1)
    return ans


print(part1())
