from bisect import bisect_right
from functools import cache, lru_cache


def part1() -> int:
    with open("2026/data/input08.txt") as fp:
        lines = fp.read().splitlines()

    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])

    password = seed

    step = 1
    while len(password) <= start + length:
        part = password[step - 1 : step - 1 + step]
        password += part[::-1]

        step += 1

    return password[start - 1 : start - 1 + length]


def part2() -> int:
    with open("2026/data/input08.txt") as fp:
        lines = fp.read().splitlines()

    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])

    target_start = start + 100000000000000
    target_end = (target_start - 1) + length

    lengths = [len(seed)]
    step = 1

    while lengths[-1] < target_end:
        prev_len = lengths[-1]
        slice_start = step - 1

        avail = max(0, prev_len - slice_start)
        added = min(step, avail)
        if added == 0:
            break
        lengths.append(prev_len + added)

        step += 1

    seed_len = len(seed)

    @cache
    def char_at(idx: int) -> str:
        if idx < seed_len:
            return seed[idx]

        k = bisect_right(lengths, idx)
        prev_len = lengths[k - 1]
        added = lengths[k] - prev_len
        j = idx - prev_len
        src = (k - 1) + (added - 1 - j)
        return char_at(src)

    return "".join(char_at(i) for i in range(target_start - 1, target_end))


print(part1())
print(part2())
