def fill_illegible_chars(code: str) -> str:
    n = len(code)
    if n == 0:
        return ""

    code = list(code)

    for k in range(1, n + 1):
        group_color = [None] * k
        valid = True

        for i in range(n):
            ch = code[i]
            if ch == "?":
                continue

            rem = i % k
            if group_color[rem] is None:
                group_color[rem] = ch
            elif group_color[rem] != ch:
                valid = False
                break

        if valid:
            filled = [group_color[i % k] if group_color[i % k] is not None else "r" for i in range(n)]
            return "".join(filled)

    return code


def get_min_cost(code: str) -> int:
    # sliding window (variable width)???
    # shortest common subseq?
    # rgbrgbrgbr

    n = len(code)
    if n == 0:
        return 0

    if "?" in code:
        # print("illegible detected in", code)
        code = fill_illegible_chars(code)
        # print(code)

    seq = code
    for k in range(1, n + 1):
        if all(code[i] == code[i % k] for i in range(n)):
            seq = code[:k]
            break

    return len(seq)


def part1() -> int:
    with open("2026/data/input04.txt") as fp:
        lines = fp.read().splitlines()

    min_cost = 0

    for code in lines:
        min_cost += get_min_cost(code)

    return min_cost


def part2() -> int:
    with open("2026/data/input04.txt") as fp:
        lines = fp.read().splitlines()

    code = "".join(lines)
    return get_min_cost(code)


print(part1())
print(part2())
