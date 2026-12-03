# Red-team review 3: first pass on version 2 (§9, batches 31, 34 and 35)

Reviewer: independent red team. Scope: the new §9 and the v2 edits to the abstract, §5, §8, §10 and §12.
Method: shipped CSV/JSON only. No `k3_sim*.py` was run in any form; I only read and diffed them.
- `rederive.py` and `deeper.py` (in this directory) are my own scripts. They read `log.csv`/`config.json` directly and import no author code.
- I ran `repro/reproduce_numbers.py` (and through it the scorers and `mancheck.py`) from a scratch copy of `repro/` + `prereg/`. First I checked that it only hashes the simulators and never executes them. Its output matches the shipped `numbers.txt` line for line (627 lines, identical after sorting).

## 0. What checks out (summary)

- **Re-derivation: no mismatches.** Every registered contrast in batches 31 (P-1..P-4), 34 (P-1..P-3) and 35 (P-1..P-3) matches the paper to 3 dp, including the bootstrap CIs. So does every cell of all three arm tables: E100, HIGH at 300/1000, median escape, escaped counts, and mean t at generations 1–10.
  - E100 is the same whether "by generation 100" means ≤ 100 or < 100.
- **Configs.** Every run's `config.json` has the registered settings: STRICT_BUDGET 1, CUM 1, K_T 60, N, SD_T, SEED_*, JUMP_*, and 1000 generations.
  - Each batch ran a single simulator: CRC32 340697578 for batches 31 and 34 (= `k3_sim_b31.py`), 1425838870 for batch 35 (= `k3_sim.py`).
  - The SHA-256 of each shipped simulator equals the hash registered for it.
- **Simulator diffs.**
  - b20→b27 adds only `STRICT_BUDGET` (default 0) and a docstring change.
  - b27→b31 adds only `SEED_N/SEED_T/SEED_K` (default off; the seeding block is skipped and uses no draws).
  - b31→current adds only `JUMP_P/JUMP_SD`. With `JUMP_P = 0` it takes the old `else` branch byte for byte, with the same draws.
  - So each step is a default-off addition. This also confirms by code reading the preregs' "log-identical" claims, which the shipped files cannot otherwise check.
- **Timing.** The first run of each batch starts after its freeze: 31 at 08:57:06→08:57:17, 34 at 09:31:26→09:31:30, 35 at 10:03:27→10:03:30. Each results note is timed before the next prereg.
- **Variance matching (pre-clip, per birth).** G051 0.002591 (SD 0.05090), J05 0.002594 (0.05093), J0125 0.002617 (0.05116). These are correct as stated in the prereg (J0125 is 1% higher).
- **Labels.** Every new bracketed label (M.*, Y.*, J.* and the v2 C.sha.* keys) exists in `numbers.txt`, and the values match the text. One citation is mis-aimed (m6).

---

## 1. MAJOR

### M1. "The rate is set mainly by the typical mutational step" is contradicted by batch 35's own P-2, and is mislabelled as the registered interpretation
- **Where:** abstract ("The escape rate is set mainly by the typical mutational step…"); §9c, last bullet; §9d(2). The same wording is in `b35_RESULTS.md`.
- **Problem:** J05 and G025 have the **same typical step**: 95% of births get an N(0, 0.025) step in both. Yet they differ hugely:

  | Arm | Escaped | HIGH at 1000 |
  |---|---|---|
  | J05 | 21/30 | 0.70 |
  | G025 | 2/30 | 0.07 |

  - Registered P-2 is a HIT: +0.63 [+0.40, +0.83].
  - A log-rank test on escape times gives z = +5.1 (`deeper.py`).
  - So the rare 5% of large jumps, not the typical step, made the difference between almost no escape and mostly escape.
  - The data support something weaker: escape rises with mutational variance, and at matched pre-clip variance a Gaussian is more effective than a heavy-tailed mixture.
- **Mislabelling:**
  - For a reversed P-1, the prereg's registered interpretation is only: "v2 says many small steps beat rare large ones."
  - §9c prefaces "escape is governed by the size of the typical mutational step… selection can follow graded increases… not waiting for a single lucky jump" with "Applying the interpretation registered in advance". Everything after "many small steps beat rare large ones" is post hoc.
- **Fix:**
  - State the registered reading verbatim.
  - Replace "typical mutational step" in the abstract, §9c and §9d with: "escape speeds up with the mutational variance of t; at matched (pre-clip) variance, Gaussian steps beat a rare-jump mixture (P-1 reversed), although adding rare jumps to small steps does help (P-2)."
  - Label "graded increases that selection follows" as a hypothesis.

