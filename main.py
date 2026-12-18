#!/usr/bin/env python3
# Revision: frontier switched to a plain list after timing the examples;
# the padded border keeps neighbour steps free of bounds checks.
"""Shortest path (in moves) from S to E for every maze in the input file.

Each maze is padded with a wall border so neighbour steps need no bounds
checks, then a level-by-level breadth-first search over flat cell indices
finds the distance.  Unreachable exits answer -1.
"""
import os
import sys


def solve_maze(rows):
    height = len(rows)
    width = len(rows[0])
    stride = width + 2
    wall = b"#" * stride
    grid = bytearray(wall)
    for row in rows:
        grid += b"#" + row + b"#"
    grid += wall
    start = grid.index(83)  # 'S'
    goal = grid.index(69)   # 'E'
    if abs(start - goal) == 1 or abs(start - goal) == stride:
        return 1
    # A byte per cell beats a set of tuples on the big practice mazes.
    seen = bytearray(len(grid))
    seen[start] = 1
    frontier = [start]  # plain list: faster appends than array("i")
    distance = 0
    while frontier:
        distance += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            for nb in (cell - 1, cell + 1, cell - stride, cell + stride):
                if nb == goal:
                    return distance
                if grid[nb] != 35 and not seen[nb]:  # not '#'
                    seen[nb] = 1
                    append(nb)
        frontier = nxt
    return -1


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = []
    rows = []
    for line in data.split(b"\n"):
        if line:
            rows.append(line)
        elif rows:
            answers.append(str(solve_maze(rows)))
            rows = []
    if rows:
        answers.append(str(solve_maze(rows)))
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(1000000)
    main()
