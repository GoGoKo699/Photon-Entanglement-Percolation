from collections import Counter
from itertools import product
from math import log2
def entropy(edges):
    pairs=[]
    for x in product((0,1),repeat=len(edges)):
        d=Counter(e[b] for e,b in zip(edges,x))
        key=tuple(sorted(d.items()))
        z=tuple(b for e,b in zip(edges,x) if 0 in e)
        pairs.append((key,z))
    first=Counter(d for d,z in pairs)
    full=Counter(pairs)
    return sum(log2(first[d]/full[d,z]) for d,z in pairs)/len(pairs)
tree=[(0,1),(1,2)]
values=[entropy(tree),entropy(tree+[(2,0)]),entropy(tree+[(2,3),(3,0)])]
assert values == [0,.25,.125]
print(values)