### M2. Batch 35's arms are matched in pre-clip kernel variance but not in the low-state background of t, which the paper itself calls the substrate for escape. An untested alternative explains every arm.
- **Where:** §9c ("Both mixtures match G051's per-birth variance"; "at the same mutational variance"); abstract ("at matched mutational variance"); §9d(2).
- **Evidence** (`deeper.py`): mean t in the no-teaching state, taken from generation 100 to 30 generations before escape. Taught share and score are from the same window.

  | Kernel | Low-state t | Taught share | Escape speed |
  |---|---|---|---|
  | G025 / SD025 (b31) / S025 (b34) | 0.050 | 4.7% | 2/30, 2/30, 3 and 1/30 |
  | J0125 | 0.052 | 4.7% | 16/30, median 895 |
  | **J05** (variance-matched to G051) | **0.057** | 5.0% | 21/30, median 714.5 |
  | **G051** | **0.0755** | 6.7% | 26/30, median 209.5 |
  | SD 0.05 (b27e, b28, b31, b34) | 0.073–0.0755 | 6.5–6.8% | medians 220–554 |
  | SD 0.10 (few seeds stay low) | ≈ 0.108 | 8.7% | median 52–70 |

  - Score in the low state is 35.3–35.4 in every arm.
  - **Across kernels at fixed N**, escape speed is ordered by low-state t: G025 < J0125 < J05 < G051 ≈ SD 0.05 < SD 0.10. That includes J05 > J0125 > G025, which the "typical step" reading cannot order.
  - Within the SD 0.05 group, N, not background t, orders speed (N 200: t 0.0733 and fastest). So the background is not claimed to be the only factor.
  - The variance-matched mixture leaves the background close to the SD 0.025 level, not the SD 0.05 level.
- **Mechanism:**
  - Upward jumps of SD 0.2–0.4 put t at levels whose cost (K_T·t ≈ 12–24 fecundity units against a score of about 35) gets them purged almost at once. Batch 31's SEEDT shows the same purge.
  - Downward jumps from t ≈ 0.08 are clipped to 0. That leaves lineages at 0, which only the SD 0.025 steps can move back up.
  - So most of the extra variance is spent on non-viable or clipped variants. The **standing** variation of viable t, and with it the taught background, stays low.
- **On the clip hypothesis in the brief** ("large downward steps clipped at 0 raise the mean"):
  - Clipping does raise the mean relative to an unclipped kernel.
  - But the net effect of the jump kernel on the low-state equilibrium is to **lower** it: 0.057 vs 0.0755. Purging of upward jumps dominates.
  - So clipping does not rescue the "typical step" reading. It points to the equilibrium-background confound above.
- **Why it matters:**
  - §9c says the comparison is at "the same mutational variance". The selection-relevant quantity, the standing distribution of t in the low state, was not matched.
  - "Batch 35 shows step size, not variance, governs escape" is therefore not identified. The result is equally consistent with "escape rate is set by the background level and spread of t that the kernel sustains under mutation–selection–clip balance".
  - The log records only mean t, so the population spread of t cannot be checked from the shipped files.
- **Fix:**
  - Report the low-state t per arm (a new exploratory label).
  - Say "matched pre-clip per-birth variance".
  - Add the equilibrium-background explanation as a live alternative in §9c, §9d and the Limitations.
  - A decisive follow-up would match low-state mean t (or the realised post-clip, post-selection variance) across kernels, or log the per-generation SD of t.

### M3. "Population size matters only conditionally" is a floor/ceiling and power statement, not evidence of an interaction
- **Where:** abstract ("population size mattered only at the middle SD"); §9b; §9d(2) ("not at SD 0.025 or 0.10"); `b34_RESULTS.md` ("escape was equally fast at both N").
- **SD 0.10:**
  - The median of 52 equals the floor set by the take-off itself. The earliest escapes are at generations 19–24, and a take-off from t ≈ 0.2 to 0.5 takes 4–5 generations once started.
  - The distributions differ in the tail:

    | | N 200 | N 50 |
    |---|---|---|
    | E100 | 0.97 | 0.83 |
    | q90 | 93 | 193 |
    | Max | 102 | 632 |
    | Mean | 57 | 95 |

  - Log-rank z = +1.1 (not significant), in the same direction as at SD 0.05.
- **SD 0.025:**
  - There were 4 escapes in 60 seeds, so an N effect on a small hazard cannot be detected.
  - P-3 is a registered **miss**. A miss is not a demonstration of no effect, and its CI [−0.17, 0.00] fits a small positive effect on the hazard.
- **No test of interaction** (SD × N) was registered or run.
- **Fix:** "An effect of N was detected only at SD 0.05 (batches 28 and 34). At SD 0.025 escapes were too rare, and at 0.10 the median was at its floor, to detect one (at SD 0.10 the N 200 tail was shorter)." Drop "only conditionally" from the abstract, or qualify it in the same way.

