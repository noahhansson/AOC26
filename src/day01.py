from collections import defaultdict


def part1(data: str) -> int:
    return solve(data)


def part2(data: str) -> int:
    return solve(data, True)


def solve(data: str, p2: bool = False) -> int:
    seen: dict[int, int] = defaultdict(int)
    for row in data.splitlines():
        print(row)
        seen[int(row)] += 1

    top3 = sorted(
        [(x, y) for x, y in seen.items()], key=lambda x: x[1], reverse=not p2
    )[:3]

    result = 1
    for a in top3:
        result *= a[0]
    return result
