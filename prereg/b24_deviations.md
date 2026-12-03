# Batch 24: deviations

## D1. Scorer crash in a reported (non-verdict) figure (added 2026-12-03 07:51:14, before any output was seen)
- **What happened:** the frozen b24_score.py stopped with a TypeError before printing anything. The median waiting
  time took np.median over escape generations that include None (seeds that never crossed t 0.5). This path is
  taken when more than 50 seeds escaped.
- **Fix:** b24_score_d1.py treats never-escaped seeds as censored (+inf) in that median, the intended meaning of a
  median waiting time.
- **Unchanged:** the verdict rules (P-1, P-2), the shares and the survival curve.
