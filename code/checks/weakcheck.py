#!/usr/bin/env python3
"""Check coefficient layers and proper-flat recurrences over F_2.
Requires nestedcheck.py in the same directory. No external dependencies.
"""
from itertools import combinations, permutations
from functools import lru_cache
from collections import Counter
from math import comb, factorial
from nestedcheck import translated, flats, partitions
import json

@lru_cache(None)
def pairs(n):
    return tuple(combinations(range(n),2))

def canon(n,E):
    return relabel[n][tuple(sorted(E))]

relabel={}
def representatives(n):
    # Orbit enumeration for simple graphs, with all label permutations.
    rep=[]
    d={}
    relabel[n]=d
    bits=pairs(n)
    for m in range(1<<len(bits)):
        E=tuple(e for i,e in enumerate(bits) if (m>>i)&1)
        if E in d: continue
        rep.append(E)
        for p in permutations(range(n)):
            F=tuple(sorted((min(p[i],p[j]),max(p[i],p[j])) for i,j in E))
            d[F]=E
    assert len(d)==1<<len(bits)
    assert len(rep)==(0,1,2,4,11,34,156)[n]
    return rep

def weak(n,E):
    # For 5 or 6 vertices test all possible induced cycles in both graphs.
    for F in (E, set(pairs(n))-set(E)):
        for size in range(5,n+1):
            for S in combinations(range(n),size):
                if not all(sum(a in S and b in S and v in (a,b) for a,b in F)==2
                           for v in S):continue
                reach={S[0]}
                for _ in S:
                    reach|={v for e in F if set(e)<=set(S) and reach.intersection(e)
                            for v in e}
                if len(reach)==size:return False
    return True

def two_pair(n,E):
    near=[{j for i,j in E if i==v}|{i for i,j in E if j==v} for v in range(n)]
    for i,j in pairs(n):
        if (i,j) in E:continue
        # A shortest connecting path avoiding common neighbours
        # is induced, and has length at least three if it exists.
        omit=near[i]&near[j]
        reach={i}
        for _ in range(n):
            reach |= set.union(*(near[v] for v in reach))-omit
        if j not in reach:return i,j
    return None

def successors(n,E,p):
    i,j=p
    add=canon(n,E+(p,))
    def ident(t):return i if t==j else t-int(t>j)
    ctr=canon(n-1,{tuple(sorted((ident(a),ident(b)))) for a,b in E})
    return add,ctr

@lru_cache(None)
def hist(n,E,s):
    # Coefficients of (1-u)^s B_s. Stop when n=s, since every vertex can
    # then be put in its own class. Empty flat family has Hilbert series 0.
    if s<1:return Counter()
    if s==n:return Counter({0:1})
    if len(E)==comb(n,2):return Counter()
    p=two_pair(n,E)
    assert p is not None
    add,ctr=successors(n,E,p)
    assert weak(n,add) and weak(n-1,ctr)
    ans=Counter({j+1:c for j,c in hist(n,add,s).items()})
    ans.update(hist(n-1,ctr,s))
    return ans

def dimension(n,E,s,k):
    if s<1:return 0
    # Difference coordinates remove one freely adjoined variable.
    if s==1:return hist(n,E,s)[k]
    return sum(c*comb(k-j+s-2,s-2) for j,c in hist(n,E,s).items() if j<=k)

def main():
    results=[]
    total=0
    for n in range(1,7):
        allgraphs=representatives(n)
        if n==1:continue
        family=[E for E in allgraphs if weak(n,E)]
        for E in family:
            proper=Counter(max(p)+1 for p in partitions(n)
                           if all(p[i]!=p[j] for i,j in E))
            for s in range(1,n+1):
                assert sum(hist(n,E,s).values())==proper[s]
            for D in (n-2,n-1,n,n+1):
                if not D:continue
                a,b=translated(n,D,E),flats(n,D,E)
                c=[comb(n+k-2,k)-dimension(n,E,n-D+k-1,k) for k in range(D+1)]
                assert a==b==c,(n,E,D,a,b,c)
                total+=len(a)
        results.append(dict(vertices=n,representatives=len(allgraphs),
                            weak_representatives=len(family),
                            weak_labelled=sum(weak(n,E) for E in relabel[n])))
    print(json.dumps(dict(prime=2,graphs=results,layers=total),indent=2))

if __name__=='__main__':
    main()
