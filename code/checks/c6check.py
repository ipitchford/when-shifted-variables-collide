#!/usr/bin/env python3
"""Integer checks on induced even-cycle counterexamples. No dependencies."""
from collections import Counter
from itertools import product
from math import comb
import json

def allowed(m):
    for i in range(m):
        u=[1]*m
        u[i]=0
        yield tuple(u)
        u[(i+1)%m]=0
        for j in range(m):
            if u[j]:
                v=u[:]
                v[j]=2
                yield tuple(v)

def check(m):
    assert m>=6 and m%2==0
    rows=list(allowed(m))
    assert len(set(rows))==len(rows)==m*(m-1)
    for u in rows:
        assert sum(u)==m-1
        assert (1-u[2])*(1-u[3])*(1-u[5])==(u[3]-u[4])*comb(u[5],2)
    coeff=Counter()
    for i in range(1,m-1):
        coeff[(i,i,i+1)] += (-1)**i
        coeff[(i,i+1,i+1)] += (-1)**i
    sep=coeff[(3,5,5)]-coeff[(4,5,5)]+coeff[(2,3,5)]
    assert sep==-1
    count=0
    for choices in product((1,2),repeat=m-1):
        labels=[0]
        for s in choices:
            labels.append((labels[-1]+s)%3)
        if not labels[-1]:continue
        count+=1
        signs=Counter()
        for i,c in enumerate(labels):
            j=labels[(i+1)%m]
            assert c!=j
            signs[tuple(sorted((c,j)))] += (-1)**i
        assert all(v==0 for v in signs.values())
        # Symbolic restriction of the cubic to the two unanchored colours.
        p=Counter()
        for mon,weight in coeff.items():
            key=tuple(sorted(labels[i] for i in mon))
            if 0 not in key:
                p[key]+=weight
        assert all(v==0 for v in p.values())
    assert 3*count==2**m+2
    return dict(m=m,r=m-4,rows=len(rows),proper_colourings_first_label_fixed=count,
                cubic_functional=sep)

if __name__=='__main__':
    print(json.dumps([check(m) for m in range(6,17,2)],indent=2))