### M4. The withdrawn "supply" reading survives elsewhere in v2, and the Limitations now contain false statements
- **§5, candidate mechanism, item 1** still says: "this rise is more plausibly selection amplifying a rare lineage… Larger populations produce such lineages more often." That is the supply-of-lineages reading that §9a/§9d withdraws.
  - The v2 parenthetical prepended to the same item ("its rate is set by the typical mutation step") inherits M1.
- **§8** still asserts: "Selection on rare favourable variants fits better: a lineage… arises more often in a larger population." The next v2 sentence ("the effect of N turns out to be conditional") does not withdraw it.
- **Abstract, "Reading":** "a finite waiting time, which shortens as the population grows (N 50–200)". This is unqualified, yet v2's own result is that it shortened detectably only at SD 0.05. It should read "at the default SD 0.05".
- **§10, Population size:** "N was varied only from 50 to 200, at K_T 60, with a mutation SD of 0.05." This is **false** in v2: batch 34 varied N at SD 0.025, 0.05 and 0.10.
- **§10, One simple model:** "100 agents except in batches 28 and 28b". This is false: batch 34 used N 50 and 200.
- **Epistemic-status box:** still says "Seven pre-registered batches"; there are now ten. It also says "100 agents".
- **§2 (teaching gene):** "mutates with SD 0.05… sits at t ≈ 0.07–0.08". This should say "default" and point to §9, where the background is 0.050 at SD 0.025 and about 0.11 at SD 0.10. This is the quantity at issue in M2.
- **Fix:**
  - Rewrite the §5 item 1 and §8 sentences to match §9d.
  - Qualify the abstract's Reading.
  - Correct both Limitations statements and the batch count.

### M5. Batch 31 shows that a large seeded dose of both ingredients is *sufficient*, partly by construction. "Escape needs…" (necessity) is not shown.
- **Where:** abstract, first v2 bullet ("Escape needs a lineage…"); §9a ("Escape therefore needs the two together in one lineage"); §9d(1).
- **Evidence:**
  - Seeding happens at **generation 0**, when the background chain is about 8.6 steps. It is not done at the ~35-step no-teaching equilibrium that the prereg's own "Logic" paragraph describes.
  - A SEEDTK founder has fecundity 151 − 54 = 97, against about 3.5 for the others. So founders are about 75% of generation-1 parents, and the expected generation-1 mean t is 0.70. Observed: mean 0.713, minimum 0.662 across 30 seeds.
  - "Escape in generation 1, in every seed" is therefore arithmetic, not an evolutionary escape. Seeded into the equilibrium (background fecundity about 32), the same founders would be about 25% of parents, with expected generation-1 t ≈ 0.28.
  - SEEDT's purge is also mechanical: 8.6 + 1 − 54 is below the 0.01 floor. That shows t = 0.9 alone fails, not that "raised t" alone fails; moderate t was not tried.
  - Ten founders are 10% of the population, not a "rare lineage".
  - What does carry information is that SEEDTK stays HIGH (1.00 at 300 and 1000).
  - Necessity for natural escape would need lineage tracing, which §9d(4) concedes was not done.
- **Fix:** "a lineage with both a high teaching gene and a long chain, seeded at 10% of founders, suffices for immediate and lasting escape; t = 0.9 alone or a chain alone (as seeded) did not speed escape." Note that seeding at generation 0 makes the generation-1 escape near-mechanical.

## 2. MINOR

- **m1. Batch 31's smoke disclosure is incomplete.** (§9a "Disclosure"; prereg "Smoke result")
  - The smoke ran "all 18 jobs at 4 generations": the scored queue, so the scored tags. Generations 0–3 are deterministic and identical to the scored runs.
  - So the SEEDTK E100 outcome for **all 30 seeds** (escape at generation 1) was on disk before the freeze.
  - The line actually read (mean t 0.67 at generation 1, SEEDTK _b31s00) **is** the escape readout for that seed. "No readout at generation ≥ 10 was seen" is literally true but implies that nothing scored was seen.
  - The P-1 prior (0.75) may have been set after this was seen.
  - Practical impact is small, because the outcome is mechanical (M5). Still, the paper's one-liner should say what the two lines showed and that they bear on P-1–P-3.
  - The same caveat (smoke on scored tags) applies to batches 34 and 35, where no readout is determined by generation 3 (earliest escape is at generation 19).
- **m2. Unmentioned mid-batch checkouts.** The runner logs show the remote checkout changing during each batch: b31 3fa9a742→2ee57930→6ce71fe3→da0e9e6f; b34 32b7e87f→0e2a2cdf→03309f08; b35 4f7f927b→c5df08bd.
  - The single simulator CRC per batch and the hashed queues and scorers show it is harmless.
  - One sentence in the Provenance list would pre-empt the question.
