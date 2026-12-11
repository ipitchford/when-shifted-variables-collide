# Collision ideals: proper partitions, the rank loci of polynomial multiplication, and sharp degrees for simplex moments

Author: Anonymous. Version 0.1.0-candidate. AI-assisted, internally checked, not peer reviewed.

DOI [10.5281/zenodo.25091886](https://doi.org/10.5281/zenodo.25091886) (all versions: [10.5281/zenodo.25091885](https://doi.org/10.5281/zenodo.25091885)).

## What the paper does

Shift every variable of a polynomial by the same amount and keep the top coefficient. The resulting ideals (Green's partial elimination ideals) vanish wherever the variables collide in patterns fixed by a graph. The paper finds when these ideals are exactly the ideals of proper set partitions of the graph, and uses the answer twice.

- Graphs (Sections 2-4). For chordal graphs the partition ideals are determinantal, with a monic Gröbner basis over the integers, and they coincide with the coefficient ideals over every base ring. For weakly chordal graphs they coincide and the quotients are Cohen-Macaulay; Cohen-Macaulayness of the expected dimension characterises weakly chordal graphs. Every induced even cycle of length at least six forces nilpotents. Over fields of characteristic 0, 2 and 3, the complements of the six- and eight-cycles satisfy all the identities without being Cohen-Macaulay (computer-assisted, Proposition 4.9), so the identities alone define a larger class; on at most six vertices that class is exactly the graphs with no induced cycle of length at least five.
- Polynomial multiplication (Sections 5-7). The loci where the differential of (F_1,...,F_k) -> F_1...F_k drops rank are reduced Cohen-Macaulay determinantal schemes, flat over Z. The paper computes their normalisation, tangent spaces, a sharp multiplicity bound and the conductor (exponent |A△B|-1 along the collision of rows with supports A and B). At three copies of t^m the multiplicity is 4m-1, or 4m in characteristics dividing m (m ≥ 2).
- Simplex moments (Sections 8-11). For moment data on the faces of a d-simplex the paper gives every rank increment and the least polynomial degree that reproduces the data. For facet moments of degree n and cell moments of degree n-1 it is n + min(d, floor((1+sqrt(1+8n))/2)). This proves Conjecture 5.6 and refutes Conjecture 6.4 (for d ≥ 4, n ≥ 6) of the earlier Evidence Press release on tetrahedral Stokes elements (DOI 10.5281/zenodo.23565002).

Section 1 has plain-language statements, a claims table, a notation table, a dependency map and a novelty map. Appendix A lists the checks and the exact formal scope.

## Package contents

| Path | Content |
|---|---|
| manuscript.pdf, manuscript.tex | The paper (pdfLaTeX; the bibliography is inside the source) |
| code/run_all.py | Runs every check and byte-compares with code/outputs/ |
| code/checks/ | Finite checks of Sections 2-11 (momentcheck, partitioncheck, c6check, weakcheck, nestedcheck, coeffcheck, jumpcheck, witnesses with twincheck, and the separately written indep_partition, indep_moments, indep_mult, indep_thm51.m2) |
| code/ext/ | Checks for Proposition 4.9 and Corollary 4.10 (identities_scan, antihole_gens.m2, antihole_identities, antihole8, antihole8Q) |
| code/formal/ | Alternant.lean with lakefile.toml, lake-manifest.json, lean-toolchain; Apache-2.0 licence for the pinned project files derived from the formal companion of an earlier release |
| code/outputs/ | Recorded output of every program. witnesses.py is shared with the companion paper on domination and matchings, so examples.json also contains that paper's three regular graphs |
| code/requirements.txt | Python packages |
| REVIEW.md | Review findings and how each was handled |
| VERIFICATION.md | What was checked, how, and what was not |
| AI_INDEX.md | Machine-readable index of claims and files |
| LICENSE.md, licences/ | Licences |
| SHA256SUMS | Hashes of every other file |

## Reproducing the checks

```
cd code
python3 -B run_all.py            # core checks: numpy and python-flint
python3 -B run_all.py --cas      # also Singular and Macaulay2
```
Each prints one line per program and ends with `ALL CHECKS REPRODUCED`. The reference run used Python 3.14.7, numpy 2.4.2, python-flint 0.9.0, sympy 1.14.0, Singular 4.4.1, Macaulay2 1.26.06 on macOS (arm64), one thread. For the Lean file: in code/formal run `lake exe cache get` and then `python3 -B ../run_all.py --lean` (Lean 4.32.1, Mathlib commit 520045ab).

Rebuild the paper with `latexmk -norc -pdf -no-shell-escape -halt-on-error manuscript.tex`.

## Status and limits

All theorems have written proofs except Proposition 4.9, whose finite steps are exact computations. The computer checks confirm finite instances and do not replace the proofs. Lean checks only the alternating-sum lemmas listed in Appendix A. Remarks marked "sketch" are not claimed as results. Question 12.1 (which graphs satisfy the identities) is open.

## Licences

Text, figures and outputs: CC0-1.0. Original code: MIT. code/formal/lakefile.toml and lake-manifest.json are adapted from an Apache-2.0 project; its licence is in code/formal/LICENSE-Apache-2.0. The R7 rows in code/checks/twincheck.py come from Andrew Butz's census (MIT, licences/Butz-MIT.txt). See LICENSE.md.
