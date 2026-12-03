from itertools import combinations

def parse_input(data: str) -> set[tuple[int, int]]:
    trees = set()
    for y, row in enumerate(data):
        for x, c in enumerate(row):
            if c == "#":
                trees.add((x, y))

    return trees


def part1(data: str) -> int:
    trees = parse_input(data)
    xmin = min(x for x, y in trees)
    xmax = max(x for x, y in trees)
    n_squares = 0
    for x in range(xmin, xmax):
        x_trees = {tree for tree in trees if tree[0]==x}
        for t1, t2 in combinations(x_trees, 2):
            y_dist = abs(t1[1] - t2[1])
            if ((t1[0] + y_dist, t1[1]) in trees) and ((t2[0] + y_dist, t2[1]) in trees):
                n_squares += 1

    return n_squares


def part2(data: str) -> int:
    trees = parse_input(data)
    n_squares = 0
    for t1 in trees:
        candidate_corners = {t2 for t2 in trees if ((t2[0] > t1[0]) or (t2[1] <= t1[1])) and (t1 != t2)}
        for t2 in candidate_corners:
            x_dist = abs(t2[0] - t1[0])
            y_dist = abs(t2[1] - t1[1])
            t3 = (t1[0] + y_dist, t1[1] + x_dist)
            t4 = (t2[0] + y_dist, t2[1] + x_dist)
            print(f"{t1}, {t2}, looking for {t3}, {t4}")
            if (t3 in trees) and (t4 in trees):
                print("Found!")
                n_squares += 1
    return n_squares
