# Batch 20 (K3) results (scored 2026-12-03 06:20:23 PIT clock): teaching evolves more readily when culture is cumulative

## Gates
- **Hashes:** all OK.
- **Runs:** 40 of 40 jobs (200 runs) on msi.
- **Manipulation gate:** PASSED, strict (CUM / IMIT / TEACH / T_FIXED / K_T recorded per arm; 0 identical pairs on
  all 8 registered contrasts).

## Confirmatory (20 seeds, paired; bootstrap 95% CI)
| ID | Contrast | Mean [95% CI] | pos | Verdict |
|---|---|---|---|---|
| **P-1** | t_late: TEVO_K20 − TEVO_NC_K20 | +0.635 [+0.536, +0.718] | 20/20 | **HIT** |
| **P-2** | t50: TEVO_K5 − TEVO_NC_K5 | +0.611 [+0.568, +0.650] | 20/20 | **HIT** |
| P-3 | score_late: TFIX − IMIT and IMIT − NONE | +166.9 [+166.2, +167.6] and +26.6 [+26.6, +26.7] | 20/20 | HIT |
| P-4 | t_late(TEVO_K60): CI upper < 0.2 | 0.285 [0.144, 0.444] | – | miss |

| Arm | NONE | IMIT | TFIX | IMIT_NC | K5 cum / nc | K20 cum / nc | K60 cum / nc |
|---|---|---|---|---|---|---|---|
| teaching gene t, gens 250–299 | 0 | 0 | 1 | 0 | 0.91 / 0.76 | 0.91 / 0.28 | 0.29 / 0.08 |
| t, gens 45–55 | – | – | – | – | 0.90 / 0.29 | 0.80 / 0.16 | 0.07 / 0.08 |
| score (steps known), gens 250–299 | 8.6 | 35.3 | 202.2 | 44.1 | 186 / 202 | 188 / 101 | 74 / 51 |

## Reading
- **Fogarty, Strimling & Laland's prediction holds in this model.**
  - At intermediate cost (20) teaching evolves in the cumulative world but not the non-cumulative one (P-1).
  - At low cost (5) it evolves in both, but much faster when cumulative (P-2).
- **P-4 missed because high-cost teaching is BISTABLE.**
  - At K_T 60, 7 of 20 cumulative seeds still evolved teaching, to 0.2–0.91; 13 stayed near 0.07.
  - The one-seed pilot happened to land in the low state. Exploratory: even at K60, cumulative − non-cumulative t is
    +0.205 [+0.069, +0.361].
- **Calibration (P-3):** always-on teaching ratchets to about 200 steps, limited by the learner's trial budget.
  Imitation plateaus at 35, individual learning at 9.
- **Model limits:** vertical teaching only; fixed fidelities (0.99 / 0.9); one recipe length; trial-budget costs.
