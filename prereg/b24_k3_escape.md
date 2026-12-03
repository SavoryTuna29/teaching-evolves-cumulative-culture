# Batch 24 (K3): bistable, or stochastic escape? High-cost teaching over 1000 generations. PRE-REGISTRATION
(written from 07:33:26 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b24_k3_escape.sha256)

**Basis (disclosed).**
- Batch 22 (confirmatory): at K_T 60, cumulative world, 43/100 seeds HIGH, 55 LOW, 2 MID after 300 generations.
- Batch 22's exploratory trajectory analysis: HIGH and LOW are indistinguishable early; take-off is spread
  (median generation 131); 3 seeds crossed 0.5 and fell back.
- So "bistable" vs "stochastic escape, with the 300-generation share an escape probability" is open. Lead
  (12-03): check this before paper 10 claims bistability, and log the survival curve of the no-teaching state.

**Runs:** k3_sim.py unchanged (frozen in batch 20). TEVO at K_T 60, cumulative, 100 FRESH seeds
(_b24s000.._b24s099), 1000 generations. msi, pinned (runs/b24_queue_msi.json, 10 jobs).

## Readouts and predictions (b24_score.py)
- **Readout:** mode at horizon H ∈ {300, 600, 1000} from the mean t over the 50 generations before H (HIGH > 0.6,
  LOW < 0.3).
- **Escape:** the first generation with t > 0.5.

| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | HIGH share at 1000 − at 300 > 0 (paired bootstrap CI excluding 0) | 0.75 |
| **P-2 (primary)** | HIGH is absorbing: at most 1 seed HIGH at 300 is not HIGH at 1000 | 0.8 |

**Reported:** shares at 300 / 600 / 1000; the survival curve S(g) of the no-teaching state every 50 generations;
the median waiting time (or "> 1000"); seeds that crossed 0.5 and ended LOW.

**Interpretation registered now:**
- P-1 HIT with P-2 HIT: stochastic escape into an absorbing teaching state. Paper 10 reports a waiting time, not a
  stable bistable split.
- P-1 miss (share flat): bistable on these timescales.

## Manipulation check (designs/mancheck_b24.json)
- **Fields:** CUM 1, IMIT 1, TEACH 1, T_FIXED −1, K_T 60.
- One arm only, so there is no differ pair; the arm contrasts were validated in batches 20 and 22.
- Smoke (4 generations): PASSED. Gate on the scored runs, strict.
