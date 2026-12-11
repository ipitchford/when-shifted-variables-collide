"""Independent check (lead's own code; Singular for standard bases).

Local Hilbert-Samuel multiplicity of the rank scheme X_s of multiplication of
three monic polynomials F_i = t^m + a_{i,m-1} t^{m-1} + ... + a_{i,0} at the point
a = 0 (all F_i = t^m), with s = m + 1. Ideals:
  C: (s+1)-minors of the simultaneous remainder matrix C_{s+1}
     (rows: coefficients of t^c mod F_i; columns c = 0..s);
  J: (s+1)-minors of the coefficient Jacobian of the product (only for m = 2).
Claim (Corollary in Section 5): 4m - 1, or 4m when char divides m.
Multiplicity = mult(std(I)) in a ring with local ordering ds.
"""
import itertools, subprocess, sys, sympy as sp

def build(m, which):
    k, s = 3, m + 1
    t = sp.Symbol('t')
    A = [[sp.Symbol(f"a{i}_{j}") for j in range(m)] for i in range(k)]
    F = [t**m + sum(A[i][j] * t**j for j in range(m)) for i in range(k)]
    if which == "C":
        rows = []
        for i in range(k):
            for deg in range(m):
                rows.append([sp.Poly(sp.rem(t**c, F[i], t), t).coeff_monomial(t**deg) for c in range(s + 1)])
        M = sp.Matrix(rows)
    else:
        P = sp.expand(F[0] * F[1] * F[2])
        coeffs = [sp.Poly(P, t).coeff_monomial(t**d) for d in range(3 * m)]
        vars_ = [a for row in A for a in row]
        M = sp.Matrix([[sp.diff(c, v) for v in vars_] for c in coeffs])
    size = s + 1
    minors = set()
    for R in itertools.combinations(range(M.rows), size):
        for Cc in itertools.combinations(range(M.cols), size):
            d = sp.expand(M.extract(list(R), list(Cc)).det(method='berkowitz'))
            if d != 0:
                minors.add(str(d).replace('**', '^'))
    vars_ = ",".join(str(a) for row in A for a in row)
    return vars_, sorted(minors)

def mult(char, vars_, gens):
    scr = f"ring R = ({char}),({vars_}),ds;\nideal I = " + ",\n".join(gens) + ";\nideal S = std(I);\nprint(dim(S));\nprint(mult(S));\nquit;\n"
    out = subprocess.run(["Singular", "-q"], input=scr, capture_output=True, text=True, timeout=3000).stdout.split()
    return int(out[0]), int(out[1])

if __name__ == "__main__":
    for m, which, chars in [(2, "C", [0, 2, 3]), (2, "J", [0, 2, 3]), (3, "C", [0, 3, 2, 5]), (4, "C", [0, 2, 3])]:
        vars_, gens = build(m, which)
        for ch in chars:
            d, e = mult(ch, vars_, gens)
            exp = 4 * m if (ch and m % ch == 0) else 4 * m - 1
            print(f"m={m} matrix={which} char={ch} local dim={d} multiplicity={e} expected={exp} {'OK' if e == exp and d == m + 1 else 'MISMATCH'}", flush=True)
