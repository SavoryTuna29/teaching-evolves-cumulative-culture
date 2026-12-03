# Batch 35 results (scored 2026-12-03 10:24:23 PIT clock): at matched variance, rare large jumps escape SLOWER than many moderate steps; the large-jump hypothesis is refuted

- **Gates:** all registered hashes OK; 12 of 12 jobs done on msi. Manipulation gate PASSED (3 differ pairs, 0
  identical).
- **P-1 miss, reversed (primary):** HIGH at 300, J05 − G051 = −0.47 [−0.67, −0.23].
- **P-2 HIT (primary):** HIGH at 1000, J05 − G025 = +0.63 [+0.40, +0.83]. Adding rare jumps to small steps does
  help.
- **P-3 miss:** HIGH at 300, J0125 − J05 = −0.03 [−0.20, +0.13].

| Arm | HIGH at 300 / 1000 | Median escape (gens) | Escaped |
|---|---|---|---|
| G025 (Gaussian SD 0.025) | 0.03 / 0.07 | > 1000 | 2/30 |
| G051 (Gaussian SD 0.051) | 0.63 / 0.87 | 209.5 | 26/30 |
| J05 (SD 0.025 + 5% jumps of SD 0.2; matched variance) | 0.17 / 0.70 | 714.5 | 21/30 |
| J0125 (SD 0.025 + 1.25% jumps of SD 0.4; matched variance) | 0.13 / 0.53 | 895.0 | 16/30 |

- **Reading (the interpretation was registered in advance):**
  - Many moderate steps beat rare large ones at the same per-birth variance. Rarer, larger jumps were no faster,
    and trended slower.
  - Escape is therefore NOT limited by the chance of a single large jump.
  - It is governed by the size of the TYPICAL mutational step in t: graded, cumulative increases that selection
    can follow once a lineage carries a long chain.
- **Corrections to earlier readings:**
  - b31's "mutational supply" reading was incomplete (b34).
  - b34's "large jump" hypothesis is refuted here.
- **The mechanism for paper 10 v2:**
  - Escape needs a lineage that combines raised t with a long taught chain (b31 seeding).
  - Its rate is set mainly by the typical mutation step of t (b34, b35), and by N only conditionally (b28, b34).

## Erratum (2026-12-03)
- **"The typical step sets the rate" is withdrawn.** It is not the registered interpretation, and P-2 contradicts it:
  J05 and G025 share the same typical step.
- **Registered reading:** many small steps beat rare large ones.
- **Live alternative:** the kernels differ in the low-state background of t (G051 0.075, J05 0.057, G025 0.050).
- See paper 10 v2 §9.
