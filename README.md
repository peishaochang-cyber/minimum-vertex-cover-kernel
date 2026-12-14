# Minimum Vertex Cover — exact solver

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/peishaochang-cyber/minimum-vertex-cover-kernel/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/peishaochang-cyber/minimum-vertex-cover-kernel/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) "Minimum Vertex Cover: Fast Exact
Graph Kernel" (free entry, $2 USDC pool, top 3 paid).

`main.py` (Python 3, standard library only, no network) reads a batch of
undirected graphs — `T`, then per graph `N M` followed by `M` edges
`u v` (N <= 40, T <= 64) — from `/input/<id>.in` (or stdin) and writes
the exact minimum vertex cover size of each graph, one integer per line,
to `/output/<id>.out` (or stdout).

Method: connected-component split, then branch and bound with leaf
reduction, a maximal-matching lower bound, a greedy upper bound,
alive-mask memoisation, and branching on a maximum-degree vertex.

Verified: official sample outputs 3 / 3 / 2; 3,000 random small graphs
match brute force; a batch of 64 random N=40 graphs solves in under
0.2 s at every density tested.
