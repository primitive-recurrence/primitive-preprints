#!/usr/bin/env python3
"""Exact public replay; no dependencies, network, secret map, or timings."""
from collections import Counter, defaultdict
from itertools import product
import json


def orientation(n):
    # Freeze the observation: equivalence under reversal and complement.
    def images(x):
        r = x[::-1]
        c = tuple(1-b for b in x)
        return x, r, c, c[::-1]
    words = list(product((0, 1), repeat=n))
    orbits = Counter(min(images(x)) for x in words)
    rev = sum(x == x[::-1] for x in words)
    comprev = sum(x[::-1] == tuple(1-b for b in x) for x in words)
    predicted = (2**n + 2**((n+1)//2) + (2**(n//2) if n % 2 == 0 else 0)) // 4
    assert rev == 2**((n+1)//2)
    assert comprev == (2**(n//2) if n % 2 == 0 else 0)
    assert len(orbits) == predicted
    assert sum(orbits.values()) == 2**n
    return dict(n=n, states=2**n, complementary_pairs=2**(n-1),
                reversal_fixed=rev, reverse_equals_complement=comprev,
                orbits=len(orbits), orbit_sizes=dict(sorted(Counter(orbits.values()).items())))


def triangles():
    # Enumerate raw assignments, not the table-switch construction.
    groups = defaultdict(Counter)
    for bits in product((0, 1), repeat=15):
        edges, counts, quota = [], [0]*4, [0]*3
        for i in range(0, 15, 3):
            x, y, z = bits[i:i+3]
            u, v = x^y, x^z
            edges.append((u, y^z, v))
            counts[2*u+v] += x
            for j, b in enumerate((x,y,z)):
                quota[j] += b
        groups[tuple(edges),tuple(quota)][tuple(counts)] += 1
    hist = Counter(len(g) for g in groups.values())
    ambiguous = [g for g in groups.values() if len(g)>1]
    collisions = sum(len({k[0]%2 for k in g}) != len(g) for g in groups.values())
    assert len(groups) == 17664 and hist == {1:17184,2:480}
    assert collisions == 0
    assert all(sorted(g.values()) == [1,2] for g in ambiguous)
    # Targeted eight-triangle negative control: every type occurs twice.
    types = [(0,0),(0,0),(0,1),(0,1),(1,0),(1,0),(1,1),(1,1)]
    control = Counter()
    for xs in product((0,1), repeat=8):
        ys = [x^u for x,(u,v) in zip(xs,types)]
        zs = [x^v for x,(u,v) in zip(xs,types)]
        if (sum(xs),sum(ys),sum(zs)) != (4,4,4):
            continue
        k=[0]*4
        for x,(u,v) in zip(xs,types):
            k[2*u+v]+=x
        control[tuple(k)]+=1
    assert control == {(0,2,2,0):1,(1,1,1,1):16,(2,0,0,2):1}
    assert len({k[0]%2 for k in control}) == 2
    return dict(assignments=2**15, feasible=len(groups), profiles=dict(sorted(hist.items())),
                ambiguous_model_multiplicities=[1,2], parity_collisions=collisions,
                eight_triangle_control=[dict(profile=k, models=v, parity=k[0]%2)
                                        for k,v in sorted(control.items())])


def clock(a):
    # Multiplication by [[a,1],[1,0]] modulo 323.
    x,y,z,w = 1,0,0,1
    for t in range(1,1000):
        x,y,z,w = (a*x+z)%323,(a*y+w)%323,x,y
        if x==w and y==z==0 and t>0:
            if x==1:
                return t, mid
            mid=(t,x)
    raise AssertionError('no full return')


def main():
    rows = [orientation(n) for n in range(1,15)]
    assert rows[11]['orbits'] == 1056 and rows[11]['reverse_equals_complement'] == 64
    fib,pell=clock(1),clock(2)
    assert fib==(36,(18,305)) and pell==(80,(40,305))
    from math import gcd
    joint=fib[0]*pell[0]//gcd(fib[0],pell[0])
    assert joint==720
    receipt=dict(orientation=rows, triangles=triangles(),
                 clocks=dict(modulus=323,fibonacci=fib,pell=pell,joint_period=joint))
    print(json.dumps(receipt,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
