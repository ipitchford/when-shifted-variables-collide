# AI index

Machine-readable summary for automated readers. Human readers should start with README.md.

- Title: Collision ideals: proper partitions, the rank loci of polynomial multiplication, and sharp degrees for simplex moments
- Author: Anonymous. Version 0.1.0-candidate. Licence: text CC0-1.0, original code MIT (see LICENSE.md).
- Status: AI-assisted, internally checked, not peer reviewed. Lean-checked: only `rising_low`, `alternating_low`, `falling_top`, `numerical_first_failure` in code/formal/Alternant.lean.
- Field: commutative algebra; graph theory; numerical analysis (moment problems).

## Claims

| Id | Statement (short) | Where | Status | Checks |
|---|---|---|---|---|
| A1 | Chordal G: L_s(G) = I_{s+1}(V), monic Gröbner basis over Z, free quotient | Thm 2.1 | proved | [checks/momentcheck.py](code/checks/momentcheck.py) |
| A2 | Chordal G: K_r(Q_G) = L_{N-r-1}(G) ∩ A over any base ring | Thm 3.1 | proved | [checks/indep_partition.py](code/checks/indep_partition.py) |
| A3 | Induced even cycle of length ≥ 6 forces nilpotents in A/(L_s ∩ A) | Thm 4.2 | proved | [checks/partitioncheck.py](code/checks/partitioncheck.py), [checks/c6check.py](code/checks/c6check.py) |
| A4 | Weakly chordal G: identities hold with Cohen-Macaulay quotients; this characterises weakly chordal graphs | Thm 4.4, Thm 4.8 | proved | [checks/weakcheck.py](code/checks/weakcheck.py) |
| A5 | Set-theoretic identities hold exactly for perfect graphs | Cor 4.5 | proved | - |
| A6 | Complements of C6, C8 (char 0, 2, 3): identities hold, quotient not Cohen-Macaulay | Prop 4.9 | computer-assisted proof | [ext/antihole_gens.m2](code/ext/antihole_gens.m2), [ext/antihole_identities.py](code/ext/antihole_identities.py), [ext/antihole8.py](code/ext/antihole8.py), [ext/antihole8Q.py](code/ext/antihole8Q.py) |
| A7 | On ≤ 6 vertices the identities hold exactly without induced cycles of length ≥ 5 | Cor 4.10 | proved | [ext/identities_scan.py](code/ext/identities_scan.py) (evidence, degrees ≤ 3) |
| A8 | Rank loci of multiplication: (s+1)-minors = remainder minor ideal, flat over Z, reduced CM fibres | Thm 5.1 | proved | [checks/coeffcheck.py](code/checks/coeffcheck.py), [checks/indep_thm51.m2](code/checks/indep_thm51.m2) |
| A9 | Multiplicity 4m-1 at (t^m,t^m,t^m), 4m when char divides m (m ≥ 2) | Thm 5.6, Cor 5.8 | proved | [checks/indep_mult.py](code/checks/indep_mult.py), [checks/jumpcheck.py](code/checks/jumpcheck.py) |
| A10 | Conductor exponent |A△B|-1; seminormality criterion | Thm 6.1, Cor 6.2 | proved | - |
| A11 | Nested divisors: conductor exponents 0 (disjoint) or cc(A△B)-1 | Thm 7.1 | proved under stated hypotheses | - |
| A12 | Simplex moments: rank increments by balanced column heights | Thm 9.2 | proved | [checks/indep_moments.py](code/checks/indep_moments.py) |
| A13 | Least degree n + min(d, floor((1+sqrt(1+8n))/2)) | Thm 10.1, Cor 10.2 | proved | [checks/indep_moments.py](code/checks/indep_moments.py), [checks/witnesses.py](code/checks/witnesses.py) |
| A14 | Tetrahedral completion spaces | Cor 10.3 | proved | [checks/momentcheck.py](code/checks/momentcheck.py) |
| Q1 | Which graphs satisfy the identities in general | Question 12.1 | open | - |

Remarks 5.2, 5.3, 5.9, 6.3, 7.2, 7.3, 9.3 are labelled sketches and are not claimed.

## Files

- [manuscript.pdf](manuscript.pdf)
- [manuscript.tex](manuscript.tex)
- [README.md](README.md)
- [REVIEW.md](REVIEW.md)
- [VERIFICATION.md](VERIFICATION.md)
- [LICENSE.md](LICENSE.md)
- [code/run_all.py](code/run_all.py)
- [code/outputs/](code/outputs/)

## Reproduce

`cd code && python3 -B run_all.py --cas` ends with `ALL CHECKS REPRODUCED`.
