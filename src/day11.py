import re


def part1(data: list[str]) -> int:
    instructions = parse_data(data)
    acc = 2026
    for i in instructions:
        acc = apply_instruction(acc, i)
    return acc


def part2(data: list[str]) -> int:
    instructions = parse_data(data)
    acc = [(2026, 2026)]
    for i in instructions[::-1]:
        acc = apply_instruction_p2(acc, i)
    return sum(hi - lo + 1 for lo, hi in acc)


def parse_data(data: list[str]) -> list[tuple[int, int, tuple[str, int] | None]]:
    instructions = []
    for row in data:
        expr = re.search(r"acc = (acc|-?\d+) ([+-]) (acc|-?\d+)", row)
        cond = re.search(r"if acc ([<>]) (-?\d+)", row)
        if expr is None:
            raise ValueError()
        if expr.group(1) == "acc":
            op = -1 if (expr.group(2) == "-") else 1
            e = (1, op * int(expr.group(3)))
        elif expr.group(3) == "acc":
            e = (-1, int(expr.group(1)))
        else:
            raise ValueError()
        if cond is not None:
            c = (cond.group(1), int(cond.group(2)))
        else:
            c = None
        instructions.append((*e, c))

    return instructions


def apply_instruction(
    x: int, instruction: tuple[int, int, tuple[str, int] | None]
) -> int:
    if cond := instruction[2]:
        if cond[0] == ">":
            if x <= cond[1]:
                return x
        elif cond[0] == "<":
            if x >= cond[1]:
                return x
    x *= instruction[0]
    x += instruction[1]
    return x


def apply_instruction_p2(
    x: list[tuple[int, int]], instruction: tuple[int, int, tuple[str, int] | None]
) -> list[tuple[int, int]]:
    out = []
    for r in x:
        r_t = (r[0] - instruction[1], r[1] - instruction[1])
        if instruction[0] == -1:
            r_t = (-r_t[1], -r_t[0])
        if cond := instruction[2]:
            if cond[0] == ">":
                out.append((max(r_t[0], cond[1] + 1), r_t[1]))
                out.append(((r[0], min(r[1], cond[1]))))
            if cond[0] == "<":
                out.append((r_t[0], min(r_t[1], cond[1] - 1)))
                out.append((max(r[0], cond[1]), r[1]))
        else:
            out.append(r_t)
    return merge(out)


def merge(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    merged: list[tuple[int, int]] = []
    for r in sorted(r for r in ranges if r[0] <= r[1]):
        if merged and r[0] <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], r[1]))
        else:
            merged.append(r)
    return merged
