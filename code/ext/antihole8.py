"""Extension: K_r = L cap A for the complement of C_8 over F_2 and F_3 (exact, at every
generator degree of L over that field; generator degrees from antihole_gens.txt)."""
import sys, itertools, time
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/checks')
import indep_partition as ip
from antihole_identities import antihole
n = 8; E = antihole(n)
gen = {3: [1, 2], 2: [4], 1: [6], 0: [8]}
for p in (3, 2):
    for r in range(n):
        s = n - r - 1
        for k in gen.get(r, [0]):
            t = time.time()
            a = ip.dim_K(n, E, r, k, p); b = ip.dim_L_cap_A(n, E, s, k, p)
            print(f"C8-bar F_{p} r={r} s={s} k={k}: dim K_r={a} dim L cap A={b} {'EQUAL' if a == b else 'DIFFERENT'}", flush=True)
