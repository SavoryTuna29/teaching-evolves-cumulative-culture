# Batch 35 (K3): is escape limited by the SIZE of mutational steps in t, or by the total mutational variance? PRE-REGISTRATION
(written from 10:03:05 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b35_k3_jump_kernel.sha256)

**Why.**
- In batch 34, the mutation SD of the teaching gene dominated escape at both N 50 and N 200.
- A fourfold larger N helped only at SD 0.05.
- Equal N·SD² did not give equal escape (exploratory).
- Hypothesis: escape needs a LARGE jump in t within a long-chain lineage, so step size matters, not only variance.
- This batch holds the per-birth mutational variance fixed and changes how it is packaged: many small steps
  (Gaussian) vs mostly small steps plus rare large jumps (a mixture).
- The lead (12-03) approved it. It decides the mechanism wording of paper 10 v2.

**G25.** As batches 28 and 31. No new literature claim.

## Model change: k3_sim.py + JUMP_P, JUMP_SD (default 0 = off, no extra draws)
- With JUMP_P > 0, each birth's mutation of t is N(0, SD_T) with probability 1 − JUMP_P, and N(0, JUMP_SD) with
  probability JUMP_P.
- **Defaults are unchanged:** TEVO, K_T 60, N 50, SD_T 0.05, _b34s00, 1000 generations is cmp-identical to batch
  34's log.

## Arms (TEVO cumulative, K_T 60, N 100, STRICT_BUDGET 1, 1000 generations; 30 FRESH seeds _b35s00..29, the same tags in every arm; msi)
| Arm | Kernel | Per-birth SD |
|---|---|---|
| G025 | Gaussian SD 0.025 | 0.025 |
| G051 | Gaussian SD 0.0509 | 0.0509 |
| J05 | SD 0.025, with prob 0.05 SD 0.2 | 0.0509 (variance matched to G051) |
| J0125 | SD 0.025, with prob 0.0125 SD 0.4 | 0.0512 (matched; rarer, larger jumps) |

## Readouts (b35_score.py)
- HIGH at H: mean t over generations H−50..H−1 above 0.6, at H = 300 and 1000.
- Escape: the first generation with t > 0.5.

## Predictions (paired bootstrap over tags, B 10000, seed 12345; HIT = registered direction with the 95% CI excluding 0)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | HIGH at 300: J05 − G051 > 0 (at matched variance, rare large jumps escape faster) | 0.60 |
| **P-2 (primary)** | HIGH at 1000: J05 − G025 > 0 (adding rare jumps to small steps rescues escape) | 0.85 |
| P-3 | HIGH at 300: J0125 − J05 > 0 (rarer, larger jumps are faster still) | 0.50 |

- **Reported:** median escape, HIGH at 300 and 1000, and escaped counts for every arm.

**Interpretation, fixed now:**
- **P-1 HIT:** paper 10 v2 says escape is limited by the chance of a large jump in t.
- **P-1 miss with J05 ≈ G051:** v2 says the mutational variance of t, not its packaging, sets the escape rate.
- **P-1 reversed:** v2 says many small steps beat rare large ones.

## Manipulation check (designs/mancheck_b35.json)
- **Fields:** STRICT_BUDGET 1, CUM 1, K_T 60, N 100, and SD_T, JUMP_P and JUMP_SD per arm.
- **Differ pairs:** G051 vs J05, G025 vs J05, J05 vs J0125.
- **Smoke:** all jobs at 4 generations, before freezing.

## Smoke result (before freezing)
mancheck_b35.json on all 12 jobs at 4 generations: PASSED (28 field checks; 3 differ pairs, 30 pairs each, 0 identical).
