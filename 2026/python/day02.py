from collections import Counter
from itertools import cycle


def part1() -> int:
    with open("2026/data/input02.txt", "r") as fp:
        code = fp.read().strip()

    steps = 0
    pattern = cycle("roygbv")

    for x in code:
        dist = 0
        # print(f"Locating {x}")
        while next(pattern) != x:
            dist += 1
            # print(f"Found {nxt}, Dist: {dist}")

        steps += dist + 1
        # print(f"Matched {nxt} with {x}, dist: {dist}, steps: {steps}\n")

    return steps - 1


def rearrange_code(code: list[str]) -> list[str]:
    new_code: list[str] = ["r"]
    pattern = cycle("roygbv"[::-1])

    while next(pattern) != new_code[0]:
        pass

    counter = Counter(code)

    for i in range(len(code)):
        curr = new_code[i]
        if len(counter) == 1:
            new_code.extend(counter.elements())
            break

        while not (counter[curr] > 0):
            curr = next(pattern)

        new_code.append(curr)
        counter[curr] -= 1
        if counter[curr] == 0:
            del counter[curr]

    # print(f"rearranged {''.join(code)} to {''.join(new_code)}")
    return new_code


def part2() -> int:
    with open("2026/data/input02.txt", "r") as fp:
        code = fp.read().strip()

    steps = 0
    pattern = cycle("roygbv")

    code = "".join(rearrange_code(list(code)))

    for x in code:
        dist = 0
        # print(f"Locating {x}")
        while next(pattern) != x:
            dist += 1
            # print(f"Found {nxt}, Dist: {dist}")

        steps += dist + 1
        # print(f"Matched {nxt} with {x}, dist: {dist}, steps: {steps}\n")

    return steps - 1


print(part1())
print(part2())
