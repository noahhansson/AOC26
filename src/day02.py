from collections import Counter


def part1(data: str) -> int:
    sequence = "roygbv"
    current_pos = 0
    current_distance = 0
    for p in data[0]:
        position = sequence.find(p)
        if position > (current_pos % len(sequence)):
            step = position - current_pos
        else:
            step = len(sequence) - current_pos + position
        current_distance += step
        current_pos = current_distance % len(sequence)

    return current_distance


def part2(data: str) -> int:
    sequence = "roygbv"
    c = Counter(data[0])
    current_pos = 0
    current_distance = 0
    while c:
        best_p = ""
        best_p_dist = -1
        for p in c.items():
            position = sequence.find(p[0])
            if position > (current_pos % len(sequence)):
                step = position - current_pos
            else:
                step = len(sequence) - current_pos + position
            if step > best_p_dist:
                best_p = p[0]
                best_p_dist = step
        current_distance += best_p_dist + len(sequence) * (c[best_p] - 1)
        current_pos = current_distance % len(sequence)
        del c[best_p]
    return current_distance
