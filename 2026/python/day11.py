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
            print(inst, cond)

            if check_cond(acc, cond):
                acc = apply_inst(acc, inst)
        else:
            acc = apply_inst(acc, line.strip())

    return acc


def part2() -> int: ...


print(part1())
print(part2())
