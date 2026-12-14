"""Exact minimum vertex cover for batches of small undirected graphs.

Reads T graphs (N <= 40) and writes the exact minimum vertex cover size
of each, one integer per line. Pure standard library, no network.

Method: split into connected components, then branch and bound per
component -- leaf reduction (a degree-1 vertex's neighbour belongs to
some optimum), a maximal-matching lower bound, a greedy upper bound,
memoisation on the alive-vertex mask, and branching on a maximum-degree
vertex (take it, or take all of its neighbours).
"""
import glob
import sys
sys.setrecursionlimit(10000)


def component_cover(adj, verts):
    """Minimum vertex cover size of one connected component.

    adj: global adjacency bitmasks; verts: list of vertex ids in it.
    Vertices are remapped to 0..n-1 for tight bit operations.
    """
    pos = {v: i for i, v in enumerate(verts)}
    n = len(verts)
    nb = [0] * n
    for v in verts:
        m = 0
        a = adj[v]
        while a:
            b = a & -a
            m |= 1 << pos[b.bit_length() - 1]
            a ^= b
        nb[pos[v]] = m

    # Greedy upper bound: repeatedly take a maximum-degree vertex.
    alive = (1 << n) - 1
    greedy = 0
    a = alive
    while True:
        best_v, best_d = -1, 0
        m = a
        while m:
            b = m & -m
            v = b.bit_length() - 1
            d = (nb[v] & a).bit_count()
            if d > best_d:
                best_v, best_d = v, d
            m ^= b
        if best_d == 0:
            break
        greedy += 1
        a &= ~(1 << best_v)
    best = [greedy]
    seen = {}

    def search(alive, chosen):
        # Leaf reduction: degree-1 vertex v with neighbour u -> take u.
        while True:
            leaf_u = -1
            m = alive
            while m:
                b = m & -m
                v = b.bit_length() - 1
                ns = nb[v] & alive
                if ns and not (ns & (ns - 1)):
                    leaf_u = ns.bit_length() - 1
                    break
                m ^= b
            if leaf_u < 0:
                break
            chosen += 1
            if chosen >= best[0]:
                return
            alive &= ~(1 << leaf_u)
        # Drop isolated vertices; find max-degree vertex and edge count.
        branch_v, branch_d, edges2 = -1, 0, 0
        m = alive
        while m:
            b = m & -m
            v = b.bit_length() - 1
            d = (nb[v] & alive).bit_count()
            edges2 += d
            if d > branch_d:
                branch_v, branch_d = v, d
            m ^= b
        if edges2 == 0:
            if chosen < best[0]:
                best[0] = chosen
            return
        if chosen + 1 >= best[0]:
            return
        prev = seen.get(alive)
        if prev is not None and prev <= chosen:
            return
        seen[alive] = chosen
        # Lower bound: size of a greedy maximal matching.
        rest = alive
        matching = 0
        while rest:
            b = rest & -rest
            v = b.bit_length() - 1
            ns = nb[v] & rest
            if ns:
                matching += 1
                rest &= ~b & ~(ns & -ns)
            else:
                rest &= ~b
        if chosen + matching >= best[0]:
            return
        # Branch: take branch_v, or take all of its neighbours.
        search(alive & ~(1 << branch_v), chosen + 1)
        ns = nb[branch_v] & alive
        search(alive & ~ns & ~(1 << branch_v), chosen + branch_d)

    search(alive, 0)
    return best[0]


def min_cover(n, edges):
    adj = [0] * n
    for u, v in edges:
        if u != v:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
    total = 0
    rest = 0
    for v in range(n):
        if adj[v]:
            rest |= 1 << v
    while rest:
        # One connected component via flood fill on bitmasks.
        seed = rest & -rest
        comp = seed
        frontier = seed
        while frontier:
            nxt = 0
            m = frontier
            while m:
                b = m & -m
                nxt |= adj[b.bit_length() - 1]
                m ^= b
            frontier = nxt & rest & ~comp
            comp |= frontier
        verts = []
        m = comp
        while m:
            b = m & -m
            verts.append(b.bit_length() - 1)
            m ^= b
        total += component_cover(adj, verts)
        rest &= ~comp
    return total


def solve_text(text):
    it = iter(text.split())
    t = int(next(it, 0))
    out = []
    for _ in range(t):
        n = int(next(it))
        m = int(next(it))
        edges = [(int(next(it)), int(next(it))) for _ in range(m)]
        out.append(str(min_cover(n, edges)))
    return "\n".join(out)


def main():
    files = sorted(glob.glob("/input/*.in"))
    if files:
        for name in files:
            result = solve_text(open(name).read())
            with open("/output/" + name[7:-3] + ".out", "w") as fh:
                fh.write(result + "\n")
    else:
        print(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
