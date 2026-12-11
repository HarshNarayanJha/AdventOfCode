def parse_inst(inst):
    if "acc +" in inst:
        return True, int(inst.split("acc = acc + ", 2)[1])
    if "- acc" in inst:
        return False, int(inst.split(" - acc", 2)[0].split(" = ")[1])
    raise ValueError(inst)


def parse_cond(cond):
    if "acc < " in cond:
        return True, int(cond.split("acc < ", 2)[1])
    if "acc > " in cond:
        return False, int(cond.split("acc > ", 2)[1])
    raise ValueError(cond)


def check_cond(acc, cond):
    if "acc < " in cond:
        val = cond.split("acc < ", 2)[1]
        val = int(val.strip())

        return acc < val

    elif "acc > " in cond:
        val = cond.split("acc > ", 2)[1]
        val = int(val.strip())

        return acc > val

    raise ValueError(cond)


def apply_inst(acc, inst):
    if "acc +" in inst:
        val = inst.split("acc = acc + ", 2)[1]
        val = int(val.strip())

        return acc + val
    elif "- acc" in inst:
        val = inst.split(" - acc", 2)[0].split(" = ")[1]
        val = int(val.strip())

        return val - acc

    raise ValueError(inst)


def part1() -> int:
    with open("2026/data/input11.txt", "r") as fp:
        lines = fp.read().splitlines()

    acc = 2026

    for line in lines:
        if " if " in line:
            inst, cond = line.split(" if ")
            inst = inst.strip()
            cond = cond.strip()
            # print(inst, cond)

            if check_cond(acc, cond):
                acc = apply_inst(acc, inst)
        else:
            acc = apply_inst(acc, line.strip())

    return acc


def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for lo, hi in intervals[1:]:
        if lo <= merged[-1][1] + 1:
            if hi > merged[-1][1]:
                merged[-1] = (merged[-1][0], hi)
        else:
            merged.append((lo, hi))
    return merged


def part2() -> int:
    with open("2026/data/input11.txt", "r") as fp:
        lines = fp.read().splitlines()

    intervals = [(2026, 2026)]

    # backtrack maybe
    for i, line in enumerate(reversed(lines)):
        # print(i, ":", len(intervals))

        if " if " in line:
            inst_s, cond_s = line.split(" if ")
            is_add, val = parse_inst(inst_s.strip())
            is_lt, limit = parse_cond(cond_s.strip())

            nxt = []
            for low, high in intervals:
                c_low, c_high = (low - val, high - val) if is_add else (val - high, val - low)
                if is_lt:
                    if c_low < limit:
                        nxt.append((c_low, min(c_high, limit - 1)))
                    if high >= limit:
                        nxt.append((max(low, limit), high))
                else:
                    if c_high > limit:
                        nxt.append((max(c_low, limit + 1), c_high))
                    if low <= limit:
                        nxt.append((low, min(high, limit)))

            intervals = merge_intervals(nxt)
        else:
            is_add, val = parse_inst(line.strip())
            if is_add:
                intervals = [(low - val, high - val) for low, high in intervals]
            else:
                intervals = [(val - high, val - low) for low, high in intervals]

    return sum(high - low + 1 for low, high in intervals)


print(part1())
print(part2())
