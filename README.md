[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/Maden091/tiny-maze/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/Maden091/tiny-maze/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

# tiny-maze

A golfed breadth-first search that finds the shortest route
through ASCII mazes, moving only up, down, left, or right.
Rows are stitched together with wall characters between them,
so a sideways step can never wrap around to the next row.
Distances live in a dict keyed by cell index; the queue is a
plain list scanned front to back, which visits cells in
increasing distance order without any heap or imports beyond os.

Input: the single file in /input starts with T, then T blocks
of R C followed by R grid lines containing S, E, walls (#),
and open cells. Output: one integer per maze in /output —
the fewest steps from S to E, or -1 when E is unreachable.
