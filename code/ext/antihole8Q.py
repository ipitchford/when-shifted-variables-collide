"""Extension: K_r = L cap A for the complement of C_8 over Q (exact integer linear algebra
for K_r; L cap A dimension bounded above by its value mod two large primes)."""
import sys, time
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/checks')
import indep_partition as ip
from antihole_identities import antihole, dim_K_Q, dim_L_Q
n = 8; E = antihole(n)
gen = {3: [1, 2], 2: [4], 1: [6], 0: [8]}
for r in [3, 2, 1, 0]:
    for k in gen[r]:
        t = time.time()
        a = dim_K_Q(n, E, r, k); b = dim_L_Q(n, E, n - r - 1, k)
        print(f"C8-bar Q r={r} s={n-r-1} k={k}: dim K_r over Q={a}; dim L cap A mod two large primes={b}", flush=True)
