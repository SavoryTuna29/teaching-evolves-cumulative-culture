# Batch 31 (K3): what limits escape into teaching, the supply of high-t variants or a lineage combining high t with a long chain? PRE-REGISTRATION
(written from 08:56:38 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b31_k3_escape_mechanism.sha256)

**Why.** In batch 28, escape from the no-teaching state at K_T 60 got FASTER with population size. Paper 10's
revised, untested hypothesis is that escape needs a rare lineage combining a high teaching gene with a long taught
chain, which selection then amplifies. The lead (12-03) asked for a registered test on msi.

**Logic.**
- At K_T 60, an agent with t 0.9 pays 54 fecundity units. A population at the no-teaching state has chains of
  about 35 steps.
- **High t alone:** a few high-t founders should be selected out at once, if a high-t variant needs a long chain
  before teaching pays.
- **High t plus a long chain:** seeded founders with both should escape almost immediately.
- **A long chain alone:** this control asks whether the chain without the teaching gene is enough.
- **Mutational supply** (SD of t) should speed escape under supply limitation, but also under drift. That contrast
  is reported as a secondary test.

**G25.** As batches 20 and 28 (Fogarty et al. 2011; Lande 1985). This is an internal mechanism test, with no new
literature claim.

## Model change: k3_sim.py + SEED_N, SEED_T, SEED_K (defaults 0 / −1 / 0 = off)
- The first SEED_N founders get t = SEED_T. After their generation-0 life, they also know recipe steps
  0..SEED_K−1.
- Seeding uses no random draws.
- **Defaults are unchanged:** TEVO, K_T 60, N 50, STRICT_BUDGET 1, _b28s00, 1000 generations is cmp-identical to
  batch 28's log.

## Arms (all: TEVO cumulative, K_T 60, N 100, STRICT_BUDGET 1, 1000 generations; 30 FRESH seeds _b31s00..29, the same tags in every arm; 3 blocks of 10)
| Arm | Settings |
|---|---|
| BASE | SD_T 0.05 |
| SD10 | SD_T 0.10 |
| SD025 | SD_T 0.025 |
| SEEDT | SEED_N 10, SEED_T 0.9, SEED_K 0 (high t alone) |
| SEEDTK | SEED_N 10, SEED_T 0.9, SEED_K 150 (high t + long chain) |
| SEEDK | SEED_N 10, SEED_K 150, t left at the founder value 0.1 (long chain alone) |

- **Host:** msi only, pinned (the K3 runs' home class). Arms are paired by tag.

## Readouts (b31_score.py)
- Escape generation = first generation with mean t > 0.5 (never = +inf).
- E100 = escaped by generation 100 (0/1 per seed).
- HIGH at 1000 = mean t over generations 950–999 above 0.6.

## Predictions (paired bootstrap over tags, B 10000, seed 12345; HIT = registered direction with the 95% CI excluding 0)
| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | E100: SEEDTK − BASE > 0 (a high-t, long-chain lineage escapes at once) | 0.75 |
| **P-2 (primary)** | E100: SEEDTK − SEEDT > 0 (high t alone is not enough) | 0.65 |
| **P-3 (primary)** | E100: SEEDTK − SEEDK > 0 (a long chain alone is not enough) | 0.60 |
| P-4 | HIGH at 1000: SD10 − SD025 > 0 (more mutational supply → faster escape) | 0.70 |

**Reported:**
- E100, HIGH at 300 and 1000, median escape and survival for every arm;
- the founders' lineage fate: mean t at generations 1–10 in the SEEDT and SEEDTK arms.

**Interpretation, fixed now:**
- **P-1, P-2 and P-3 all HIT:** escape needs a lineage that combines high t with a long chain, as hypothesised.
- **P-2 misses with SEEDT also fast:** the supply of high t alone limits escape.
- **P-3 misses with SEEDK also fast:** a long chain alone triggers escape.
- **P-4 alone** cannot separate selection from drift. It is reported as consistent or not.

## Manipulation check (designs/mancheck_b31.json)
- **Fields:** STRICT_BUDGET 1, CUM 1, K_T 60, N 100, and SD_T, SEED_N, SEED_T and SEED_K per arm.
- **Differ pairs:** BASE vs each of the other arms.
- **Smoke:** all 18 jobs at 4 generations, before freezing.

## Smoke result (before freezing)
- mancheck_b31.json on all 18 jobs at 4 generations: PASSED (48 field checks; 5 differ pairs, 30 pairs each, 0
  identical).
- **Disclosure:** I looked at the first 2 lines of one smoke log (SEEDTK, _b31s00). Mean t was 0.18 at generation 0
  and 0.67 at generation 1, so the seeded founders do reproduce and teach in generation 1. No readout at
  generation ≥ 10 was seen.
