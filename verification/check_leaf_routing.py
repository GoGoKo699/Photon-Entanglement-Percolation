"""Exact small-graph checks for the two-leaf formula. Python 3, standard library."""
from collections import defaultdict
from itertools import combinations, product


def check(n, core):
    edges = [(n, 0), *core, (1, n+1)]
    counts = defaultdict(lambda: [0, 0])
    for flips in product((0, 1), repeat=len(edges)):
        arcs = [(y, x) if f else (x, y) for (x, y), f in zip(edges, flips)]
        heads = [y for x, y in arcs]
        if heads.count(n) + heads.count(n+1) != 1:
            continue
        key = tuple(heads.count(i) for i in range(n))
        side = heads.count(n)
        reached = {n + side}
        for _ in range(n+1):
            reached |= {y for x, y in arcs if x in reached}
        entry = counts[key]
        entry[side] += 1
        counts.setdefault((key, side), set()).add(n + 1 - side in reached)
    pairs = []
    for rec, ab in counts.items():
        if isinstance(ab, set):
            continue
        for side, count in enumerate(ab):
            if count:
                assert counts[rec, side] == {bool(min(ab))}
        if min(ab):
            pairs.append(tuple(ab))
    return sorted(pairs)


for n in range(2, 5):
    possible = list(combinations(range(n), 2))
    for mask in product((0, 1), repeat=len(possible)):
        check(n, [e for e, bit in zip(possible, mask) if bit])
pairs = check(3, [(0, 1), (0, 2), (1, 2)])
assert pairs == [(1, 1), (1, 1), (1, 2), (2, 1)]
assert sum(map(sum, pairs)) == 10 and sum(2 * min(p) for p in pairs) == 8
print("All simple cores on 2 to 4 sites checked. Triangle feasibility 10/32, success 8/32.")
