"""Independent check (lead's own code) of the simplex moment theorems.

Rows: for every face F (vertex set S, |S| >= N - ell) and every test monomial
prod_{i in S} lambda_i^{e_i} of total degree n - ell + j (j = N - |S| = codim),
the average over F (uniform probability) of v * test. Columns: barycentric
monomials of total degree exactly k (they span P_k on the simplex). Averages
use the Dirichlet formula: mean of prod lambda_i^{c_i} over the face with s
vertices = (s-1)! prod c_i! / (|c|+s-1)!, and 0 if c uses a vertex off S.
Exact rational rank with python-flint. Compare:
  * the least surjective degree with n - ell + T (Theorem) and, for ell=1,
    n + min(d, floor((1+sqrt(1+8n))/2));
  * the increments R_k - R_{k-1} with the insertion-rule count (eq. rankcount).
"""
import itertools
from fractions import Fraction
from math import factorial, isqrt
from flint import fmpq_mat, fmpq

def monomials(n, d):
    if n == 1:
        yield (d,); return
    for a in range(d + 1):
        for rest in monomials(n - 1, d - a):
            yield (a,) + rest

def face_mean(c, S):
    if any(c[i] for i in range(len(c)) if i not in S):
        return Fraction(0)
    s = len(S)
    num = factorial(s - 1)
    for i in S:
        num *= factorial(c[i])
    return Fraction(num, factorial(sum(c) + s - 1))

def rows_tests(N, ell, n):
    tests = []
    for j in range(ell + 1):
        deg = n - ell + j
        if deg < 0:
            continue
        for S in itertools.combinations(range(N), N - j):
            for e in monomials(len(S), deg):
                full = [0] * N
                for i, v in zip(S, e):
                    full[i] = v
                tests.append((set(S), tuple(full)))
    return tests

def rank_at(N, ell, n, k, tests):
    cols = list(monomials(N, k)) if k >= 0 else []
    if not cols:
        return 0
    M = fmpq_mat(len(tests), len(cols))
    for a, (S, e) in enumerate(tests):
        for b, c in enumerate(cols):
            f = face_mean(tuple(x + y for x, y in zip(e, c)), S)
            if f:
                M[a, b] = fmpq(f.numerator, f.denominator)
    return M.rank()

def insertion_partition(a):
    mu = []
    for ai in a:
        row = ai  # zero-based row index a_i
        while len(mu) <= row:
            mu.append(0)
        mu[row] += 1
        mu.sort(reverse=True)
    return [x for x in mu if x]

def count_increment(N, ell, n, k):
    D = n + N - ell
    r = D - k
    cnt = 0
    for a in monomials(N - 1, k):
        a = (0,) + a
        mu = insertion_partition(a)
        if sum(max(x - ell, 0) for x in mu) <= r:
            cnt += 1
    return cnt

def predicted_degree(N, ell, n):
    B = lambda t: sum(i // ell for i in range(t))
    T = max(t for t in range(ell, N + 1) if B(t) - t + ell <= n)
    return n - ell + T

if __name__ == "__main__":
    bad = []
    cases = [(N, ell, n) for N in range(2, 6) for ell in range(1, N) for n in range(0, 5)]
    cases += [(5, 1, 5), (5, 1, 6), (4, 1, 5), (4, 1, 6)]
    for (N, ell, n) in cases:
        tests = rows_tests(N, ell, n)
        R_prev, m_found, incs = 0, None, []
        D = n + N - ell
        for k in range(0, D + 1):
            R = rank_at(N, ell, n, k, tests)
            incs.append(R - R_prev)
            if m_found is None and R == len(tests):
                m_found = k
            if incs[-1] != count_increment(N, ell, n, k):
                bad.append(("increment", N, ell, n, k, incs[-1], count_increment(N, ell, n, k)))
            R_prev = R
        pred = predicted_degree(N, ell, n)
        ok = (m_found == pred)
        if ell == 1:
            d = N - 1
            closed = n + min(d, (1 + isqrt(1 + 8 * n)) // 2)
            ok = ok and closed == pred
        if not ok:
            bad.append(("degree", N, ell, n, m_found, pred))
        print(f"N={N} ell={ell} n={n} rows={len(tests)} least degree={m_found} predicted={pred} increments={incs}")
    print("mismatches:", bad)
