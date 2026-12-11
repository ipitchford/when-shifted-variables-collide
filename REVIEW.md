# Review and response

The source draft was reviewed by a simulated five-role panel (editor, methodology, domain, cross-disciplinary and devil's-advocate reviewers), re-derived line by line by the revising editor, replayed in a clean copy, checked with separately written programs, and audited adversarially by a second AI system in two rounds. This file records every substantive finding and what was done. It is not a peer review.

## Correctness

- No reviewer or audit found a counterexample to any theorem of the source draft. The first audit traced the proofs of Theorems 2.1, 3.1, 4.2, 4.4, 4.8, 5.1, 5.6, 6.1 and Sections 8-10, checking the even-cycle obstruction for cycles of length 6 to 20, the moment increments in 24 cases and multiplicities in characteristics 2, 3, 5 and 101.
- Corollary 5.8: the formula 4m-1 needs m ≥ 2 (m = 1 with three inputs gives 3). Stated.
- Theorem 10.1: the second sentence of the source ("also the least possible degree of any unisolvent space containing P_{n+1}") added nothing. Replaced by the informative statement that the space V of Theorem 9.2 attains the degree and maps bijectively onto the data.
- Second audit, on the revised text: (i) the informal Theorem D omitted the exception for disjoint indicators (exponent zero); corrected. (ii) The introduction attributed a Gröbner basis in coefficient coordinates to Theorem 5.1; the proof gives one only after adjoining ordered roots; corrected. (iii) Theorem B omitted the characteristic restriction of Proposition 4.9, and Theorem C the rank range max d_i ≤ s < N; restored. (iv) The six-vertex scan checks degrees up to three only; its description now says so and the corollary is proved from the theorems. (v) The plain-language summary overstated the classification; rewritten. (vi) Question 12.1 now fixes the field and asks about characteristic dependence.

## Scope of the sketched extensions

The source asserted several extensions with sketched arguments: smooth curves in place of the affine line (Section 5), rooted trees and the hypotheses of the double nested Hilbert scheme results (Section 7), an integral version of the Specht-ideal calculation (Section 9), monotonicity of multiplicity in positive characteristic, binary forms, and a conductor formula before symmetrisation. Sections 5-7 are now stated for the affine line, and each extension is a remark labelled "sketch" with the missing step named. The audit confirmed that no theorem relies on these remarks.

## Framing of Section 4

The review asked whether the ideal identities alone, without Cohen-Macaulayness, characterise weakly chordal graphs. New Proposition 4.9 shows they do not: over the rationals and fields of characteristic two and three, the complements of the six- and eight-cycles satisfy every identity but are not Cohen-Macaulay. The computer-assisted steps were recomputed independently by the second audit. Corollary 4.10 gives the class exactly on at most six vertices; necessity of "no induced cycle of length at least five and no odd antihole" is proved in general; sufficiency is Question 12.1. Proposition 4.6 (joins) is now explained as informative beyond weakly chordal graphs. Section 4 is retitled and reordered (zero sets, even holes, lifting lemma, weakly chordal theorem, set-theoretic boundary and joins, bipartite case, characterisation, antiholes).

## Exposition

Added: plain-language summary, statements A-E, a running example (two disjoint edges) carried through Sections 2, 3 and 11, a claims table, a notation table, a dependency figure, a novelty table, section signposts, labelled proof steps in Theorems 4.4, 4.8, 5.6, 6.1 and Lemma 9.1, and a verification appendix. Overloaded symbols were renamed (simplex Σ, Hilbert series H_s, least Specht degree β_ℓ, multiplicity bound κ, poset P, parameter ideal q, component count cc, maximiser t_*, divided difference d_C). The coefficient ideals are identified with Green's partial elimination ideals. "Hamming distance" became symmetric difference. The convention L_s = 0 for s > N is confined to the Hilbert-series recursion. The two-pair lemma says "three edges". The inclusion L_s(H) ⊆ L_{s-1}(H) used in the recursion (1) is now proved where used. The reduction step in Proposition 5.7 cites Northcott and Rees. Section 8 says which faces carry data (vertices only when ℓ = N-1; never the empty face).

## Literature and attribution

Added, with bibliographic data checked against publisher or Crossref records: Green; Kurmann (2011, 2012); Chipalkatti (2003, 2004); Fehér-Némethi-Rimányi; Lee-Sturmfels; Li-Li; Lovász; von zur Gathen-Lücking; El Kahoui; Hayward (1985); Hayward-Hoàng-Maffray (1989) and erratum (1990); Spinrad-Sritharan; Fortin-Soulié; Crouzeix-Falk; Baran-Stoyan; Ciarlet-Dunkl-Sauter; Northcott-Rees; the published version of Bohne-Ciarlet-Sauter. The two-pair theorem is attributed to Hayward, Hoàng and Maffray. The conjectures settled in Section 10 are identified as those of an earlier Evidence Press release, an unrefereed candidate from the same publisher, and distinguished from the question of Balazi et al. A novelty table lists, for each main result, the closest prior statement and what is new.

## Suggestions declined or deferred

- Splitting the paper in two: declined; a dependency figure shows which sections can be read independently.
- A conditioning table for the moment map on V: not attempted; posed as Question 12.4. The results are exact rank statements.
- Relating the Hilbert numerator statistic to known graph polynomials, and a fuller dictionary between multiplication and moments: not attempted.
- Full proofs of the sketched extensions: left as remarks, as above.

## Verification upgrades

Direct Hilbert-Samuel multiplicities (Singular) were added beside the original slice lengths; an independent rational-rank program for the moment theorems, an independent partition-ideal program, a Macaulay2 check of Theorem 5.1 in small cases, and the antihole programs. See VERIFICATION.md.
