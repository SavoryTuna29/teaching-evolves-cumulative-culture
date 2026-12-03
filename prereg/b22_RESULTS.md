# Batch 22 results (scored 2026-12-03 07:31:50 PIT clock): high-cost teaching is bistable in a cumulative world

## Gates
- **Hashes:** all OK.
- **Runs:** 300 of 300 on msi.
- **Manipulation gate:** PASSED, strict (CUM / IMIT / TEACH / T_FIXED / K_T per arm; 0 identical pairs on 3
  contrasts).

## Confirmatory
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| **P-1** | K60 cumulative bimodal: MID ≤ 0.10 and 0.10 ≤ HIGH ≤ 0.60 | LOW 0.55, MID 0.02, HIGH 0.43 [Wilson 0.34, 0.53] | **HIT** |
| **P-2** | HIGH share, K60 cumulative − non-cumulative > 0 | +0.43 [+0.34, +0.53] (non-cumulative: 0/100 high) | **HIT** |

Teaching gene t (generations 250–299), seeds per 0.1-wide bin from 0 to 1:
- K60 cumulative (100): 51, 2, 2, 1, 1, 0, 1, 1, 29, 12
- K60 non-cumulative (100): 100, 0, 0, 0, 0, 0, 0, 0, 0, 0
- K45 cumulative (50): 4, 1, 1, 0, 1, 0, 0, 2, 27, 14
- K75 cumulative (50): 43, 1, 1, 0, 0, 0, 0, 0, 4, 1

## Exploratory (P-3)
The HIGH share falls with cost: 0.86 [0.74, 0.93] at K_T 45, 0.43 [0.34, 0.53] at 60, 0.10 [0.04, 0.21] at 75.

## Reading
- Above a cost threshold, populations in the cumulative world end in one of two states: almost no teaching
  (t ≈ 0.07), or teaching nearly always (t ≈ 0.85–0.95). Almost none end in between.
- The chance of reaching the teaching state falls steeply with cost.
- In the non-cumulative world teaching never evolves at this cost.
- This fits the registered positive-feedback mechanism: teaching sustains a long transmissible chain, which keeps
  teaching worth its cost. The mechanism itself was not tested directly; a trajectory analysis (time to
  take-off, chain length at take-off) would be the next exploratory step.
- **Together with batch 20:** teaching evolves more readily, and only, when culture is cumulative, and at high cost
  it is bistable. Paper 10 (candidate) material.

## Exploratory trajectory analysis (after scoring, not pre-registered; b22_trajectory.py; 2026-12-03 07:32:29)
K_T 60, cumulative, 100 seeds:
- **HIGH (43) and LOW (55) are indistinguishable early.** Over generations 0–20, mean t is 0.078 vs 0.079, max t
  0.104 vs 0.105, and mean score 32.4 vs 32.3.
- **Take-off** (first generation with t > 0.5) in HIGH seeds is widely spread: median generation 131, 10–90% range
  46–241.
- The score just before take-off is about 56, against about 32 early: the chain had already lengthened by
  imitation and drift.
- 3 LOW seeds crossed t 0.5 and fell back.
- **Reading (hypothesis):** the pattern fits STOCHASTIC ESCAPE from a no-teaching attractor, not early
  predetermination. Drift in t together with a lengthening chain occasionally crosses a threshold, after which
  positive feedback takes teaching to fixation.
- **Important caveat for the paper:** the 43% HIGH share is then a time-limited escape probability (within 300
  generations), not a stable mixture. With longer runs it could rise, if LOW is not absorbing.
- **A registered follow-up could test** escape probability against run length (e.g. 300 vs 600 vs 1000
  generations) and against population size.

## Erratum (2026-12-03, after paper 10 red-team review 1)
- **Wrong:** "3 LOW seeds crossed t 0.5 and fell back."
  - Those 3 seeds first crossed 0.5 at generations 290, 291 and 298, inside the 250–299 readout window. They are
    late take-offs whose window mean was still below 0.3, not fall-backs.
  - The 2 MID seeds are take-offs at generations 279 and 280.
- **Correct statement:** of the 48 seeds that crossed 0.5, one later dipped below it (minimum 0.48). None returned
  to LOW.
- This sentence was the stated basis of the batch 24 prereg, which is frozen and unchanged. Batch 24's registered
  test did not depend on it.
- **Wrong (b22 prereg basis):** "Only 2 of 20 were between 0.3 and 0.6." Batch 20 cumulative K_T 60 had 0 seeds in
  0.3–0.6 (5 HIGH, 15 LOW).
- Numbers: paper 10 repo, analysis/p10_rt1.py (R.crossers.b22, R.b20.K60.bands).
