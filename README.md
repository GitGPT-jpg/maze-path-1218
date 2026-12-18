# Maze shortest-path solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/GitGPT-jpg/maze-path-1218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/GitGPT-jpg/maze-path-1218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the make.fun bounty
[u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447):
find the shortest path through grid mazes in Python 3.13, standard
library only, least CPU time wins.

`main.py` reads one or more mazes (separated by a single empty line)
from the single file in `$MAKEFUN_INPUT_DIR` (falling back to `/input`;
stdin when run by hand) and writes one answer per maze — the fewest
4-directional moves from `S` to `E`, or `-1` — to
`$MAKEFUN_OUTPUT_DIR/<id>.out` (or stdout). Each maze is padded with a
wall border so neighbour steps need no edge checks, visited cells are
turned into walls, and a level-by-level breadth-first search with
unrolled neighbour steps does the rest.

## License

MIT — see [LICENSE](LICENSE).
