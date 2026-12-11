"""Reproduce every finite check of the paper and byte-compare with the recorded outputs.

Usage:  python3 -B run_all.py           core checks (needs numpy and python-flint)
        python3 -B run_all.py --cas     also the Singular and Macaulay2 checks (Singular, M2 on PATH; sympy)
        python3 -B run_all.py --lean    also formal/Alternant.lean (run 'lake exe cache get' in formal/ first)
        python3 -B run_all.py --all     everything
See README.md for timings and versions.
"""
from pathlib import Path
import hashlib, os, subprocess as sp, sys, time

root = Path(__file__).resolve().parent
env = dict(os.environ, PYTHONHASHSEED="0", PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
env.pop("PYTHONOPTIMIZE", None)
py = [sys.executable, "-B"]
core = [  # (folder, command tail, recorded stdout, what it checks)
    ("checks", ["momentcheck.py"], "moments.json", "Thms 2.1, 9.2, Cor 10.3 (minors vs moment ranks; insertion rule)"),
    ("checks", ["partitioncheck.py"], "partitions.txt", "Thm 4.2 (bipartite 3+3 graphs, three primes)"),
    ("checks", ["c6check.py"], "cycles.json", "Thm 4.2 (integer obstruction, cycles 6..16)"),
    ("checks", ["weakcheck.py"], "weak.json", "Thm 4.4 (weakly chordal graphs on 2..6 vertices)"),
    ("checks", ["nestedcheck.py"], "bipartite.json", "Cor 4.7 (binary elimination)"),
    ("checks", ["coeffcheck.py"], "rank.txt", "Thm 5.1 (point ranks, 25,544 tuples)"),
    ("checks", ["jumpcheck.py"], "slices.txt", "Cor 5.8 (slice lengths)"),
    ("checks", ["witnesses.py"], "examples.json", "Cor 10.2 (the 120 signed terms)"),
    ("checks", ["indep_partition.py"], "indep_partition.txt", "Thms 3.1, 4.2 (all graphs on 2..5 vertices; separate code)"),
    ("checks", ["indep_moments.py"], "indep_moments.txt", "Thms 9.2, 10.1, Cor 10.2 (exact rational ranks; separate code)"),
    ("ext", ["identities_scan.py"], "identities_scan.txt", "Cor 4.10 (all 156 graphs on six vertices)"),
    ("ext", ["antihole_identities.py"], "antihole_identities.txt", "Prop 4.9, complement of C6"),
    ("ext", ["antihole8.py"], "antihole8.txt", "Prop 4.9, complement of C8 over F2, F3"),
    ("ext", ["antihole8Q.py"], "antihole8Q.txt", "Prop 4.9, complement of C8 over Q"),
]
cas = [
    ("checks", ["indep_mult.py"], "indep_mult.txt", "Cor 5.8 (Hilbert-Samuel multiplicities, Singular)"),
    ("checks", ["M2", "--script", "indep_thm51.m2"], "indep_thm51.txt", "Thm 5.1 (ideal identity, codimension, radical; Macaulay2)"),
    ("ext", ["M2", "--script", "antihole_gens.m2"], "antihole_gens.txt", "Prop 4.9 (generator degrees; Macaulay2)"),
]

def run(folder, tail, target, what):
    cmd = tail if tail[0] == "M2" else py + tail
    t = time.monotonic()
    out = sp.run(cmd, check=True, stdout=sp.PIPE, env=env, cwd=root / folder).stdout
    ok = out == (root / "outputs" / target).read_bytes()
    print(f"{tail[-1]:24s} {'identical' if ok else 'DIFFERENT'} {time.monotonic() - t:7.1f}s  {what}", flush=True)
    return ok

args = set(sys.argv[1:])
jobs = core + (cas if args & {"--cas", "--all"} else [])
ok = all([run(*j) for j in jobs])
if args & {"--lean", "--all"}:
    t = time.monotonic()
    out = sp.run(["lake", "env", "lean", "Alternant.lean"], check=True, stdout=sp.PIPE, text=True, cwd=root / "formal").stdout
    want = "depends on axioms: [propext, Classical.choice, Quot.sound]"
    lean_ok = out.count(want) == out.count("depends on axioms") >= 3 and "sorry" not in out
    print(f"{'Alternant.lean':24s} {'checked' if lean_ok else 'FAILED'} {time.monotonic() - t:7.1f}s\n{out.strip()}")
    ok &= lean_ok
print("ALL CHECKS REPRODUCED" if ok else "SOME CHECK DIFFERED")
sys.exit(0 if ok else 1)
