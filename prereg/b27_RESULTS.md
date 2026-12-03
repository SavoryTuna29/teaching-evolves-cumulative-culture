# Batch 27 results (scored 2026-12-03 08:33:05 PIT clock): the contrasts survive the strict budget, but the K_T 20 gap halves

- **Gates:** all 7 registered hashes OK; 50 of 50 jobs rc 0 on PIT. Manipulation gate PASSED: all fields, and 7 differ
  pairs with 0 identical.
- **Verdicts (STRICT_BUDGET 1, fresh seeds):** P-1 HIT, P-2 HIT, P-3 HIT, P-4 miss, P-5 HIT. These are the same
  verdicts as batch 20.

| ID | Strict (batch 27) | Original rule (batch 20 / 24 / 26) |
|---|---|---|
| P-1 t_late K20 cum − non-cum | +0.28 [+0.13, +0.45], 13/20 positive | +0.63 [+0.54, +0.72], 20/20 |
| P-2 t50 K5 cum − non-cum | +0.49 [+0.41, +0.57], 20/20 | +0.61 [+0.57, +0.65], 20/20 |
| P-3 TFIX − IMIT; IMIT − NONE | +167.7; +26.5 | +166.9; +26.6 |
| P-4 t_late K60 cum, CI upper < 0.2 | 0.61 [0.44, 0.77] (miss) | 0.29 [0.14, 0.44] (miss) |
| P-5 HIGH at 1000, K60 cum − non-cum | 0.84 − 0.00 = +0.84 [+0.74, +0.94] (50 + 50 seeds) | 0.89 − 0.00 (batches 24 / 26) |

- **Cells (t_late), strict vs original:**
  - non-cumulative K20: 0.62 vs 0.28;
  - non-cumulative K5: 0.90 vs 0.76;
  - cumulative cells unchanged (K5 0.91, K20 0.90).
  - Non-cumulative K20 score_late: 149 vs 101.
- **Reading:**
  - The free over-budget copying of batches 20–26 (red team M1) was a real bias against teaching in the
    non-cumulative world. Removing it more than doubles non-cumulative K20 teaching.
  - Under the strict rule, 12/20 non-cumulative K20 seeds end above 0.6 and 7 below 0.3. Teaching evolves there in
    most seeds, but later and less reliably than in the cumulative world.
  - Every registered direction holds. At K_T 60 the contrast is intact: the cumulative world escapes, with a median
    wait of 448.5 generations (42/50 escaped); the non-cumulative world never does in 1000 generations (0/50).
- **Exploratory (post-scoring):**
  - per-seed non-cumulative K20 t_late ranges 0.11–0.92;
  - cumulative K60 block B fall-backs: 0.
- **Paper 10 consequence (lead's rule, 12-03):**
  - No headline verdict changed, but the original rule is a bug.
  - The paper leads with the strict implementation and reports batches 20–26 as run under a documented bug.
  - The K20 headline becomes "0.90 vs 0.62", not "0.91 vs 0.28".
