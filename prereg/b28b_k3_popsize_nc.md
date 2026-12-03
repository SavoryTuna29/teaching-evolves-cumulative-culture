# Batch 28b (K3): is the cumulative vs non-cumulative contrast at K_T 60 independent of N? PRE-REGISTRATION
(written from 08:38:59 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b28b_k3_popsize_nc.sha256)

**Context.** The lead (12-03) asked, after batch 28 was frozen and launched, for non-cumulative K_T 60 arms at the
smallest and largest N. The aim is to show that the cumulative vs non-cumulative contrast does not depend on N.
Batch 28 is left unchanged; this companion batch adds the arms. No batch 28 output had been seen when this was
written.

**G25.** As batch 28 (Lande 1985).

## Runs
- k3_sim.py with STRICT_BUDGET 1; TEVO_NC (non-cumulative); K_T 60; 1000 generations.
- N 50 and N 200; 20 FRESH seeds each (_b28n00.._b28n19); 2 blocks of 10 per arm.
- Hosts: PIT and msi (host-independent, as batch 28).
- The comparison is with batch 28's cumulative arms at the same N (30 seeds each). It is UNPAIRED.

## Readouts and predictions (b28b_score.py; HIGH at 1000 = mean t over generations 950–999 > 0.6; unpaired
bootstrap B 10000, seed 12345; HIT = CI excluding 0 in the registered direction)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | HIGH share at 1000, N 50: cumulative (batch 28) − non-cumulative > 0 | 0.85 |
| P-2 | HIGH share at 1000, N 200: cumulative (batch 28) − non-cumulative > 0 | 0.50 |
| P-3 | non-cumulative: no seed HIGH at 1000 at either N (0 of 40) | 0.75 |

- **Note on P-2:** if batch 28's cumulative N 200 arm itself rarely escapes, P-2 can miss without the contrast
  reversing. The paper will report P-2 together with the cumulative N 200 share.
- **Reported:** non-cumulative seeds escaped (t > 0.5) and maximum t, per N.

## Manipulation check (designs/mancheck_b28b.json)
- **Fields:** STRICT_BUDGET 1, CUM 0, TEACH 1, T_FIXED −1 and K_T 60; N per arm.
- **Differ pair:** NC_N50 vs NC_N200.
- **Smoke:** all jobs at 4 generations, before freezing.

## Smoke result (before freezing)
mancheck_b28b.json on all 4 jobs at 4 generations: PASSED (14 field checks; NC_N50 vs NC_N200, 20 pairs, 0 identical).
