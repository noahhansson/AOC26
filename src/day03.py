def parse_input(data: str) -> set[tuple[int, int]]:
    trees = set()
    for y, row in enumerate(data):
        for x, c in enumerate(row):
            if c == "#":
                trees.add((x, y))

    return trees


def part1(data: str) -> int:
    return solve(data)


def part2(data: str) -> int:
    return solve(data, p2=True)


def valid_corner(t1: tuple[int, int], t2: tuple[int, int], p2: bool = False) -> bool:
    if p2:
        return (t2[0] >= t1[0]) and (t2[1] < t1[1]) and (t1 != t2)
    return (t2[0] == t1[0]) and (t2[1] < t1[1]) and (t1 != t2)


def solve(data: str, p2: bool = False) -> int:
    trees = parse_input(data)
    n_squares = 0
    for t1 in trees:
        candidate_corners = {t2 for t2 in trees if valid_corner(t1, t2, p2)}
        for t2 in candidate_corners:
            x_dist = abs(t2[0] - t1[0])
            y_dist = abs(t2[1] - t1[1])
            t3 = (t1[0] + y_dist, t1[1] + x_dist)
            t4 = (t2[0] + y_dist, t2[1] + x_dist)
            if (t3 in trees) and (t4 in trees):
                n_squares += 1
    return n_squares
