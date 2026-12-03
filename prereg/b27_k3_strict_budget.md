# Batch 27 (K3): do the paper 10 contrasts survive a strict trial budget? PRE-REGISTRATION
(written from 08:09:06 (last clock read before writing) PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b27_k3_strict_budget.sha256)

**Why this batch exists.** Paper 10 red team 1, finding M1: in k3_sim.py (batches 20–26) a social learner receives
every step the model demonstrates, but is charged at most its T = 40 trials (`budget -= min(c, budget)`). The model
text says copying happens "budget permitting", so the code does not match the stated model.
- **Teaching (0.1 trials per step):** unaffected. 300 steps cost 30 < 40.
- **Imitation (0.5 trials per step):** an imitator can receive up to about 270 steps (0.9 × 300) for 40 trials,
  where a strict budget allows 80.
- **Possible confound:** the free surplus is worth most in the non-cumulative world, where every copied step counts.
  That world is where teaching failed to evolve (batches 20, 22, 26).
- The red team could not size the effect without running the simulator. Nothing has been run with the strict rule
  before this freeze, apart from the 4-generation smoke below.

**G25.** Covered by batch 20 (Fogarty, Strimling & Laland 2011; Lewis & Laland 2012; Nakata & Takezawa 2023).
This is an internal robustness ablation, so no new literature claim is made.

## Model change: k3_sim.py + STRICT_BUDGET (default 0)
- **STRICT_BUDGET 1:** transmitted steps are copied in step order. Copying stops after floor(T / cost) steps, so
  imitation stops at 80 steps and teaching is never limited. Fidelity draws apply only to the copied steps.
- **STRICT_BUDGET 0** is the batch 20–26 behaviour, byte-identical.
  - Checked before freezing: TEVO_NC K_T 20 _b20s00 and IMIT _b20s00, 300 generations, `cmp` identical to the
    batch 20 logs.
- **Host and determinism:** k3 draws only numpy random numbers and does elementwise arithmetic, with no BLAS, so
  the results are host-independent. PIT runs everything under its current cap.

## Arms (STRICT_BUDGET 1 on every run; FRESH seeds; runs/b27_queue_pit.json)
- **Block A, the batch 20 design repeated:**
  - Arms: NONE, IMIT, TFIX, IMIT_NC, TEVO and TEVO_NC at K_T 5, 20 and 60.
  - 20 seeds (_b27s00.._b27s19), paired by tag, 300 generations.
- **Block B, the batch 24 / 26 escape contrast at smaller N:**
  - Arms: TEVO K_T 60 (cumulative) and TEVO_NC K_T 60.
  - 50 seeds each (_b27e00.._b27e49), 1000 generations.

## Readouts (b27_score.py; definitions as batches 20 and 24)
- **Block A:** t_late = mean t over generations 250–299; t50 = mean t over generations 45–55; score_late = mean
  score over generations 250–299.
- **Block B:** HIGH at 1000 = mean t over generations 950–999 above 0.6.

## Predictions (bootstrap B 10000, seed 12345; HIT = registered direction with the 95% CI excluding 0)
| ID | Contrast | Prior |
|---|---|---|
| **P-1 (primary)** | t_late: TEVO_K20 − TEVO_NC_K20 > 0 (paired) | 0.70 |
| **P-2 (primary)** | t50: TEVO_K5 − TEVO_NC_K5 > 0 (paired) | 0.70 |
| P-3 | score_late: TFIX − IMIT > 0 AND IMIT − NONE > 0 (paired) | 0.90 |
| P-4 | t_late(TEVO_K60): CI upper < 0.2 | 0.70 |
| **P-5 (primary)** | HIGH share at 1000: cumulative − non-cumulative > 0 (unpaired, Block B) | 0.70 |

The priors are lower than batch 20's because the strict rule removes free copying mainly from non-teachers in the
non-cumulative world, which works against all three primaries.

**Reported, not predicted:**
- Every cell's mean beside the batch 20 cell (unpaired, different seeds).
- Mean steps transmitted per newborn.
- The Block B survival curve and fall-backs.

**Interpretation, fixed now:**
- **P-1, P-2 and P-5 all HIT:** paper 10's contrasts do not depend on the free copying, and the paper reports both
  implementations.
- **Any primary misses:** paper 10 states that the contrast depends on the transmission rule, and reports which.

## Manipulation check (designs/mancheck_b27.json)
- **Fields:** STRICT_BUDGET 1 in every arm, plus CUM, IMIT, TEACH, T_FIXED and K_T per arm (as batch 20).
- **Differ pairs:** cumulative vs non-cumulative at each K_T; IMIT vs TFIX; IMIT vs IMIT_NC; NONE vs IMIT.
- **Smoke before freezing:** all runs at 4 generations (result below). The gate is repeated, strict, on the scored
  runs.
- **Arms-differ check (strict vs batch 20 rule):** IMIT_NC _b27s00 at 4 generations with STRICT_BUDGET 1 vs 0 must
  differ in `transmitted`.

## Smoke result (before freezing)
- **mancheck_b27.json on all 50 jobs at 4 generations: PASSED.**
  - 79 field checks.
  - 8 differ pairs, 0 identical. Block B pairs use arm_tokens.
- **Arms-differ check:**
  - IMIT_NC _b27s00 at 4 and at 30 generations: strict and old logs are IDENTICAL. Imitation-only models never
    know more than 80 steps, so the cap never binds without teachers. This is expected, not a failure: the rule can
    only matter where taught models exist.
  - Diagnostic arm (not scored), TEVO_NC with T_FIXED 0.5, _b27s00, 30 generations: logs DIFFER (transmitted at
    generation 29: 71.22 strict vs 70.80 old). The manipulation reaches the simulator.
  - These diagnostic runs are the only strict-rule runs seen before freezing.
