"""Extension probe: which graphs on 6 vertices satisfy the coefficient identities
K_r = L_{N-r-1} cap A in low degrees (k <= 3, all r), over F_2 and F_32003?
Classifies each failing graph by holes / antiholes. Evidence only, not proof."""
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/checks')
from indep_partition import dim_K, dim_L_cap_A

def induced_cycles(N, E):
    adj = {i: set() for i in range(N)}
    for a, b in E: adj[a].add(b); adj[b].add(a)
    found = set()
    for k in range(4, N + 1):
        for S in itertools.combinations(range(N), k):
            if all(len(adj[v] & set(S)) == 2 for v in S):
                # connected 2-regular induced => cycle
                seen, st = {S[0]}, [S[0]]
                while st:
                    v = st.pop()
                    for u in adj[v] & set(S):
                        if u not in seen: seen.add(u); st.append(u)
                if len(seen) == k: found.add(k)
    return found

def comp(N, E):
    s = {tuple(sorted(e)) for e in E}
    return [e for e in itertools.combinations(range(N), 2) if e not in s]

N = 6
pairs = list(itertools.combinations(range(N), 2))
seen = set(); rows = []
for mask in range(1 << len(pairs)):
    E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
    can = min(tuple(sorted(tuple(sorted((pm[a], pm[b]))) for a, b in E)) for pm in itertools.permutations(range(N)))
    if can in seen: continue
    seen.add(can)
    holes = {k for k in induced_cycles(N, E) if k >= 5}
    anti = {k for k in induced_cycles(N, comp(N, E)) if k >= 5}
    bad = []
    for p in (2, 32003):
        for r in range(N):
            for k in range(4):
                a, b = dim_K(N, E, r, k, p), dim_L_cap_A(N, E, N - r - 1, k, p)
                if a != b: bad.append((p, r, k, a, b))
    wc = not holes and not anti
    rows.append((can, holes, anti, bad))
    if bad or not wc:
        print(f"E={list(can)} holes>=5={sorted(holes)} antiholes>=5={sorted(anti)} weakly_chordal={wc} mismatches={bad}", flush=True)
print("graphs:", len(rows), "weakly chordal:", sum(1 for r in rows if not r[1] and not r[2]),
      "with mismatches:", sum(1 for r in rows if r[3]))
