from src.utils import Point
import sys

sys.setrecursionlimit(5000)


def part1(data: list[str]) -> int:
    traces = parse_data(data)
    traces = fill(traces)
    return score_traces(traces)


def part2(data: list[str]) -> int:
    traces = parse_data(data)
    # Initially solve all traces with only one option
    traces = fill(traces)
    traces = try_fill(traces)
    print_traces(traces)
    return score_traces(traces)


def fill(traces: dict[Point, str]) -> dict[Point, str]:
    queue = set([p for p, c in traces.items() if c == "."])
    while queue:
        p = queue.pop()
        if len(p_val := possible_values(p, traces)) == 1:
            traces[p] = p_val[0]
            for n in get_neighbours(p):
                if (traces.get(n, "#") == ".") and (n not in queue):
                    queue.add(n)
    return traces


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
    empty = sorted(
        [p for p, c in traces.items() if c == "."],
        key=lambda p: len(possible_values(p, traces)),
        reverse=False,
    )
    if not empty:
        return traces

    if not possible_values(empty[0], traces, allow_loop=(len(empty)==1)):
        return {}

    p = empty[0]
    for v in possible_values(p, traces, allow_loop=(len(empty)==1)):
        traces_next = {k: v for k, v in traces.items()}
        traces_next[p] = v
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



def print_traces(traces: dict[Point, str]) -> None:
    xmax = max(p.x for p in traces.keys())
    ymax = max(p.y for p in traces.keys())

    print(
        "\n".join(
            [
                "".join([traces.get(Point(x, y), "") for x in range(0, xmax + 1)])
                for y in range(0, ymax + 1)
            ]
        )
    )
