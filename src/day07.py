from collections import deque, defaultdict
import re
from copy import copy
from src.utils import Point


def solve(target, data):
    equations = deque()
    for row in data:
        if (a := re.match(r"([A-Z]*) is at (\d*),(\d*)", row)):
            lhs = defaultdict(float)
            lhs[a.group(1)] = 1
            rhs = Point(int(a.group(2)), int(a.group(3)))
        elif (a := re.match(r"([A-Z]*) is (\+\d*|-\d*),(\+\d*|-\d*) from ([A-Z]*)", row)):
            lhs = defaultdict(float)
            lhs[a.group(1)] = 1
            lhs[a.group(4)] = -1
            rhs = Point(int(a.group(2)), int(a.group(3)))
        elif (a := re.match(r"([A-Z]*) is between ([A-Z]*) and ([A-Z]*)", row)):
            lhs = defaultdict(float)
            lhs[a.group(1)] = 2
            lhs[a.group(2)] = -1
            lhs[a.group(3)] = -1
            rhs = Point(0, 0)

        equations.append([lhs, rhs])

    current_equation = next(e for e in equations if target in e[0].keys())

    while len([node for node in current_equation[0].keys() if node != target]) > 0:
        possible_pivots = {node for node in current_equation[0].keys() if node != target}
        pivot_equation = equations.pop()
        if target in pivot_equation[0].keys():
            continue
        try:
            pivot_variable = next(node for node in pivot_equation[0].keys() if node in possible_pivots)
        except StopIteration:
            equations.appendleft(pivot_equation)
            continue
        mult = -current_equation[0][pivot_variable] / pivot_equation[0][pivot_variable]
        
        next_lhs = copy(current_equation[0])
        next_rhs = copy(current_equation[1])
        for node, coef in pivot_equation[0].items():
            next_lhs[node] = next_lhs[node] + coef * mult
            if next_lhs[node] == 0:
                del next_lhs[node]
            
        next_rhs = next_rhs + pivot_equation[1] * mult



        print("___________________")
        print(current_equation)
        print(pivot_equation)
        print(mult)

        print((next_lhs, next_rhs))

        current_equation = (next_lhs, next_rhs)
        equations.appendleft(pivot_equation)



    return current_equation[1] // current_equation[0][target]

    
def part1(data: list[str]) -> int:
    return solve("SHOVEL", data)


def part2(data: list[str]) -> int:
    return solve("X", data)
