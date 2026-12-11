# Replay receipt (release 0.1.0-candidate)

Fresh copy of the frozen candidate, core checks run from `code/` on 2026-12-11T13:20:23Z (ended 2026-12-11T13:28:35Z):

    python -B run_all.py

- Interpreter: CPython 3.12.11 (via uv), numpy 2.4.2 python-flint 0.9.0 sympy 1.14.0; one thread (OMP/BLAS threads 1); macOS (arm64).
- Result: exit 0, ends `ALL CHECKS REPRODUCED`; all 14 core programs reproduced their recorded outputs byte for byte. The package files were unchanged by the run.
- Negative control: with one digit changed in each of `code/outputs/examples.json` and `code/outputs/moments.json` (in a disposable copy), the comparison in `run_all.py` reported both as `DIFFERENT`, while the unaltered output compared `identical`.
- Not rerun at release: `--cas` (Singular and Macaulay2; run by the lead for the reference run in VERIFICATION.md, not run in CI) and `--lean` (Lean 4.32.1 with the pinned Mathlib; rechecked by the lead on 11 December 2026, see VERIFICATION.md).
- After the replay only the DOI line in manuscript.tex, the rebuilt manuscript.pdf, the DOI line in README.md, one sentence in VERIFICATION.md (CI scope), SHA256SUMS and these release records changed; no code or recorded output changed.
- GitHub CI (Linux, CPython 3.12) runs `sha256sum -c SHA256SUMS` and the core `python -B run_all.py` on every push.
