# Batch 28 (K3): does the waiting time for teaching depend on population size? PRE-REGISTRATION
(written from 08:37:07 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b28_k3_popsize.sha256)

**Why this batch exists.** Paper 10 red team 1, M5.1: escape from the no-teaching state at K_T 60 is a drift event (a
spike in mean t over about 20 generations). Drift-driven escape over a selective barrier should become rarer as the
population grows. So "teaching is delayed, not ruled out" and the waiting time of about 380–450 generations may be
specific to N = 100. Batches 20–27 used N = 100 only.

**G25.** Standard population-genetics expectation: the barrier-crossing (peak-shift) rate falls roughly
exponentially with N (Wright's shifting balance; Lande 1985, PNAS 82:7641–7645, doi:10.1073/pnas.82.22.7641: the expected time
for a drift-driven shift between adaptive peaks rises roughly exponentially with effective population size;
verified by standard web search, 2026-12-03). This is an expectation for an internal model property,
not a new literature claim.

## Model
- k3_sim.py with STRICT_BUDGET 1 (the corrected rule, batch 27), TEVO (cumulative), K_T 60, 1000 generations.
- N is set with `--set N=...`. Everything else is unchanged.
- **Arms:** N50, N100 and N200; 30 FRESH seeds each (_b28s00.._b28s29, the same tags in every arm); 3 blocks of 10
  per arm.
- **Hosts:** PIT and msi. k3 has no BLAS and draws only numpy random numbers, so output is host-independent (batch
  24/26 practice). Each job is pinned to one host.

## Readouts (b28_score.py)
- HIGH at 1000 = mean t over generations 950–999 above 0.6 (as batches 24 and 27).
- Escape generation = first generation with mean t > 0.5 (never = +inf).

## Predictions (bootstrap B 10000, seed 12345, unpaired over seeds; HIT = registered direction with the 95% CI
excluding 0)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | HIGH share at 1000: N50 − N200 > 0 | 0.80 |
| **P-2 (primary)** | HIGH share at 1000: N100 − N200 > 0 | 0.65 |

**Reported:**
- HIGH shares at 300, 600 and 1000;
- censored median escape generation per arm;
- survival every 100 generations;
- fall-backs (HIGH at 600, not HIGH at 1000).

**Interpretation, fixed now:**
- **P-1 HIT:** paper 10 states that the waiting time grows with N and that "delayed, not ruled out" holds for small
  populations.
- **P-1 miss:** paper 10 states that escape was insensitive to N over 50–200.

## Manipulation check (designs/mancheck_b28.json)
- **Fields:** STRICT_BUDGET 1, CUM 1, TEACH 1, T_FIXED −1 and K_T 60 in every arm; N per arm.
- **Differ pairs:** N50 vs N100, N100 vs N200.
- **Smoke before freezing:** all jobs at 4 generations; result below.

## Smoke result (before freezing)
- mancheck_b28.json on all 9 jobs at 4 generations: PASSED (21 field checks; N50 vs N100 and N100 vs N200, 30
  pairs each, 0 identical).
- No run beyond 4 generations with these arms has been seen.
