from collections import defaultdict
import re
from src.utils import Point


def solve(target, data):
    equations = []
    for row in data:
        if a := re.match(r"([A-Z]*) is at (\d*),(\d*)", row):
            lhs = defaultdict(float)
            lhs[a.group(1)] = 1
            rhs = Point(int(a.group(2)), int(a.group(3)))
        elif a := re.match(r"([A-Z]*) is (\+\d*|-\d*),(\+\d*|-\d*) from ([A-Z]*)", row):
            lhs = defaultdict(float)
            lhs[a.group(1)] = 1
            lhs[a.group(4)] = -1
            rhs = Point(int(a.group(2)), int(a.group(3)))
        elif a := re.match(r"([A-Z]*) is between ([A-Z]*) and ([A-Z]*)", row):
            lhs = defaultdict(float)
            lhs[a.group(1)] = 2
            lhs[a.group(2)] = -1
            lhs[a.group(3)] = -1
            rhs = Point(0, 0)

        equations.append([lhs, rhs])

    for i in range(len(equations)):
        lhs, rhs = equations[i]
        try:
            pivot = next(node for node in lhs.keys() if node != target)
        except StopIteration:
            continue
        for j in range(i + 1, len(equations)):
            lhs_j, rhs_j = equations[j]
            if pivot not in lhs_j.keys():
                continue
            mult = -lhs_j[pivot] / lhs[pivot]
            for node in lhs.keys():
                lhs_j[node] += lhs[node] * mult
                if lhs_j[node] == 0:
                    del lhs_j[node]
            rhs_j += rhs * mult
            if len(lhs_j) == 1:
                n, c = next((n, c) for n, c in lhs_j.items())
                rhs_j *= 1 / c
                lhs_j[n] = 1
            equations[j] = (lhs_j, rhs_j)

    return [
        eq[1] for eq in equations if (target in eq[0].keys()) and len(eq[0].keys()) == 1
    ]


def part1(data: list[str]):
    return solve("SHOVEL", data)


def part2(data: list[str]):
    return solve("X", data)