- **m3. The results notes still carry the withdrawn readings.**
  - `b31_RESULTS.md` is titled "…its rate is set by mutational supply". `b34_RESULTS.md` proposes the large-jump hypothesis. Neither has an appended erratum or pointer, unlike b22 and b24.
  - Batch 31's registered P-4 interpretation already said P-4 alone "cannot separate selection from drift… reported as consistent or not". The supply reading went beyond the registered interpretation at the time, and §9a should say so.
  - The wording "was incomplete" is soft: batch 34 P-3 (1/30 vs 3/30) runs against it. "Was not supported by batch 34" would be plainer.
  - Otherwise v2 does state both corrections plainly (abstract, §9a–d).
- **m4. 30 seeds and between-batch spread.**
  - At nominal N 100, SD 0.05 under the corrected rule, the four estimates are:

    | Batch | Seeds | HIGH at 300 | Median escape |
    |---|---|---|---|
    | b35 G051 | 30 | 0.63 | 209.5 |
    | b31 BASE | 30 | 0.47 | 323.5 |
    | b28 N100 | 30 | 0.40 | 340.5 |
    | b27 block B | 50 | 0.40 | 448.5 |

  - Chi² for homogeneity of HIGH at 300 = 4.8 (df 3, not significant). But G051's 19/30 is high against the pooled 0.418 of the other three (binomial P = 0.014).
  - "Far faster" (209.5 vs 714.5) is therefore inflated by a fast G051 draw.
  - The direction is robust: J05's 5/30 is low even against the pooled rate (P = 0.003), and the log-rank G051 vs J05 gives z = +3.0.
  - At 1000 generations the gap is smaller (0.87 vs 0.70).
  - Fix: use HIGH contrasts rather than medians, and note how imprecise 30-seed medians are.
- **m5. Pairing in batch 35 is nominal.** With `JUMP_P > 0` the extra `rng.random`/`rng.normal` draws shift the stream from generation 1 on. J arms share only the recipe and the generation-0 lives with G arms. The paired bootstrap is in effect unpaired. This is harmless for the verdicts but worth a clause.
- **m6. Mis-aimed citation.** In the abstract, "Seeding either alone did not speed escape [M.contrasts.*]" cites the wrong labels. The registered contrasts are against SEEDTK, not BASE.
  - The claim rests on M.arms: medians 340/342 vs 323.5.
  - SEEDK's E100 is in fact higher than BASE's (0.33 vs 0.23).
  - No test against BASE was registered. Cite M.arms and say "no faster in median".
- **m7. "Matched variance" wording.** Say "matched pre-clip per-birth variance" everywhere (see M2). G051's SD is 0.0509; the paper rounds it to 0.051, which is fine.
- **m8. "Back at 0.08 within 10 generations" (§9a).** M.arms.*.t_gen1_10 is a mean over generations 1–10, not a value at generation 10. SEEDT's purge happens in generation 1 (by the fecundity floor).

## 3. NITS

- §12: "`reviews/`: red-team review 1 and the responses". Reviews 1 and 2 are both shipped.
- §12: a comma is missing after `b28_score.py`.
- Prereg headers say "written from 08:56:38 / 09:30:58 / 10:03:05", which is 28, 28 and 22 s before the freeze commits. These are file-creation times, not writing times; say so, or drop them.
- §9 intro: "verified log-identical to the previous file before freezing (see each prereg)". The verifying logs are not shipped. Point to the code diff, which does establish it.
- Abstract: "about 220–550" mixes N 200 and N 50 at SD 0.05, and b31's N 100 SD 0.10 median is 69.5, not 52. State N for each figure.

## 4. Consistency summary (task 4)

- **Consistent with §9:** the header and version line, the §9 intro, §9a–d tables, the §12 simulator list (matching hashes and CRCs), and the provenance freeze times.
- **Inconsistent:**
  - §5 item 1 and §8, which retain the supply reading;
  - the abstract's "Reading" (unqualified N effect);
  - §10 Population size and One simple model (false after batch 34);
  - the epistemic box ("Seven… batches", "100 agents");
  - §2 (SD and background stated as fixed facts).

  Details are in M4.

## 5. Verdict

**Yes, material, but at the level of interpretation and wording. No registered verdict changes.**
- **Numbers:** all registered numbers and tables re-derive exactly, `numbers.txt` reproduces, the hashes and CRCs match, the simulators differ only by default-off options, and the timing is clean.
- **Interpretation:** the headline mechanism sentence in the abstract and §9d, "rate set mainly by the typical mutational step", is contradicted by the batch's own registered P-2 (M1). It is also confounded by the kernels' unmatched low-state equilibria (M2), and it is presented as the registered interpretation when it is not.
- **Release blockers:**
  - M1 and M2;
  - the false Limitations statements and the surviving supply reading (M4);
  - "N matters only conditionally" (M3) and "escape needs" (M5), which should be reworded as described.
- Minor items m1–m8 should be fixed in the same pass.
