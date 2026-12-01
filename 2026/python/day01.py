from collections import Counter


def part1() -> int:
    with open("2026/data/input01.txt") as fp:
        data = list(map(int, fp.read().splitlines()))

    cnt = Counter(data)
    vals = [x[0] for x in cnt.most_common(3)]

    return vals[0] * vals[1] * vals[2]


def part2() -> int:
    with open("2026/data/input01.txt") as fp:
        data = list(map(int, fp.read().splitlines()))

    cnt = Counter(data).most_common(None)[::-1][:3]
    vals = [x[0] for x in cnt]

    return vals[0] * vals[1] * vals[2]


print(part1())
print(part2())
