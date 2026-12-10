from src.utils import Point
import heapq
from collections import deque

def part1(data: list[str]) -> int:
    regions = parse_data(data)
    combined_score = 1
    for region in regions:
        region_score = 0
        robots = region["robots"]
        paths = region["paths"]
        shelters = region["shelters"]
        for robot, end_point in zip(
            sorted(robots, key=lambda p:p.x),
            sorted(shelters, key=lambda p:p.x),
        ):
            score = pathfind(robot, {end_point}, paths)
            region_score += score
        combined_score *= region_score

    return combined_score


def part2(data: list[str]) -> int:
    regions = parse_data(data)
    combined_score = 1
    for region in regions:
        region_score = 0
        robots = tuple(sorted(region["robots"], key=lambda p:p.x))
        paths = region["paths"]
        shelters = region["shelters"]
        region_score = pathfind_p2(robots, shelters, paths)
        print(region_score)

        combined_score *= region_score

    return combined_score

def parse_data(data: list[str]) -> list[dict[str, set[Point]]]:
    regions = []
    robots: set[Point] = set()
    paths: set[Point] = set()
    shelters: set[Point] = set()
    for y, row in enumerate(data):
        if not row:
            regions.append({
                "robots": robots,
                "paths": paths,
                "shelters": shelters
            })
            robots = set()
            paths = set()
            shelters = set()
        for x, c in enumerate(row):
            if c == "@":
                robots.add(Point(x, y))
                paths.add(Point(x, y))
            elif c == ".":
                paths.add(Point(x, y))
            elif c == "S":
                shelters.add(Point(x, y))
                paths.add(Point(x, y))
    else:
        regions.append({
            "robots": robots,
            "paths": paths,
            "shelters": shelters
        })
    return regions

def adjacent_paths(p: Point, paths: set[Point]) -> list[Point]:
    return [p + dp for dp in ((1, 0), (0, -1), (-1, 0), (0, 1)) if p + dp in paths]


def pathfind(start_point: Point, end_points: set[Point], paths: set[Point]) -> int:
    queue: deque[tuple[int, Point]] = deque()
    queue.appendleft((0, start_point))
    seen: set[Point] = set()
    while queue:
        steps, current = queue.pop()
        seen.add(current)
        if current in end_points:
            return steps
        for n in adjacent_paths(current, paths):
            if ((n in paths) and (n not in seen)):
                queue.append((steps + 1, n))

    return -1

def pathfind_p2(start_points: tuple[Point], end_points: set[Point], paths: set[Point]) -> int:
    distances = {
        p: pathfind(p, end_points, paths)
        for p in paths
    }
    def heuristic(currents: Point) -> int:
        return max([
            distances[c] for c in currents
        ])
    queue: list[tuple[int, int, Point]] = []
    heapq.heapify(queue)
    heapq.heappush(queue, (0, 0, start_points))
    seen: dict[tuple[Point, Point, Point], int] = {}
    while queue:
        h, steps, currents = heapq.heappop(queue)
        if all([c in end_points for c in currents]):
            return steps

        for d in [(1, 0), (0, -1), (-1, 0), (0, 1)]:
            n = tuple(
                p + d if (p + d) in paths else p
                for p in currents
            )
        
            h_next = heuristic(n)
            s_next = steps + 1
            if seen.get(n, 1e99) > s_next:
                heapq.heappush(queue, (h_next + s_next, s_next, n))
                seen[n] = s_next

    return -1