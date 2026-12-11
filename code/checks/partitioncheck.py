"""Direct homogeneous restrictions versus binomial coefficient extraction.
All 3+3 labelled bipartite edge sets. No use of an elimination ordering.
"""
import numpy as np
from itertools import product, permutations, combinations
from math import comb,prod
from functools import lru_cache
from collections import Counter

@lru_cache(None)
def exps(n,k):
    if n==0: return ((),) if k==0 else ()
    return tuple((h,)+v for h in range(k+1) for v in exps(n-1,k-h))

def parts(n):
    if not n: yield ();return
    for u in parts(n-1):
        for j in range(2+max(u,default=-1)):yield u+(j,)

def rank(rows,p):
    piv={}
    for raw in rows:
        v=raw.copy()%p
        while (nz:=np.flatnonzero(v)).size:
            i=int(nz[0])
            if i not in piv:
                piv[i]=v*pow(int(v[i]),-1,p)%p;break
            v=(v-v[i]*piv[i])%p
    return len(piv)

n=6
edges=list(product(range(3),range(3,6)))
# Group isomorphic labelled graphs by permutation within the two parts.
def canonical(G):
    return min(tuple(sorted((p[i],q[j-3]) for i,j in G))
               for p in permutations(range(3)) for q in permutations(range(3,6)))
hist=Counter(canonical([e for e,a in zip(edges,v) if a]) for v in product(range(2),repeat=9))

@lru_cache(None)
def all_rows(D,k):
    # Translate the first variable to z, all remaining ones to z+y_i.
    B=sum((exps(n-1,d) for d in range(k+1)),())
    return [(tuple(i for i,t in enumerate(u) if not t),
             np.array([prod(comb(c,d) for c,d in zip(u[1:],b)) for b in B],dtype=np.int64))
            for u in exps(n,D) if u.count(0)<=2]

@lru_cache(None)
def restrictions(u,k):
    # Exact coefficients on a flat, not just evaluation over finite fields.
    B=exps(n-1,k); R={}
    for j,v in enumerate(B):
        if any(c and not i for i,c in zip(u[1:],v)): continue
        a=tuple(sum(c for i,c in zip(u[1:],v) if i==b) for b in range(1,max(u)+1))
        if a not in R:R[a]=np.zeros(len(B),dtype=np.int64)
        R[a][j]=1
    return list(R.values())

def main():
    gaps=[]; count=0
    for G,mult in sorted(hist.items()):
        is_cycle=all(sum(i in e for e in G)==2 for i in range(n))
        for r in range(n):
            flats=[u for u in parts(n) if max(u)+1==n-r-1 and all(u[a]!=u[b] for a,b in G)]
            for k in range(4):
                A=[v for missing,v in all_rows(k+r,k) if len(missing)<=1 or missing in G]
                dim=len(exps(n-1,k))
                F=[v for u in flats for v in restrictions(u,k)]
                for p in (2,3,101):
                    size=rank(A,p)-rank([v[:-dim] for v in A],p)
                    target=dim-rank(F,p)
                    assert size<=target
                    if size<target:
                        assert is_cycle
                        gaps.append((p,r,k,size,target))
                    count+=1
    assert set(p for p,r,k,*_ in gaps if r==2 and k==3)=={2,3,101}
    print('labelled graphs / colour-preserving representatives / comparisons:',sum(hist.values()),len(hist),count)
    print('Only C6 gave strict containments. (prime,r,degree,coefficient dim,flat dim):', gaps)

if __name__=='__main__': main()
