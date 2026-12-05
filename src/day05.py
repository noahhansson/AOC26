import re
from itertools import product


def eval_button(current: int, button: str, p2: bool = False) -> int:
    if a := re.search(r"\[(\d)\]", button):
        nxt = int(str(current) + str(a.group(1)))
    elif a := re.search(r"\[\*(\d)\]", button):
        nxt = current * int(a.group(1))
    elif a := re.search(r"\[\/(\d)\]", button):
        nxt = current // int(a.group(1))
    elif a := re.search(r"\[(\d)->(\d)\]", button):
        nxt = int(str(current).replace(a.group(1), a.group(2)))
    elif re.search(r"\[oct\]", button):
        nxt = int(str(oct(current))[2:])
    elif re.search(r"\[bksp\]", button):
        nxt = current // 10

    if (len(str(nxt)) > 4) and p2:
        return current
    else:
        return nxt


def part1(data: str) -> int:
    buttons = data[0].split(" ")
    unique_values: set[int] = set()
    for comb in product(buttons, repeat=3):
        val = 0
        for c in comb:
            val = eval_button(val, c)
        unique_values.add(val)
    return sum(unique_values)


def part2(data: str) -> int:
    buttons = data[0].split(" ")
    queue = [0]
    seen: set[int] = set()
    while queue:
        current = queue.pop()
        seen.add(current)
        for button in buttons:
            nxt = eval_button(current, button, p2=True)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return sum(seen)
