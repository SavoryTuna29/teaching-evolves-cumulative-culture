# Batch 24 results (scored 2026-12-03 07:51:39 PIT clock): high-cost teaching takes off by STOCHASTIC ESCAPE into an absorbing state

## Gates
- **Hashes:** all OK.
- **Runs:** 100 of 100 seeds, 1000 generations, msi.
- **Manipulation gate:** PASSED.
- **Deviation D1** (b24_deviations.md): the frozen scorer crashed on the reported median before any output; the fix
  treats never-escaped seeds as censored. Verdicts are unaffected.

## Confirmatory
| ID | Prediction | Result | Verdict |
|---|---|---|---|
| **P-1** | HIGH share at 1000 − at 300 > 0 | +0.53 [+0.43, +0.63] | **HIT** |
| **P-2** | HIGH absorbing (≤ 1 HIGH at 300 not HIGH at 1000) | 0 fall-backs | **HIT** |

| Horizon | LOW | MID | HIGH |
|---|---|---|---|
| 300 | 0.63 | 0.01 | 0.36 |
| 600 | 0.32 | 0.01 | 0.67 |
| 1000 | 0.10 | 0.01 | 0.89 |

- **Survival of the no-teaching state** (share not yet escaped, by generation):
  - 0: 1.00 · 50: 0.95 · 100: 0.91 · 150: 0.82 · 200: 0.77 · 250: 0.66 · 300: 0.63
  - 350: 0.52 · 400: 0.46 · 450: 0.42 · 500: 0.38 · 550: 0.34 · 600: 0.29 · 650: 0.29
  - 700: 0.23 · 750: 0.21 · 800: 0.18 · 850: 0.15 · 900: 0.12 · 950: 0.11 · 1000: 0.10
- **Median waiting time:** 378.5 generations. 90 of 100 seeds escaped by generation 1000; none crossed and ended
  LOW.

## Reading
- The "bistability" at 300 generations (batch 22) was a snapshot of a waiting-time process.
- In the cumulative world at K_T 60, teaching takes off by stochastic escape (no early difference between seeds, as
  batch 22's trajectories showed). Once teaching is established it is absorbing.
- The no-teaching state decays roughly steadily: about 10% of seeds per 100 generations at first, then more slowly.
- The 300-generation shares of batches 22 (0.43) and 24 (0.36) agree within sampling error.
- **For paper 10:** at intermediate cost, teaching evolves (much) more readily under cumulative culture (batch 20).
  At high cost it is not excluded but delayed: a stochastic escape with a median wait of about 380 generations at
  K_T 60, after which it is absorbing. In the non-cumulative world it never appeared in 300 generations at K_T 60
  (batch 22).
- **Caveat:** non-cumulative K60 was only run for 300 generations, so its waiting time is not measured.

## Erratum (2026-12-03, after paper 10 red-team review 1)
- **Wrong:** "about 10% of seeds per 100 generations at first, then more slowly."
- **Correct:** in absolute terms survival falls 9, 14, 14, 17 and 8 points in the first five intervals. In
  per-capita terms the escape hazard RISES: 0.09, 0.15, 0.18, 0.27, 0.17, 0.24, 0.21, 0.22, 0.33 and 0.17 per 100
  generations. So there is a lag of about 100–200 generations, then roughly 0.2 per 100 (R.b24.hazard).
- **Basis of this prereg:** the claim that "3 seeds crossed 0.5 and fell back" was wrong; see the b22_RESULTS
  erratum. The registered test is unaffected.
