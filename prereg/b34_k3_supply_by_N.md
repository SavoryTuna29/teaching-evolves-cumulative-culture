# Batch 34 (K3): does mutational supply set the escape rate at N 50 and N 200 too? PRE-REGISTRATION
(written from 09:30:58 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b34_k3_supply_by_N.sha256)

**Why.**
- Batch 31 (N 100) found that the mutation SD of the teaching gene sets the escape rate: median 70 / 324 / >1000
  generations at SD 0.10 / 0.05 / 0.025.
- Batch 28 found faster escape at larger N.
- Both fit one account: escape is limited by the per-generation supply of high-t variants, which grows with N and
  with the mutation SD.
- The lead (12-03) asked to tie the two together for paper 10 v2.

**G25.** As batches 28 and 31. No new literature claim.

## Runs
- **Simulator:** k3_sim.py, unchanged (frozen in batch 31).
- **Fixed settings:** TEVO (cumulative), K_T 60, STRICT_BUDGET 1, 1000 generations.
- **Arms:** SD_T in {0.025, 0.05, 0.10} × N in {50, 200}, 6 arms.
- **Seeds:** 30 FRESH seeds (_b34s00..29, the same tags in every arm), 3 blocks of 10, 18 jobs.
- **Host:** msi only (k3 is host-independent).

## Readouts (b34_score.py; as batch 31)
- HIGH at 1000: mean t over generations 950–999 above 0.6.
- Escape: the first generation with t > 0.5.

## Predictions (paired bootstrap over tags, B 10000, seed 12345; HIT = registered direction with the 95% CI excluding 0)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | N 50: HIGH share at 1000, SD 0.10 − SD 0.025 > 0 | 0.85 |
| **P-2 (primary)** | N 200: HIGH share at 1000, SD 0.10 − SD 0.025 > 0 | 0.70 |
| P-3 | SD 0.025: HIGH share at 1000, N 200 − N 50 > 0 (more supply from more individuals) | 0.55 |

- **Note on P-2:** at N 200 even SD 0.025 may often escape (batch 28: 0.93 at SD 0.05), which would compress the
  contrast. That is why its prior is lower.
- **Reported:** median escape and HIGH at 300 and 1000 for all 6 cells.
- **Exploratory:** whether the median escape is ordered by N × SD².

## Manipulation check (designs/mancheck_b34.json)
- **Fields:** STRICT_BUDGET 1, CUM 1, K_T 60, and N and SD_T per arm.
- **Differ pairs:** the SD pairs within each N, and the N pairs within each SD.
- **Smoke:** all 18 jobs at 4 generations, before freezing.

## Smoke result (before freezing)
mancheck_b34.json on all 18 jobs at 4 generations: PASSED (30 field checks; 5 differ pairs, 30 pairs each, 0 identical).
