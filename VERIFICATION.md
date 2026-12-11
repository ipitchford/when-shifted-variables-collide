# Verification record

Status: AI-assisted, internally checked, not peer reviewed. Every theorem has a written proof in manuscript.pdf, except that Steps 2 and 3 of Proposition 4.9 are exact finite computations. The checks below confirm finite instances with exact arithmetic (integers, rationals, finite fields); none uses floating point. Lean checks only the alternating-sum lemmas listed at the end.

## How to reproduce

In `code/`: `python3 -B run_all.py --cas` (about 9 minutes on one thread; peak memory about 3 GB, from `antihole8Q.py`). It reruns every program and byte-compares its output with `code/outputs/`. Without `--cas` it skips the Singular and Macaulay2 programs. GitHub CI (Linux) runs the core checks only; the `--cas` mode needs Singular and Macaulay2 and is not run in CI. It was run by the lead for the reference run below. Reference run: macOS arm64, Python 3.14.7, numpy 2.4.2, python-flint 0.9.0, sympy 1.14.0, Singular 4.4.1, Macaulay2 1.26.06; all outputs identical.

## Claim-by-claim

| Claim (manuscript numbering) | Check | Scope and limit |
|---|---|---|
| Theorem 2.1 (chordal: determinantal, monic Gröbner basis) | `momentcheck.py`: divided-difference minors against independently built moment ranks over F_65521, 100 graph/degree cases | Dimensions only; the initial-ideal proof and integrality are written arguments. |
| Theorem 3.1 (coefficient ideal = partition ideal, chordal) | `indep_partition.py` (written separately): dim K_r(Q_G)_k against dim (L cap A)_k for all graphs on 2-5 vertices, primes 2, 3, 32003 | Mismatches occur only for C5 and C6, as Theorem 4.2 and Corollary 4.5 predict. |
| Lemma 4.1, Theorem 4.2 (even holes, nonradical) | `partitioncheck.py` (bipartite 3+3 graphs, characteristics 2, 3, 101: only C6 deficient, 10 against 11 at r = 2, k = 3); `c6check.py` (the integer obstruction for cycles of length 6 to 16) | The general statement is proved. |
| Corollary 4.7 (bipartite) | `nestedcheck.py`: bipartite graphs on 3+3 vertices over F2 (512 labelled, 36 representatives); one strict layer, at the six-cycle | Finite instance check. |
| Theorem 4.4 (weakly chordal) | `weakcheck.py`: all weakly chordal graphs on 2-6 vertices over F2 | Finite ranks cannot certify depth; Cohen-Macaulayness is proved. |
| Proposition 4.9 (antiholes, computer-assisted) | `antihole_gens.m2` (generator degrees over Q, F2, F3); `antihole_identities.py`, `antihole8.py`, `antihole8Q.py` (dimensions over Q, F2, F3, and modulo 1000003 and 998244353) | The proof combines these finite computations with the written Steps 1 and 4. |
| Corollary 4.10 | Proved from Theorems 4.2, 4.4, Corollary 4.5 and Proposition 4.9. `identities_scan.py` adds evidence: degrees k ≤ 3, every r, all 156 graphs on six vertices, primes 2 and 32003 | The scan is not used in the proof. |
| Theorem 5.1 (rank loci of multiplication) | `coeffcheck.py`: 25,544 monic tuples over F2, F3, F5, rank of the differential against lcm degree; `indep_thm51.m2` (written separately): minors of J and C_{s+1} generate the same ideal, codimension N - s, radical, over Q, F2, F3 for small degree lists | Small cases only. |
| Theorem 5.6, Corollary 5.8 (multiplicity 4m-1, or 4m) | `indep_mult.py`: Hilbert-Samuel multiplicities computed directly in Singular at (t^m, t^m, t^m), m = 2, 3, 4, characteristics 0, 2, 3, 5; `jumpcheck.py`: slice lengths | m ≤ 4 only. |
| Theorem 6.1, Corollary 6.2, Theorem 7.1 | Written proofs only | No computation. |
| Theorems 9.2, 10.1, Corollaries 10.2, 10.3 | `indep_moments.py` (written separately): exact rational ranks of the moment map for N ≤ 5 and further cases, increments against the insertion rule and least degree against the formula; `momentcheck.py`: tetrahedral enrichment n = 3..9; `witnesses.py`: the 120 signed terms of the d = 4, n = 6 obstruction | For d = 4, n = 6: rank 545 of 546 at degree 9, full at degree 10. |

## Independent replay and audit during revision

The original programs were replayed in a clean copy (all outputs identical). Programs marked "written separately" were written for this revision without reusing the original code. The proofs were audited adversarially by a second AI system in two rounds (the second on all new and rewritten text, including Proposition 4.9, which it recomputed independently over Q, F2 and F3); objections and their resolution are in REVIEW.md.

## Formal verification

`code/formal/Alternant.lean` is checked by Lean 4.32.1 against Mathlib commit 520045ab14e26149ee970e2e617ca04b09bde5d6 (the pinned manifest is included). It proves `rising_low` (the alternating sum over permutations of {0,...,m-1} of products of rising factorials vanishes when the exponent sum is below m(m-1)/2), the general lemma `alternating_low`, `falling_top` (at exponents b_j = j the falling-factorial version equals the product of factorials) and `numerical_first_failure` (288 for m = 5). Reported axioms: propext, Classical.choice, Quot.sound. During revision the file was rechecked from a fresh download of the pinned Mathlib build (11 Dec 2026, Lean 4.32.1): `lake env lean Alternant.lean` exited 0, printed the three statements and reported only these axioms for distinct_weight, rising_low, falling_top and numerical_first_failure. The same run also rechecked the earlier release's companion files (verify_release status PASS, 14 files; Port.lean of the companion paper, axiom propext only). The shipped lakefile.toml/lake-manifest.json pin the same Mathlib commit; that exact project directory was not rebuilt separately. Nothing else in the paper is formalised.

## Not done

No unaffiliated human check; no formalisation of any theorem beyond the lemmas above; no computation for Theorems 6.1 and 7.1.
