#!/usr/bin/env python3
"""Two independent mod-2 rank calculations for partial elimination ideals.

No external dependencies. Compare (1) a direct translation of every
permitted monomial with (2) restriction of all homogeneous monomials in
difference coordinates to every proper partition flat. The proof gives
an inclusion, so equal dimensions imply equality in the specified piece.
Vertices are indexed from zero. No numerical tolerances are used.
"""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
import json

@lru_cache(None)
def comp(n,d):
    if n==1:return ((d,),)
    return tuple((u,)+a for u in range(d+1) for a in comp(n-1,d-u))

@lru_cache(None)
def partitions(n):
    if n==1:return ((0,),)
    return tuple(p+(v,) for p in partitions(n-1) for v in range(max(p)+2))

def independent_insert(basis,mask):
    while mask:
        j=mask.bit_length()-1
        if j not in basis:
            basis[j]=mask
            break
        mask ^= basis[j]

@lru_cache(None)
def translate_rows(N,D,k):
    # Coefficients after substituting x0=z and xi=yi+z. Lucas modulo 2.
    ans=[]
    for a in comp(N-1,k):
        bits=0
        for j,u in enumerate(comp(N,D)):
            if all((v&w)==w for v,w in zip(u[1:],a)):
                bits|=1<<j
        ans.append(bits)
    return tuple(ans)

def translated(N,D,E):
    allowed=0
    for j,u in enumerate(comp(N,D)):
        missing=[i for i,d in enumerate(u) if not d]
        if all(e in E for e in combinations(missing,2)):
            allowed|=1<<j
    basis={}
    out=[]
    # Row-rank gain after adding the coefficients of y-degree k equals
    # the dimension of the image with all earlier coefficients forced zero.
    for k in range(D+1):
        prev=len(basis)
        for bits in translate_rows(N,D,k):
            independent_insert(basis,bits&allowed)
        out.append(len(basis)-prev)
    assert sum(out)==allowed.bit_count()
    return out

@lru_cache(None)
def flat_rows(p,k):
    # Assign distinct indeterminates to the colours, anchoring colour 0.
    dic={}
    for j,a in enumerate(comp(len(p)-1,k)):
        exps=[0]*(max(p)+1)
        for c,t in zip(p[1:],a):
            exps[c]+=t
        if not exps[0]:
            key=tuple(exps)
            dic[key]=dic.get(key,0)|(1<<j)
    return tuple(dic.values())

def flats(N,D,E):
    out=[]
    for k in range(D+1):
        s=N-D+k-1
        basis={}
        for p in partitions(N):
            if max(p)+1==s and all(p[i]!=p[j] for i,j in E):
                for mask in flat_rows(p,k):
                    independent_insert(basis,mask)
        out.append(len(comp(N-1,k))-len(basis))
    return out

def representatives():
    # All labelled graphs with fixed parts 012 and 345, modulo S3 x S3.
    pairs=list(product(range(3),range(3,6)))
    ctr=Counter()
    for mask in range(1<<9):
        E=[e for i,e in enumerate(pairs) if (mask>>i)&1]
        name=min(tuple(sorted((a[i],b[j-3]) for i,j in E))
                 for a in permutations(range(3)) for b in permutations(range(3,6)))
        ctr[name]+=1
    return ctr

def main():
    ctr=representatives()
    assert sum(ctr.values())==512
    holes=0
    cases=[]
    for edges,weight in sorted(ctr.items()):
        # On 3+3 vertices the only possible long induced hole is the full
        # C6, recognisable by every vertex having degree two.
        cyc=all(sum(i in e for e in edges)==2 for i in range(6))
        if cyc:holes+=weight
        for D in (4,5,6,7):
            a,b=translated(6,D,edges),flats(6,D,edges)
            assert all(x<=y for x,y in zip(a,b))
            if not cyc:assert a==b
            if cyc and D==5:assert (a[3],b[3])==(10,11)
            cases.append(dict(edges=edges,weight=weight,cycle=cyc,D=D,
                              coefficient_dimensions=a,flat_dimensions=b))
    assert holes==6
    # Start with H on 0..4: the
    # 4-cycle 0-3-1-2-0 is K_{2,2}. It has the identities by the join
    # theorem, and adding leaf 4 preserves them. The new vertex 5 sees
    # 0,1,2 with the single nonadjacent pair 0,1 and N(1) subset N(0).
    edges=((0,2),(0,3),(0,4),(0,5),(1,2),(1,3),(1,5),(2,5))
    for D in (4,5,6,7):
        a,b=translated(6,D,edges),flats(6,D,edges)
        assert a==b
        cases.append(dict(edges=edges,weight=1,mixed=True,D=D,
                          coefficient_dimensions=a,flat_dimensions=b))
    print(json.dumps(dict(prime=2, labelled=512, labelled_cycles=holes,
         representatives=len(ctr),cases=len(cases),
         layers=sum(r['D']+1 for r in cases),
         strict_layers=sum(x!=y for r in cases for x,y in
                       zip(r['coefficient_dimensions'],r['flat_dimensions'])),
         data=cases),indent=2))

if __name__=='__main__':
    main()
