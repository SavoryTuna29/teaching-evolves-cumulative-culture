# Responses to red-team review v2-2 (version 2 draft 2 → draft 3)

- **A1: accepted, with the reviewer's wording.**
  - §9c now says escape speed rises with the background across kernel CLASSES and that the background is not the
    only factor: N matters at a constant background, and J0125 is far faster than G025 at almost the same
    background.
  - The background is described as a mediator.
  - §9d(2) says it explains the Gaussian–mixture difference, and that neither factor alone accounts for all arms.
  - The abstract says "across kernel classes, though not across N".
- **B1:** the Limitations now name the unmatched background, the mean-only logging and the decisive follow-up.
- **B2:** §2 cites V.lowstate.* and says "SD 0.05 by default". §9c gives the window definition and the thin n at
  SD 0.10.
- **B3:** the purge/clip cause is labelled "plausible, not checked"; "at once" becomes "quickly".
- **B4:** "other N 100, SD 0.05 batches", with labels.
- **B5:** the box lists five errata notes and the V.* labels; §12 lists `analysis/p10_v2.py`.
- **Nits:**
  - "pre-clip" in the §9c heading.
  - 0.052–0.057 in the abstract.
  - "≈ expected share".
  - "4 generations".
  - The prereg header times are explained in Provenance.
  - The `reproduce_numbers.py` docstring is fixed.
  - §5 says "at the default SD" and "may depend on".
  - Labels are added for 21/30 vs 2/30 and 0.63 vs 0.17.
  - The remaining unlabelled numbers are arithmetic from the stated model (fecundity) or are covered by Y.arms.*.
