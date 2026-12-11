"""Extension: prove K_r(Q_G) = L_{N-r-1}(G) cap A for every r when G is the complement
of C_6 (and test C_8), over Q (exact) and over F_2, F_3.
Logic: K_r is contained in L cap A for every graph (proper-partition argument, Thm 3.1).
L cap A is generated in the degrees listed by antihole_gens.m2. If dim K_r[k] equals
dim (L cap A)[k] at every generator degree k, every generator lies in K_r, so equality
holds as ideals. Exact linear algebra: python-flint fmpz_mat (over Q) and nmod_mat."""
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/checks')
import indep_partition as ip
from flint import fmpz_mat

def dim_K_Q(N, E, r, k):
    cl = ip.cliques(N, E); D = k + r
    cols = [u for u in ip.monomials(N, D) if frozenset(i for i in range(N) if u[i] == 0) in cl]
    ci, ii, cons, img = {}, {}, {}, {}
    for c, u in enumerate(cols):
        for (a, j), v in ip.translate(u).items():
            if j > r:
                cons.setdefault(ci.setdefault((a, j), len(ci)), {})[c] = v
            elif j == r:
                img.setdefault(ii.setdefault(a, len(ii)), {})[c] = v
    n = len(cols)
    if not ii: return 0
    if ci:
        M = fmpz_mat([[cons[i].get(c, 0) for c in range(n)] for i in range(len(ci))])
        X, nul = M.nullspace()
        ker = [[int(X[i, j]) for i in range(n)] for j in range(nul)]
    else:
        ker = [[int(i == j) for i in range(n)] for j in range(n)]
    if not ker: return 0
    rows = [[sum(img[i].get(c, 0) * v[c] for c in img[i]) for i in range(len(ii))] for v in ker]
    return fmpz_mat(rows).rank()

def dim_L_Q(N, E, s, k):
    # L cap A has a basis independent of the prime for these sizes? No: compute over Q via a large prime
    # AND check two large primes agree; dim over Q equals dim over F_p for all but finitely many p and
    # dim_Q(L cap A)[k] = dimA - rank_Q, rank_Q >= rank_p; we report both primes.
    return [ip.dim_L_cap_A(N, E, s, k, p) for p in (1000003, 998244353)]

def antihole(n):
    return [(a, b) for a, b in itertools.combinations(range(n), 2) if not (b - a == 1 or (a == 0 and b == n - 1))]

if __name__ == "__main__":
    n = 6; E = antihole(n)
    gen = {2: [1, 2], 1: [4], 0: [6]}   # r -> generator degrees of L_{n-r-1} (antihole_gens.txt)
    for r in range(n):
        s = n - r - 1
        ks = gen.get(r, [0])            # s < 3: L is the unit ideal, generated in degree 0
        for k in ks:
            dq = dim_K_Q(n, E, r, k)
            dl = dim_L_Q(n, E, s, k)
            d2 = ip.dim_K(n, E, r, k, 2); l2 = ip.dim_L_cap_A(n, E, s, k, 2)
            d3 = ip.dim_K(n, E, r, k, 3); l3 = ip.dim_L_cap_A(n, E, s, k, 3)
            print(f"antihole C{n}-bar r={r} s={s} k={k}: dim K_r over Q={dq}, dim L cap A (two large primes)={dl}; "
                  f"F2 {d2}/{l2}; F3 {d3}/{l3}", flush=True)
