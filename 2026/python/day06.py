from collections import defaultdict

cross = lambda u, v: u.real * v.imag - u.imag * v.real


def part1() -> int:
    with open("2026/data/input06.txt", "r") as fp:
        data = fp.read().splitlines()

    adj = defaultdict(set)

    for line in data:
        u, *vs = map(int, line.replace("-", ",").split(","))
        for v in vs:
            adj[u].add(v)
            adj[v].add(u)

    def find(s):
        todo, dist = {s}, {}
        for step in range(len(adj)):
            for u in todo:
                dist[u] = step
            todo = {v for u in todo for v in adj[u]} - {*dist}
        return dist

    m = int(len(adj) ** 0.5) - 1

    d = find(next(u for u in adj if len(adj[u]) == 2))
    e = find(next(u for u in adj if len(adj[u]) == 2 and d[u] == m))

    return next(u for u in adj if d[u] == e[u] == m)


def part2() -> tuple[int, int]:
    with open("2026/data/input06.txt", "r") as fp:
        data = fp.read().splitlines()

    adj = defaultdict(set)

    for line in data:
        u, *vs = map(int, line.replace("-", ",").split(","))
        for v in vs:
            adj[u].add(v)
            adj[v].add(u)

    def find(s):
        todo, dist = {s}, {}
        for step in range(len(adj)):
            for u in todo:
                dist[u] = step
            todo = {v for u in todo for v in adj[u]} - {*dist}
        return dist

    m = int(len(adj) ** 0.5) - 1

    d = find(next(u for u in adj if len(adj[u]) == 2))
    e = find(next(u for u in adj if len(adj[u]) == 2 and d[u] == m))

    c1, c2, c3, st = 47 + 30j, 29 + 59j, 56 + 35j, d[2026] + e[2026] * 1j
    s1, s2, s3 = (d[k] + e[k] * 1j - st for k in (1, 2, 3))
    w1, w2, w3 = cross(s2, s3), cross(s3, s1), cross(s1, s2)
    ct = (w1 * c1 + w2 * c2 + w3 * c3) / (w1 + w2 + w3)

    return round(ct.real), round(ct.imag)


print(part1())
print(part2())
