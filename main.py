"""Maze shortest-path solver: level-by-level BFS on a padded grid.

Input (one file in $MAKEFUN_INPUT_DIR, else stdin): one or more mazes
separated by a single empty line; each maze is R lines of C characters
from '#', '.', 'S', 'E' with exactly one S and one E.  Output: one line
per maze, the fewest 4-directional moves from S to E or -1, to
$MAKEFUN_OUTPUT_DIR/<id>.out (or stdout when run by hand).
"""
import os
import sys


def solve_maze(maze):
    rows = maze.split(b"\n")
    cols = len(rows[0])
    width = cols + 2
    # Pad with a wall border so neighbour steps need no edge checks.
    grid = bytearray(b"#" * width)
    for row in rows:
        grid += b"#" + row + b"#"
    grid += b"#" * width
    start = grid.index(83)  # 'S'
    goal = grid.index(69)   # 'E'
    # Visited cells are turned into walls, so one byte comparison per
    # neighbour decides everything; E becomes an ordinary open cell and
    # is recognised when it first appears in a frontier (the C-speed
    # membership scan costs less than a Python check per neighbour).
    # The four neighbour steps are unrolled to avoid tuple building.
    grid[start] = 35
    grid[goal] = 46  # '.'
    frontier = [start]
    dist = 0
    while frontier:
        if goal in frontier:
            return dist
        dist += 1
        nxt = []
        append = nxt.append
        for pos in frontier:
            nb = pos - width
            if grid[nb] != 35:
                grid[nb] = 35
                append(nb)
            nb = pos + width
            if grid[nb] != 35:
                grid[nb] = 35
                append(nb)
            nb = pos - 1
            if grid[nb] != 35:
                grid[nb] = 35
                append(nb)
            nb = pos + 1
            if grid[nb] != 35:
                grid[nb] = 35
                append(nb)
        frontier = nxt
    return -1


def solve(data):
    data = data.strip(b"\n")
    if not data:
        return b""
    answers = [str(solve_maze(maze)) for maze in data.split(b"\n\n")]
    return ("\n".join(answers) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            result = solve(fh.read())
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
            fh.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
