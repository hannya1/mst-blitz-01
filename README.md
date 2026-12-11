# Minimum Spanning Tree Blitz

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hannya1/mst-blitz-01/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hannya1/mst-blitz-01/reward.svg)](https://make.fun)

Computes the exact minimum spanning tree weight, or -1 for a disconnected graph.
Python 3.13, standard library only; all weights and totals use exact integers.

Run `python3 main.py`. It discovers the only `/input/<id>.in` file and writes
one line to `/output/<id>.out`. The output directory must exist.

Kruskal's algorithm uses packed integer edges, cached-parent iterative path
halving and union by size. Loops are discarded before storage, and processing
stops after accepting n-1 edges. Complexity is O(m log m) time and O(n + m)
memory.

Practice-file benchmarks on the available Python 3.12.3 runtime (median of 15
runs, input bytes already loaded): split/map parsing 33.31 ms; manual byte
scanner 164.21 ms. Sorting, including list copying: tuples 36.80 ms; packed
integers 18.60 ms. The solver therefore uses split/map parsing and packs edges
as `(w << 32) | (u << 16) | v`. Python 3.13 was unavailable locally.

Validation: all seven public examples pass; revised practice median wall time
was 0.160 s over 15 fresh processes, including startup (range 0.155–0.193 s).
User namespaces were unavailable, so file I/O was tested using a temporary copy
with only `/input/` and `/output/` paths replaced. Independent checks passed
1,008 small cases using exhaustive spanning-tree enumeration, 100 additional
random graphs using Prim, and connected/disconnected 50,000-vertex chains.
This revision additionally passed 200 random graphs against independent Prim,
including loops, duplicate edges, zero weights, and weights of 2^62-1.
