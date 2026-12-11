#!/usr/bin/env python3
"""Independent moment-matrix verification. Python >=3.10 and NumPy.

No files are read. Output is deterministic JSON. All ranks are computed
over the prime field F_65521. Only separately identified exact checks
or full-rank/witness sandwiches certify a rational rank.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import comb, factorial, prod
import json
import numpy as np

P = 65521
assert all(P % i for i in range(2, 257))

@lru_cache(None)
def cols(n, degree):
    """All weak compositions of a fixed degree."""
    if n == 1:
        return ((degree,),)
    return tuple((i,)+tail for i in range(degree+1)
                 for tail in cols(n-1, degree-i))

def rank_steps(M, ends):
    """Ranks of column prefixes by elimination with exact int64 residues."""
    A = np.array(M, dtype=np.int64, copy=True) % P
    row, pivots = 0, []
    for j in range(A.shape[1]):
        nz = np.flatnonzero(A[row:, j])
        if not len(nz):
            continue
        i = row + int(nz[0])
        if i != row:
            A[[row, i]] = A[[i, row]]
        A[row, j:] *= pow(int(A[row, j]), -1, P)
        A[row, j:] %= P
        idx = row + nz[1:]
        if len(idx):
            A[idx, j:] = (A[idx, j:] - A[idx, j, None]*A[row, j:]) % P
        row += 1
        pivots.append(j)
        if row == len(A):
            break
    return [sum(j < stop for j in pivots) for stop in ends]

def rank(A):
    return rank_steps(A, [A.shape[1]])[0]

def rows(N, D, allowed):
    return [u for u in cols(N, D)
            if allowed(tuple(i for i,t in enumerate(u) if not t))]

def moments(U, B):
    """Raw normalised face integrals via simplex factorial formula.

    For q = product lambda_i**(u_i-1) over the s positive coordinates,
    integral q*lambda**b dnu = (s-1)! prod (u_i-1+b_i)! /
                               (D+|b|-1)! unless b uses an absent vertex.
    No evaluation, divided differences or falling-factorial transform.
    """
    if not U:
        return np.zeros((0, len(B)), dtype=np.int64)
    D = sum(U[0])
    a, b = np.asarray(U, dtype=np.int64), np.asarray(B, dtype=np.int64)
    deg = b.sum(1)
    fact = np.array([factorial(i) % P for i in range(D+int(max(deg))+1)],
                    dtype=np.int64)
    den = np.array([pow(int(fact[D+t-1]), -1, P) for t in deg], dtype=np.int64)
    M = fact[(a>0).sum(1)-1, None]*den[None, :] % P
    for i in range(a.shape[1]):
        u, v = a[:, i, None], b[None, :, i]
        factors = np.where(u > 0, fact[u+v-1], (v == 0).astype(np.int64))
        M = M*factors % P
    return M

def matrix(N, D, U):
    blocks = [[b+(0,) for b in cols(N-1, k)] for k in range(D+1)]
    B = sum(blocks, [])
    return moments(U, B), [comb(k+N-1, N-1) for k in range(D+1)]

def diffs(seq):
    return [a-b for a,b in zip(seq,[0]+seq)]

def sign(p):
    return (-1)**sum(i > j for m,i in enumerate(p) for j in p[m+1:])

def exact_alt(N):
    """Use all permutations as an exact signed row witness.

    Row normalisation is division by integral q. On permutation rows
    all these integrals agree. Every barycentric monomial of homogeneous
    degree D-1 is tested, hence the entire lower polynomial space.
    """
    D = comb(N, 2)
    U = [(u, sign(u)) for u in permutations(range(N))]
    def pairing(b):
        total = 0
        for u, s in U:
            if b[u.index(0)]:
                continue
            total += s*prod(factorial(t-1+v)
                            for t,v in zip(u,b) if t)
        return Fraction(factorial(N-2)*total, factorial(D+sum(b)-1))
    assert all(pairing(b) == 0 for b in cols(N, D-1))
    mass = Fraction(factorial(N-2)*prod(factorial(i) for i in range(N-1)),
                    factorial(D-1))
    raw = sum(s*pairing(b) for b,s in U)
    normalised = raw/mass
    assert normalised == Fraction(factorial(N)*prod(factorial(i) for i in range(N)),
                                   prod(range(D, 2*D)))
    return dict(vertices=N, degree=D, signed_terms=len(U),
                homogeneous_columns_annihilated=len(cols(N, D-1)),
                signed_delta_raw=str(raw), signed_delta_scaled=str(normalised))

def check_tetra(n):
    N, D = 4, n+3
    U = rows(N,D,lambda absent:len(absent)<=1)
    M, ends = matrix(N,D,U)
    base = M[:, :ends[-2]]
    # Delta_4 times a basis modulo P_{n+2}, from differences in degree.
    Q = [a+(0,) for a in cols(N-1,n-3)]
    extra = np.zeros((len(U), len(Q)), dtype=np.int64)
    for p in permutations(range(N)):
        extra += sign(p)*moments(U, [tuple(i+j for i,j in zip(p,a)) for a in Q])
    r1, r2 = rank_steps(np.column_stack([base,extra]),[len(base.T), len(base.T)+len(Q)])
    assert r1 == len(U)-comb(n-1,2) and r2 == len(U)
    return dict(n=n, rows=len(U), base_mod=r1, extra_columns=len(Q), enriched_mod=r2)

def insertion(N, ell, D, k):
    count = 0
    for a in cols(N-1, k):
        parts = [1]+[0]*k
        for j in a:
            parts[j] += 1
            parts.sort(reverse=True)
        count += sum(max(0,m-ell) for m in parts) <= D-k
    return count

def check_skeleton(N,ell,n):
    D = n+N-ell
    U = rows(N,D,lambda absent:len(absent)<=ell)
    actual = rank_steps(*matrix(N,D,U))
    pred = [insertion(N,ell,D,k) for k in range(D+1)]
    assert diffs(actual) == pred, (N,ell,n,actual,pred)
    t = max(t for t in range(ell,N+1) if sum(i//ell for i in range(t))-t+ell <= n)
    assert actual.index(len(U)) == n-ell+t
    if ell==1 and N>=3:
        assert comb(n+N+1,N-1)-actual[n+2] == sum(
          comb(N-1,j) for j in range(1,min(n+2,N-1)+1))
    return dict(N=N,ell=ell,n=n,rows=len(U),ranks_mod=actual)

# Sparse exact integer polynomials in y_1,...,y_{N-1} after y_0=0.
def times(f,g):
    h = Counter()
    for a,c in f.items():
        for b,d in g.items():
            h[tuple(x+y for x,y in zip(a,b))] += c*d
    return {a:c for a,c in h.items() if c}

@lru_cache(None)
def divdiff(N,C,m):
    """[y_i, i in C] t^m = h_{m+1-|C|}(y_i, i in C)."""
    h = {}
    if m+1 >= len(C):
        for a in cols(len(C),m+1-len(C)):
            b = [0]*N
            for j,t in zip(C,a):
                b[j] = t
            if b[0] == 0:
                h[tuple(b[1:])] = 1
    return h

def determinant(N, L):
    if not L:
        return {(0,)*(N-1):1}
    ans = Counter()
    m = len(L)-1
    for i,C in enumerate(L):
        v = divdiff(N,C,m)
        if not v:
            continue
        w = determinant(N,L[:i]+L[i+1:])
        for a,c in times(v,w).items():
            ans[a] += (-1)**(m+i)*c
    return {a:c for a,c in ans.items() if c}

def minor_rank(N, C, q, k):
    B = cols(N-1,k)
    if q<=0:
        return len(B)
    idx = {a:j for j,a in enumerate(B)}
    vectors = []
    for L in combinations(C,q):
        p = determinant(N,L)
        if not p:
            continue
        deg = sum(next(iter(p)))
        assert all(sum(a)==deg for a in p)
        if deg > k:
            continue
        if deg == 0:
            return len(B)
        for shift in cols(N-1,k-deg):
            row = [0]*len(B)
            for a,c in p.items():
                row[idx[tuple(i+j for i,j in zip(a,shift))]]=c
            vectors.append(row)
    return rank(np.array(vectors,dtype=np.int64)) if vectors else 0

def check_graph(N, edges, D):
    E = set(edges)
    def clique(S):
        return all(e in E for e in combinations(sorted(S),2))
    C = tuple(tuple(j for j in range(i) if (j,i) in E)+(i,) for i in range(N))
    if not all(clique(S) for S in C):
        return None
    U = rows(N,D,clique)
    actual = rank_steps(*matrix(N,D,U))
    minors = [minor_rank(N,C,N-D+k,k) for k in range(D+1)]
    assert diffs(actual)==minors, (N,E,D,actual,minors)
    return dict(N=N, edges=sorted(E), D=D, rows=len(U), increments_mod=minors)

def main():
    result = dict(prime=P, exact=[exact_alt(4),exact_alt(5)],
                  tetra=[check_tetra(n) for n in range(3,10)])
    families = [check_skeleton(N,ell,n)
                for N in range(2,6) for ell in range(1,N)
                for n in range(0,5)]
    families += [check_skeleton(5,1,6),check_skeleton(6,2,3),check_skeleton(6,3,3)]
    assert families[-3]['ranks_mod'][-2:] == [545,546]
    result['skeleton'] = families
    graphs = []
    for N in range(2,5):
        pairs = list(combinations(range(N),2))
        for count in range(len(pairs)+1):
            for edges in combinations(pairs,count):
                for D in (N-1,N+1):
                    record = check_graph(N, edges, D)
                    if record is not None:
                        graphs.append(record)
    for N,edges in [(5,[(0,1),(1,2),(2,3),(3,4)]),
                    (5,[(0,1),(0,2),(1,2),(1,3),(2,3),(2,4),(3,4)]),
                    (5,[(0,1),(0,2),(0,3),(0,4)]),
                    (6,[(0,1),(0,2),(1,2),(2,3),(3,4),(3,5),(4,5)])]:
        g = check_graph(N, edges, N+1)
        assert g is not None
        graphs.append(g)
    result['graphs'] = graphs
    result['counts'] = dict(skeleton_cases=len(families), graph_cases=len(graphs),
                skeleton_layers=sum(len(f['ranks_mod']) for f in families),
                graph_layers=sum(len(g['increments_mod']) for g in graphs))
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__ == '__main__':
    main()
