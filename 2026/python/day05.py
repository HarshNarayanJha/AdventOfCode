def apply_btn(val: int, btn: str, is_first: bool = False, limit: int = 10**4) -> int:
    if btn.isdigit():
        nxt = int(btn) if is_first else int(f"{val}{btn}")
    elif "*" in btn:
        nxt = val * int(btn.strip("*"))
    elif "/" in btn:
        divisor = int(btn.strip("/"))
        nxt = val // divisor if divisor != 0 else val
    elif "->" in btn:
        old, new = btn.split("->")
        nxt = int(str(val).replace(old, new))
    elif btn == "oct":
        nxt = int(oct(val)[2:])
    elif btn == "bksp":
        s = str(val)
        nxt = int(s[:-1]) if len(s) > 1 else 0
    else:
        raise ValueError(f"Unsupported button: {btn}")

    return nxt if abs(nxt) < limit else val


def part1() -> int:
    with open("2026/data/input05.txt", "r") as fp:
        data = fp.read().strip()

    buttons = [x.strip("][") for x in data.split()]

    vals = {0}

    for b in buttons:
        vals.add(apply_btn(0, b, True))

    for i in buttons:
        for j in buttons:
            res = 0

            if i.isdigit():
                res += int(i)
            elif "*" in i:
                res *= int(i.strip("*"))
            elif "/" in i:
                res //= int(i.strip("/"))
            elif "->" in i:
                old, new = i.split("->")
                res = int(str(res).replace(old, new, len(str(res))))
            elif i == "oct":
                res = int(oct(res)[2:])
            elif i == "bksp":
                if len(str(res)) == 1:
                    res = 0
                else:
                    res = int(str(res)[:-1])

            if j.isdigit():
                res = int(str(res) + str(j))
            elif "*" in j:
                res *= int(j.strip("*"))
            elif "/" in j:
                res //= int(j.strip("/"))
            elif "->" in j:
                old, new = j.split("->")
                res = int(str(res).replace(old, new, len(str(res))))
            elif j == "oct":
                res = int(oct(res)[2:])
            elif j == "bksp":
                if len(str(res)) == 1:
                    res = 0
                else:
                    res = int(str(res)[:-1])

            print(res, ":", i, j)
            vals.add(res)

    for i in buttons:
        for j in buttons:
            for k in buttons:
                res = 0

                if i.isdigit():
                    res += int(i)
                elif "*" in i:
                    res *= int(i.strip("*"))
                elif "/" in i:
                    res //= int(i.strip("/"))
                elif "->" in i:
                    old, new = i.split("->")
                    res = int(str(res).replace(old, new, len(str(res))))
                elif i == "oct":
                    res = int(oct(res)[2:])
                elif i == "bksp":
                    if len(str(res)) == 1:
                        res = 0
                    else:
                        res = int(str(res)[:-1])

                if j.isdigit():
                    res = int(str(res) + str(j))
                elif "*" in j:
                    res *= int(j.strip("*"))
                elif "/" in j:
                    res //= int(j.strip("/"))
                elif "->" in j:
                    old, new = j.split("->")
                    res = int(str(res).replace(old, new, len(str(res))))
                elif j == "oct":
                    res = int(oct(res)[2:])
                elif j == "bksp":
                    if len(str(res)) == 1:
                        res = 0
                    else:
                        res = int(str(res)[:-1])

                if k.isdigit():
                    res = int(str(res) + str(k))
                elif "*" in k:
                    res *= int(k.strip("*"))
                elif "/" in k:
                    res //= int(k.strip("/"))
                elif "->" in k:
                    old, new = k.split("->")
                    res = int(str(res).replace(old, new, len(str(res))))
                elif k == "oct":
                    res = int(oct(res)[2:])
                elif k == "bksp":
                    if len(str(res)) == 1:
                        res = 0
                    else:
                        res = int(str(res)[:-1])

                print(res, ":", i, j, k)
                vals.add(res)

    return sum(vals)


def part2() -> int:
    with open("2026/data/input05.txt", "r") as fp:
        data = fp.read().strip()

    buttons = [x.strip("][") for x in data.split()]

    vals = {0}
    frontier = {(0, True)}
    limit = 10**4
    seen = set((0, True))
    steps_run = 0
    converged = False

    while not converged and frontier:
        next_frontier = set()
        for val, is_first in frontier:
            for btn in buttons:
                nxt = apply_btn(val, btn, is_first, limit)
                vals.add(nxt)

                next_state = (nxt, False)
                if next_state not in seen:
                    seen.add(next_state)
                    next_frontier.add(next_state)

        frontier = next_frontier
        steps_run += 1
        if not frontier:
            converged = True

    return sum(vals)


print(part1())
print(part2())
