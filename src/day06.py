from collections import defaultdict, deque


def part1(data: str) -> int:
    connections = parse_data(data)
    corners = [n for n, adj in connections.items() if len(adj) == 2]

    for n in connections:
        distances = find_distances_from(connections, n)
        c_dist = [distances[c] for c in corners]
        if len(set(c_dist)) == 1:
            return n

    return -1


def part2(data: str) -> int:
    connections = parse_data(data)
    corners = [n for n, adj in connections.items() if len(adj) == 2]
    c0 = corners[0]
    c0_distances = [
        (k, v)
        for k, v in find_distances_from(connections, c0).items()
        if k in corners and k != c0
    ]
    c1, d1 = sorted(c0_distances, key=lambda x: x[1])[0]
    c3, _ = sorted(c0_distances, key=lambda x: x[1])[2]

    grid_size = d1

    positions = {}
    for n in ["1", "2", "3", "2026"]:
        distances = find_distances_from(connections, n)
        dx = distances[c1] - distances[c0]
        dy = distances[c3] - distances[c1]
        position = ((dx - grid_size) // 2, (dy - grid_size) // 2)
        positions[n] = position

    positions_shifted = {
        n: (p[0] - positions["1"][0], p[1] - positions["1"][1])
        for n, p in positions.items()
    }

    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    for rotation in (
        lambda x: (x[0], x[1]),
        lambda x: (-x[1], x[0]),
        lambda x: (-x[0], -x[1]),
        lambda x: (x[1], -x[0]),
    ):
        for flip in (
            lambda x: (x[0], x[1]),
            lambda x: (x[0], -x[1]),
            lambda x: (-x[0], x[1]),
        ):
            positions_rotated = {
                n: rotation(flip(p)) for n, p in positions_shifted.items()
            }
            positions_moved = {
                n: (p[0] + targets["1"][0], p[1] + targets["1"][1])
                for n, p in positions_rotated.items()
            }
            if (
                (positions_moved["1"] == targets["1"])
                and (positions_moved["2"] == targets["2"])
                and (positions_moved["3"] == targets["3"])
            ):
                return positions_moved["2026"]

    return -1


def parse_data(data) -> dict[str, set[str]]:
    connections: dict[str, set[str]] = defaultdict(set)
    for row in data:
        l1 = row.split("-")[0]
        for l2 in row.split("-")[1].split(","):
            connections[l1].add(l2)
            connections[l2].add(l1)
    return connections


def find_distances_from(graph: dict[str, set[str]], n: str) -> dict[str, int]:
    seen: dict[str, int] = {}
    queue: deque[tuple[str, int]] = deque()
    queue.append((n, 0))
    while queue:
        n, d = queue.popleft()
        if n not in seen:
            seen[n] = d
            for n_adj in graph[n]:
                queue.append((n_adj, d + 1))
    return seen
