def apply_btn(val: int, btn: str, is_first: bool = False, limit: int | None = None) -> int:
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

    return nxt if limit is None or abs(nxt) < limit else val


def part1() -> int:
    with open("2026/data/input05.txt", "r") as fp:
        data = fp.read().strip()

    buttons = [x.strip("][") for x in data.split()]

    vals = {0}
    frontier = {(0, True)}
    seen = {0, True}
    steps_run = 0
    max_steps = 3
    converged = False

    while not converged and frontier:
        next_frontier = set()
        for val, is_first in frontier:
            for btn in buttons:
                nxt = apply_btn(val, btn, is_first)
                vals.add(nxt)

                next_state = (nxt, False)
                if next_state not in seen:
                    seen.add(next_state)
                    next_frontier.add(next_state)

        frontier = next_frontier
        steps_run += 1
        if not frontier or steps_run >= max_steps:
            converged = True

    return sum(vals)


def part2() -> int:
    with open("2026/data/input05.txt", "r") as fp:
        data = fp.read().strip()

    buttons = [x.strip("][") for x in data.split()]

    vals = {0}
    frontier = {(0, True)}
    limit = 10**4
    seen = {0, True}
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
