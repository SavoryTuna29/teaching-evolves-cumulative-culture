# Responses to red-team review 1 (draft 1 → draft 2)

The review is `redteam1_review.md`. Labels R.* come from `repro/analysis/p10_rt1.py`, added for this revision.

## MAJOR
- **M1 (budget rule): accepted; treated as a bug.**
  - Batch 27 was pre-registered and frozen (9dbc45a) before any scored corrected-rule run.
    `prereg/b27_addendum_channels.md` audits both social channels: teaching can never exceed the budget, so only
    imitation was affected.
  - **Result:** every verdict holds under the corrected rule (P-1, P-2, P-3 and P-5 HIT; P-4 miss as before). But
    the bug inflated the K_T 20 contrast: +0.28 [+0.13, +0.45] corrected vs +0.63 original. Non-cumulative K_T 20
    teaching rises from 0.28 to 0.62.
  - The paper now leads with the corrected numbers (abstract, §3, §7). §2 documents the original rule as a bug, and
    batches 22–26 are flagged as run under it.
  - The K_T 60 contrast holds under the corrected rule: 0.84 vs 0.00 HIGH at 1000 generations.
- **M2 (mechanism evidence): accepted.**
  - The aligned trajectories replace the 56-vs-32 comparison, which is withdrawn as evidence of a prior build-up.
  - The mechanism is rewritten (§5). After batch 28 it reads: a rise in t, more plausibly selection amplifying a
    rare lineage than pure drift, then positive feedback. It is flagged as untested.
- **M3 ("fell back"): accepted.**
  - Corrected in §4.
  - Errata appended to `prereg/b22_RESULTS.md` and `prereg/b24_RESULTS.md`.
  - The prereg bases are frozen, so their misstatements are noted in the paper, not edited.
- **M4 ("cheaper per step"): accepted.** The abstract now says imitation is less faithful and five times slower per
  step for the learner.
- **M5 (scope): accepted.**
  - Batches 28 and 28b (pre-registered) varied N from 50 to 200.
  - The predicted slowdown with N was REVERSED: escape is faster in larger populations (median waits 543, 341 and
    199 generations).
  - The cumulative vs non-cumulative contrast held at every N (§8). The drift account of escape is replaced by a
    selection-on-rare-lineages hypothesis, flagged as untested.
  - "In this model" is in the title, and the abstract's waiting times state N = 100.
  - "Absorbing" is replaced by "never lost within 1000 generations".
  - LOW is described as metastable; "not bistability" is removed.
  - The non-cumulative horizon asymmetry is removed by batch 26 (§6), which was pre-registered before this review
    arrived: 0/100 escapes in 1000 generations.

## MINOR
- **m1:** §3 gives batch 20's non-cumulative K_T 20 range (0.12–0.82), 2/20 seeds above 0.6, and the rising mean
  (0.25 → 0.28). The abstract now leads with batch 27.
- **m2:** 10/20 positive and median −0.002 are reported (§3).
- **m3:** the registered bands for batch 20 K_T 60 (5/15/0) are reported. The batch 22 prereg-basis erratum is in
  §4 and in the results note.
- **m4:** the hazard sequence is reported, with the lag described. The `b24_RESULTS.md` erratum is appended.
- **m5:** the IMIT_NC column is restored, and the plateau explanation now includes the per-step cost.
- **m6:**
  - The prereg `.md` files are added to the registered-hash check.
  - §9 states that the freeze commits are private, gives every freeze commit and time, and lists what can be
    verified.
- **m7:**
  - The early-indistinguishability test is called weak.
  - Take-off times are flagged as right-censored.
  - Clipping of t and the resulting background are described in §2.
- **m8:** Nakata & Takezawa are re-characterised in §1 and §10.

## NITS
- **n1:** `numbers.txt` is regenerated from a clean export of the shipped tree (see review 2, m1).
- **n2:**
  - Labels are fixed: B.modes.TEVO_K60.*, K.contrasts.P-3b, T.HIGH.score_early.
  - The pilot numbers are attributed to the prereg.
  - z = 1.01 (p = 0.31) is given.
- **n3:** the full Kirby, Cornish & Smith title is given.
- **n4:** the HIGH range of 0.68–0.91 is stated.
- **n5–n7:** no change needed.
