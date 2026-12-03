# Responses to red-team review 2 (draft 3 → draft 4)

The review is `redteam2_review.md`. No new runs were needed. New exploratory labels are R.b27.K60_bands,
R.b27.nc_K20 (median and means), R.corrected_high300, R.corrected_N100_median, R.b27_K60_binom_p and R.b28_fisher.

## MAJOR
- **M1: accepted.**
  - §3 now says the cumulative K_T 5 and K_T 20 cells barely moved, but cumulative K_T 60 rose from 0.29 to 0.61
    (13 HIGH / 1 MID / 6 LOW, against 5 / 0 / 15).
  - The two 1000-generation corrected-rule batches give 0.40 HIGH at 300, so block A is at least partly sampling
    (binomial p = 0.02).
  - The P-4 bullet gives the batch 27 bands.
  - The abstract labels 43/55/2 as the original rule and gives the corrected-rule shares.
  - §2 notes that the bug did not act only in the non-cumulative world.

## MINOR
- **m1: accepted.** `numbers.txt` is regenerated from a clean `git archive` export of the shipped tree.
- **m2: accepted.** §8 now gives the exact timing: 28b was begun at 08:38:59 and frozen at 08:39:13, and the first
  batch 28 job had finished at 08:39:11. It states that this cannot be verified, and the claim that "no output was
  seen" is withdrawn from the paper.
- **m3: accepted.**
  - The departure from the registered interpretation is stated, with the directional reading labelled post hoc.
  - P-2 is reported as "reversed in sign; Fisher exact p = 0.08".
  - Both corrected-rule N = 100 medians and the pooled 399.5 are given.
  - "Rules out" becomes "is inconsistent with", and the heading becomes "not specific to N = 100".
  - The Lande analogy is flagged.
- **m4: accepted.** The median paired difference (+0.01) and the rising non-cumulative mean (0.56 → 0.62) are in
  the abstract and §3.
- **m5: accepted.** The responses to review 1 are corrected, and the abstract's waiting times state N = 100.
- **m6: accepted.** All freeze commits and times are in §9 and `prereg/README.md`, and the README's host line is
  corrected.
- **m7: accepted.** §2 and the README state that `k3_sim.py` defaults to the buggy rule and that the intended model
  needs `--set STRICT_BUDGET=1`.
- **m8: noted.** The batch 22–26 caveat is kept. The reviewer's optional checks are not added, to keep the text
  short; they are in the review.

## NITS
- **n1:** the labels are fixed (U.reported.*, R.crossers.b24.*).
- **n2:** labels added for t ≈ 0.07–0.08, the seed values 0.20 and 0.22, both median-escape mentions, and 0.08 →
  0.2.
- **n3:** exact medians are used throughout.
- **n4:** "logs", not "byte for byte".
- **n5:** the two batch 27 prereg slips are noted in §7.
- **n6:** "(unpaired)" added.
- **n7:** the Lande analogy is flagged in §8.
