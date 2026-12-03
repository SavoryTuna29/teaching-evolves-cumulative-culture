# Batch 26 (K3): does teaching ever escape in the NON-cumulative world at K_T 60? PRE-REGISTRATION
(written from 07:56:23 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b26_k3_nc_escape.sha256)

Lead (12-03): batch 22 showed 0/100 non-cumulative seeds evolving teaching at K_T 60, but only within 300
generations. Batch 24 measured the cumulative waiting time over 1000 generations: 0.89 HIGH at 1000, median escape
378.5 generations. Batch 26 measures the non-cumulative arm over 1000 generations, so paper 10 can compare the two
directly.

**Runs:** k3_sim.py unchanged (frozen in batch 20). TEVO_NC, K_T 60, 100 FRESH seeds (_b26s000..099), 1000
generations.
- **Host:** PIT under its current cap (the job load is light). k3 uses only numpy random draws and elementwise
  arithmetic, no BLAS.
- The comparison with batch 24 is UNPAIRED (different seeds, same procedure).

## Prediction (b26_score.py)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | HIGH share at generation 1000: non-cumulative < cumulative (batch 24), unpaired bootstrap CI excluding 0 | 0.9 |
**Reported:** non-cumulative shares at 300 / 600 / 1000; survival curve; median waiting time (or "> 1000");
fall-backs.

## Manipulation check (designs/mancheck_b26.json)
- **Fields:** CUM 0, IMIT 1, TEACH 1, T_FIXED −1, K_T 60.
- Smoke (4 generations) PASSED; gate on the scored runs, strict.
