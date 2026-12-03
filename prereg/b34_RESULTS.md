# Batch 34 results (scored 2026-12-03 10:01:36 PIT clock): the mutation SD of t dominates escape at every N; N matters only at the intermediate SD

- **Gates:** all registered hashes OK; 18 of 18 jobs done on msi. Manipulation gate PASSED (5 differ pairs, 0
  identical).
- **P-1 HIT:** N 50, HIGH at 1000, SD 0.10 − SD 0.025 = +0.90 [+0.77, +1.00].
- **P-2 HIT:** N 200, +0.97 [+0.90, +1.00].
- **P-3 miss:** SD 0.025, N 200 − N 50 = −0.07 [−0.17, 0.00]. At the lowest SD, a larger population does not help.

| SD_T | N | HIGH at 300 / 1000 | Median escape (gens) | Escaped |
|---|---|---|---|---|
| 0.025 | 50 | 0.00 / 0.10 | > 1000 | 3/30 |
| 0.025 | 200 | 0.00 / 0.03 | > 1000 | 1/30 |
| 0.05 | 50 | 0.33 / 0.73 | 554 | 23/30 |
| 0.05 | 200 | 0.57 / 0.97 | 220 | 29/30 |
| 0.10 | 50 | 0.93 / 1.00 | 52 | 30/30 |
| 0.10 | 200 | 1.00 / 1.00 | 52 | 30/30 |

- **Reading:**
  - Mutation size, not the number of individuals, is the main control. A fourfold change in N mattered only at
    SD 0.05, where it replicates batch 28: 554 vs 220 generations.
  - At SD 0.025, four times as many individuals did not produce escapes. At SD 0.10, escape was equally fast at
    both N.
  - The simple "per-generation supply of variants (N × rate)" account (batch 31's reading) is therefore
    incomplete. Escape looks limited by the chance of a LARGE enough jump in t, within a lineage that also holds a
    long chain.
  - With small steps, the drift–selection balance at low t (about 0.08) rarely produces such a jump at any N
    tested. With large steps it is common at any N.
  - This is a hypothesis; the batch does not test step size against step number directly.
- **Paper 10 v2:**
  - The mechanism section should say that batches 31 and 34 support "escape needs a high-t, long-chain lineage"
    (b31 seeding).
  - It should also say that the rate is governed mainly by the mutation SD, and only conditionally by N.

## Erratum (2026-12-03)
- **Large-jump hypothesis refuted.** The "large jump" hypothesis proposed above was refuted by batch 35.
- **"N matters only at SD 0.05" overstated.** It should read: an effect of N was detected only at SD 0.05. At 0.025,
  escapes were too rare to detect one; at 0.10, the median was at its floor, and the N 200 tail was shorter.
- See paper 10 v2 §9.
