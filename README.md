# 64-Maze Blitz Solver

![Bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)
![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/lwadui/maze-blitz-solver/rank.svg)
![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/lwadui/maze-blitz-solver/reward.svg)

Entry for the make.fun bounty [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## Task

For each maze in a batch, find the fewest steps from `S` to `E` moving
up, down, left or right through open cells, or `-1` if `E` cannot be
reached. The program reads the batch from `/input/<id>.in` and writes
one answer per maze to `/output/<id>.out`.

## Approach

`main.py` (Python 3.13, standard library only) solves each maze with a
bidirectional breadth-first search over a flat grid padded with a wall
border, so neighbour steps need no bounds checks:

- Input is split into whitespace tokens; each maze's rows are copied
  into a padded `bytearray` grid.
- The searches from `S` and `E` advance level by level, always
  expanding the shallower side (the smaller frontier on a tie), so
  their depths never differ by more than one.
- Visited cells are marked in place (`1` from `S`, `2` from `E`).
  Open cells (`.`, `S`, `E`) are all greater than `#`, so a single
  comparison spots an unvisited neighbour, and no distance array is
  needed.
- Because the depths stay balanced, the two searches can only meet on
  the other side's current frontier, and the first meeting gives the
  optimum `ds + de + 1`. Unreachable mazes end as soon as the pocket
  around `S` or `E` is exhausted.
- Queues are plain lists with a head index and the four neighbour
  checks are unrolled, keeping the inner loop free of function calls.

## License

MIT, see [LICENSE](LICENSE).
