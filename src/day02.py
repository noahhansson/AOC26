from collections import Counter


def part1(data: str) -> int:
    sequence = "roygbv"
    position = 0
    distance = 0
    for p in data[0]:
        nxt = sequence.index(p)
        distance += (nxt - position - 1) % len(sequence) + 1
        position = nxt

    return distance


def part2(data: str) -> int:
    sequence = "roygbv"
    c = Counter(data[0])
    position = 0
    distance = 0
    while c:
        step, p = max(
            ((sequence.index(p) - position - 1) % len(sequence) + 1, p) for p in c
        )
        distance += step + len(sequence) * (c.pop(p) - 1)
        position = sequence.index(p)
    return distance
