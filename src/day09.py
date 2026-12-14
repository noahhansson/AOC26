from src.utils import Point
from copy import copy
import sys
from typing import Iterable

sys.setrecursionlimit(5000)


def part1(data: list[str]) -> int:
    traces = parse_data(data)
    traces = fill(traces, start=traces.keys())
    return score_traces(traces)


def part2(data: list[str]) -> int:
    traces = parse_data(data)
    # Initially solve all traces with only one option
    traces = fill(traces, start=traces.keys())
    traces = try_fill(traces)
    return score_traces(traces)


def fill(traces: dict[Point, str], start: Iterable[Point]) -> dict[Point, str]:
    queue = set([p for p in start if traces.get(p, "#") == "."])
    traces_next = copy(traces)
    while queue:
        p = queue.pop()
        if len(p_val := possible_values(p, traces_next)) == 1:
            traces_next[p] = p_val[0]
            for n in get_neighbours(p):
                if (traces_next.get(n, "#") == ".") and (n not in queue):
                    queue.add(n)
    return traces_next


def parse_data(data: list[str]) -> dict[Point, str]:
    traces = {}
    for y, row in enumerate(data):
        for x, c in enumerate(row):
            traces[Point(x, y)] = c
    return traces


def get_neighbours(p: Point) -> tuple[Point, Point, Point, Point]:
    # Right, up, left, down
    return (p + Point(1, 0), p + Point(0, -1), p + Point(-1, 0), p + Point(0, 1))


def possible_values(p: Point, traces: dict[Point, str], allow_loop: bool = False) -> list[str]:
    faces_right = ["-", "F", "L"]
    faces_up = ["|", "L", "J"]
    faces_left = ["-", "J", "7"]
    faces_down = ["|", "7", "F"]

    values = []
    (
        (right, p_right),
        (up, p_up),
        (left, p_left),
        (down, p_down),
    ) = ((traces.get(n, "#"), n) for n in get_neighbours(p))

    if all(
        [
            right in (faces_left + ["."]),
            up not in faces_down,
            left in (faces_right + ["."]),
            down not in faces_up,
        ]
    ) and (
        allow_loop or not (
            (right != ".") and (left != ".") and (p_right in find_circuit(p_left, traces))
        )
    ):
        values.append("-")
    if all(
        [
            right not in faces_left,
            up in (faces_down + ["."]),
            left not in faces_right,
            down in (faces_up + ["."]),
        ]
    ) and (
        allow_loop or not (
        (up != ".") and (down != ".") and (p_up in find_circuit(p_down, traces))
        )
    ):
        values.append("|")
    if all(
        [
            right in (faces_left + ["."]),
            up not in faces_down,
            left not in faces_right,
            down in (faces_up + ["."]),
        ]
    ) and (
        allow_loop or not (
        (right != ".") and (down != ".") and (p_right in find_circuit(p_down, traces))
        )
    ):
        values.append("F")
    if all(
        [
            right in (faces_left + ["."]),
            up in (faces_down + ["."]),
            left not in faces_right,
            down not in faces_up,
        ]
    ) and (
        allow_loop or not (
        (right != ".") and (up != ".") and (p_right in find_circuit(p_up, traces))
        )
    ):
        values.append("L")
    if all(
        [
            right not in faces_left,
            up in (faces_down + ["."]),
            left in (faces_right + ["."]),
            down not in faces_up,
        ]
    ) and (
        allow_loop or not (
        (up != ".") and (left != ".") and (p_up in find_circuit(p_left, traces))
        )
    ):
        values.append("J")
    if all(
        [
            right not in faces_left,
            up not in faces_down,
            left in (faces_right + ["."]),
            down in (faces_up + ["."]),
        ]
    ) and (
        allow_loop or not (
        (left != ".") and (down != ".") and (p_left in find_circuit(p_down, traces))
        )
    ):
        values.append("7")

    return values


def score_traces(traces: dict[Point, str]) -> int:
    base_value = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    time = 0
    for p, c in traces.items():
        time += (1 + p.y + 1000 * p.x) * base_value.get(c, 0)
    return time


def try_fill(traces: dict[Point, str]) -> dict[Point, str]:
    n_empty = sum(1 if c == "." else 0 for c in traces.values())
    if n_empty == 0:
        return traces

    candidates = [p for p, c in traces.items() if c == "."]
    p_next = min(candidates, key=lambda p: len(possible_values(p, traces)))

    possible = possible_values(p_next, traces, allow_loop=(n_empty==1))

    if not possible:
        return {}


    p = p_next
    for v in possible:
        traces_next = copy(traces)
        traces_next[p] = v
        traces_next = fill(traces_next, start=get_neighbours(p_next))
        if x := try_fill(traces_next):
            return x
    return {}

def find_circuit(p: Point, traces: dict[Point, str]) -> set[Point]:
    faces_right = ["-", "F", "L"]
    faces_up = ["|", "L", "J"]
    faces_left = ["-", "J", "7"]
    faces_down = ["|", "7", "F"]
    if p not in traces:
        return set()
    queue = []
    seen = set()
    queue.append(p)
    while queue:
        curr = queue.pop()
        seen.add(curr)
        c = traces[curr]
        if c in faces_right:
            if ((n := curr + (1, 0)) not in seen):
                queue.append(n)
        if c in faces_up:
            if ((n := curr + (0, -1)) not in seen):
                queue.append(n)
        if c in faces_left:
            if ((n := curr + (-1, 0)) not in seen):
                queue.append(n)
        if c in faces_down:
            if ((n := curr + (0, 1)) not in seen):
                queue.append(n)
    return seen