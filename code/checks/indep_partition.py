"""Independent check (lead's own code) of the partition/coefficient-ideal claims.

For a graph G on N vertices, the clique-family ideal Q_G is spanned by the
monomials whose zero exponents form a clique. K_r(Q_G) in degree k is the set
of coefficients of z^r in H(y+z*1) over all H in Q_G of degree k+r whose
translate has z-degree at most r. L_s(G) cap A in degree k is the set of
translation-invariant forms of degree k vanishing on every proper s-partition
flat. We compare dim K_r[k] with dim (L_{N-r-1} cap A)[k] over F_p.

Also tests whether the polynomial is in the radical set-theoretically is NOT done
here; only dimensions of graded pieces. Exact arithmetic mod p via python-flint.
"""
import itertools, sys
from math import comb
from flint import nmod_mat

def monomials(n, d):
    if n == 1:
        yield (d,); return
    for a in range(d + 1):
        for rest in monomials(n - 1, d - a):
            yield (a,) + rest

def cliques(N, E):
    adj = {(min(a, b), max(a, b)) for a, b in E}
    out = set()
    for k in range(N + 1):
        for S in itertools.combinations(range(N), k):
            if all((a, b) in adj for a, b in itertools.combinations(S, 2)):
                out.add(frozenset(S))
    return out

def rank(rows, ncols, p):
    if not rows or ncols == 0:
        return 0
    M = nmod_mat(len(rows), ncols, [x % p for r in rows for x in r], p)
    return M.rank()

def nullspace(rows, ncols, p):
    """basis of {v : rows*v = 0} as list of lists mod p"""
    if not rows:
        return [[1 if i == j else 0 for i in range(ncols)] for j in range(ncols)]
    M = nmod_mat(len(rows), ncols, [x % p for r in rows for x in r], p)
    X, nullity = M.nullspace()
    return [[int(X[i, j]) for i in range(ncols)] for j in range(nullity)]

def translate(u):
    """coefficients of prod (y_i+z)^{u_i}: dict (a, j) -> int, a exponent of y, j of z"""
    terms = {((), 0): 1}
    for ui in u:
        new = {}
        for (a, j), c in terms.items():
            for t in range(ui + 1):
                key = (a + (t,), j + ui - t)
                new[key] = new.get(key, 0) + c * comb(ui, t)
        terms = new
    return terms

def dim_K(N, E, r, k, p):
    cl = cliques(N, E)
    D = k + r
    cols = [u for u in monomials(N, D) if frozenset(i for i in range(N) if u[i] == 0) in cl]
    if not cols:
        return 0
    cons_index, img_index = {}, {}
    cons, img = {}, {}
    for ci, u in enumerate(cols):
        for (a, j), c in translate(u).items():
            if c % p == 0:
                continue
            if j > r:
                idx = cons_index.setdefault((a, j), len(cons_index))
                cons.setdefault(idx, {})[ci] = c
            elif j == r:
                idx = img_index.setdefault(a, len(img_index))
                img.setdefault(idx, {})[ci] = c
    n = len(cols)
    crow = [[cons[i].get(c, 0) for c in range(n)] for i in range(len(cons_index))]
    ker = nullspace(crow, n, p)
    if not ker or not img_index:
        return 0
    # image of kernel vectors under img map
    imrows = []
    for v in ker:
        imrows.append([sum(img[i].get(c, 0) * v[c] for c in img[i]) % p for i in range(len(img_index))])
    return rank(imrows, len(img_index), p)

def proper_partitions(N, E, s):
    adj = {(min(a, b), max(a, b)) for a, b in E}
    def rec(i, parts):
        if i == N:
            if len(parts) == s:
                yield [list(P) for P in parts]
            return
        for P in parts:
            if all((min(i, q), max(i, q)) not in adj for q in P):
                P.append(i); yield from rec(i + 1, parts); P.pop()
        if len(parts) < s:
            parts.append([i]); yield from rec(i + 1, parts); parts.pop()
    yield from rec(0, [])

def dim_L_cap_A(N, E, s, k, p):
    """dim of degree-k translation-invariant forms vanishing on all proper s-flats"""
    if s < 0:
        return comb(k + N - 2, N - 2)  # unit ideal
    basis = list(monomials(N - 1, k))  # monomials in d_i = y_i - y_0, i=1..N-1
    dimA = len(basis)
    parts = list(proper_partitions(N, E, s))
    if not parts:
        return dimA
    rows_by_key = {}
    for pi in parts:
        lab = [0] * N
        for b, P in enumerate(pi):
            for v in P:
                lab[v] = b
        # d_i -> w_{lab i} - w_{lab 0}; expand monomial
        for bi, e in enumerate(basis):
            poly = {tuple([0] * s): 1}
            for i in range(1, N):
                for _ in range(e[i - 1]):
                    new = {}
                    for mon, c in poly.items():
                        if lab[i] == lab[0]:
                            continue
                        m1 = list(mon); m1[lab[i]] += 1
                        m2 = list(mon); m2[lab[0]] += 1
                        new[tuple(m1)] = (new.get(tuple(m1), 0) + c) % p
                        new[tuple(m2)] = (new.get(tuple(m2), 0) - c) % p
                    poly = new
            for mon, c in poly.items():
                if c % p:
                    rows_by_key.setdefault((tuple(map(tuple, pi)), mon), {})[bi] = c
    rows = [[d.get(b, 0) for b in range(dimA)] for d in rows_by_key.values()]
    return dimA - rank(rows, dimA, p)

def graph_cycle(m):
    return [(i, (i + 1) % m) for i in range(m)]

def complement(N, E):
    S = {(min(a, b), max(a, b)) for a, b in E}
    return [(a, b) for a, b in itertools.combinations(range(N), 2) if (a, b) not in S]

def compare(name, N, E, kmax, primes):
    bad = []
    for p in primes:
        for r in range(N):
            s = N - r - 1
            for k in range(kmax + 1):
                a, b = dim_K(N, E, r, k, p), dim_L_cap_A(N, E, s, k, p)
                if a != b:
                    bad.append((p, r, k, a, b))
    print(f"{name}: N={N} |E|={len(E)} kmax={kmax} primes={primes} mismatches={bad}")
    return bad

if __name__ == "__main__":
    P = [2, 3, 32003]
    # fingerprint 1: C6, r=2, degree 3 -> 10 versus 11
    print("C6 r=2 k=3:", dim_K(6, graph_cycle(6), 2, 3, 32003), "vs", dim_L_cap_A(6, graph_cycle(6), 3, 3, 32003))
    # all graphs on up to 5 labelled vertices, up to isomorphism by brute canonical form
    seen = set(); count = 0; allbad = {}
    for N in range(2, 6):
        pairs = list(itertools.combinations(range(N), 2))
        for mask in range(1 << len(pairs)):
            E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
            can = min(tuple(sorted(tuple(sorted((perm[a], perm[b]))) for a, b in E))
                      for perm in itertools.permutations(range(N)))
            if (N, can) in seen:
                continue
            seen.add((N, can)); count += 1
            bad = compare(f"G{count}", N, E, 3 if N == 5 else 4, P)
            if bad:
                allbad[(N, can)] = bad
    print("graphs tested:", count, "graphs with mismatches:", list(allbad))
    compare("C6", 6, graph_cycle(6), 3, P)
    compare("complement C6", 6, complement(6, graph_cycle(6)), 3, P)
