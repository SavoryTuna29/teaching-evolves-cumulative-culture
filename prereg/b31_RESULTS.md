# Batch 31 results (scored 2026-12-03 09:28:08 PIT clock): escape needs a lineage that combines high t with a long chain, and its rate is set by mutational supply

- **Gates:** all registered hashes OK; 18 of 18 jobs done on msi. Manipulation gate PASSED (5 differ pairs, 30 pairs
  each, 0 identical).
- **Verdicts:** all four registered predictions HIT.

| ID | Contrast | Result [95% CI] | Verdict |
|---|---|---|---|
| P-1 | E100: SEEDTK − BASE | +0.77 [+0.60, +0.90] | HIT |
| P-2 | E100: SEEDTK − SEEDT | +0.87 [+0.73, +0.97] | HIT |
| P-3 | E100: SEEDTK − SEEDK | +0.67 [+0.50, +0.83] | HIT |
| P-4 | HIGH at 1000: SD10 − SD025 | +0.93 [+0.83, +1.00] | HIT |

| Arm | E100 | HIGH at 300 | HIGH at 1000 | Median escape (gens) | Mean t, gens 1–10 |
|---|---|---|---|---|---|
| BASE (SD 0.05) | 0.23 | 0.47 | 0.80 | 323.5 | 0.08 |
| SD10 | 0.77 | 0.97 | 1.00 | 69.5 | 0.10 |
| SD025 | 0.00 | 0.07 | 0.07 | > 1000 | 0.09 |
| SEEDT (t 0.9, no chain) | 0.13 | 0.43 | 0.97 | 340.0 | 0.08 |
| SEEDTK (t 0.9 + 150-step chain) | 1.00 | 1.00 | 1.00 | 1.0 | 0.87 |
| SEEDK (chain, t 0.1) | 0.33 | 0.40 | 0.93 | 342.0 | 0.10 |

- **Reading:**
  - High-t founders without a long chain are selected out at once. Mean t at generations 1–10 is back at 0.08, and
    escape is no faster than BASE.
  - A long chain without high t does not trigger escape either: the median is unchanged.
  - Founders with BOTH escape immediately, in every seed.
  - Escape is strongly limited by the mutational supply of t:
    - SD 0.10: median 70 generations, all 30 seeds by 1000.
    - SD 0.05: 324 generations.
    - SD 0.025: 2 of 30 seeds in 1000 generations.
  - This fits batch 28's faster escape at larger N: more mutations per generation.
- **Mechanism supported (paper 10's hypothesis):** escape needs a lineage in which high t and a long taught chain
  co-occur. Such lineages arise at a rate set by mutational supply, and selection then fixes teaching.
- **Not tested:** the step-by-step lineage dynamics; other K_T or N.

## Erratum (2026-12-03, after paper 10 v2 red-team review v2-1)
- **Supply reading withdrawn.** The "supply" reading in the title and in the Reading above went beyond the
  registered interpretation, and batch 34 did not support it.
- **"Escape needs both" overstated.** It should read: a seeded 10% dose of both is sufficient. Seeding at generation
  0 makes the immediate escape partly mechanical, and necessity was not tested.
- See paper 10 v2 §9.
