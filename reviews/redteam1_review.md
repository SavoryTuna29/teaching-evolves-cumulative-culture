# Red-team review (first pass): "Teaching evolves more readily when culture is cumulative, and at high cost it arrives by stochastic escape into an absorbing state"

Reviewer: independent red-team pass 1. Date: 2026-12-03. Scope: `repo/paper.md` (draft 1), `paper.pdf`, `prereg/`, `repro/`.
I did not run the simulator and did not modify `./repo`. Helper scripts are in this directory:
- `rederive.py`: re-derives every number from the shipped `log.csv` files. It does not import any author scorer. Output is in `rederive_out.txt`.
- `dips.py`: post-crossing behaviour of t across batches.
- `mechanism.py`: chain length before take-off, a config audit, and imitator over-budget acquisition.
- `accounting_check.py`: a 40-line arithmetic check of one teaching event plus one life for a single parent. It has no population and no selection, and produces no run output.

I also ran the authors' `reproduce_numbers.py` on a scratch copy of `repro/`.

---

## Summary

**The numbers are sound.** Every headline number re-derives exactly from the shipped logs with independent code. Hashes match, the gates pass, and the deviation D1 is definition-neutral.

**The paper is still not ready.** The problems are in what the numbers are said to mean:
- **(a) An undisclosed simulator rule favours the main contrast.** Social-learning cost is capped at the trial budget, and every copied step is still received. That makes imitation nearly free in the non-cumulative world, which plausibly drives the central cumulative vs non-cumulative contrast.
- **(b) The mechanism's only evidence is misread.** The data contradict the stated reading.
- **(c) Two factual statements are false.** "3 LOW seeds ... fell back" and "imitation is cheaper per step" are both wrong.
- **(d) The conclusions about stochastic escape are pushed further than the design allows.** This applies to "delays rather than rules out", to "absorbing", and to the waiting time.

---

## MAJOR

### M1. Social-learning cost is capped at the budget, yet every copied step is received. This is undisclosed and confounds the cumulative vs non-cumulative contrast.
- **Location:**
  - paper §2 ("Social learning, before individual learning, paid in the learner's own trials"); Abstract.
  - `k3_sim.py` lines 82–91 and 128; the docstring at lines 13–18 says "budget permitting".
- **Problem:**
  - `transmit()` copies **every** usable step of the model and returns `cost * n`.
  - The caller then does `budget -= min(c, budget)`, and the learner keeps all copied steps even when `c > budget`.
  - So a learner who imitates a 210-step model pays 40 trials, not the nominal 105, and still receives ~190 steps.
  - This contradicts the simulator's own docstring ("each step is acquired ... budget permitting"). The paper does not disclose it.
- **Evidence (late generations 250–299, batch 20, from `transmitted` and `taught` in the logs; `mechanism.py`):**
  - TEVO_NC_K5: transmitted 199.9 per newborn, taught share 0.761. Imitators acquire about 89–201 steps each; my point estimate is ~190.
  - TEVO_NC_K20: imitators acquire about 80–99 steps each.
  - An enforced 40-trial budget at 0.5 trials per step allows at most 80 observed steps, i.e. ~72 acquired.
  - In the cumulative world the free copy is worth almost nothing. A 0.9-fidelity copy of a long chain has a usable prefix of ~9 steps, and the learner has 0 trials left to refill gaps.
  - In the non-cumulative world, imitating a taught model gives almost the full repertoire for at most 40 trials. That is roughly 5 steps of individual learning forgone. Teaching, meanwhile, costs the parent K_T·t of fecundity.
  - So the free-ride helps non-teachers only in the non-cumulative world. That is exactly the direction of P-1, P-2 and batch 22's P-2.
- **Why material:**
  - The headline is a cumulative vs non-cumulative comparison.
  - Part of the non-cumulative world's failure to evolve teaching may come from this implementation choice rather than from "cumulativeness".
  - I could not quantify how much without running the simulator, which the rules forbid.
- **Fix:**
  - Disclose the rule in §2 and in the prereg-deviation record. The docstring disagrees with the code.
  - Run a pre-registered ablation where copying stops when the budget is exhausted (or where cost is charged per step acquired up to the budget). Report P-1 and P-2 under it.
  - Until then, qualify the abstract: "in a model in which over-budget social learning is free".

### M2. The data contradict the evidence offered for the mechanism.
- **Location:** §5, "Candidate mechanism": "Under imitation and drift in t, the transmissible chain lengthens slowly (score about 56 just before take-off, against about 32 early [T.HIGH.score_before_takeoff])"; also `b22_RESULTS.md`.
- **Problem:**
  - `score_before_takeoff` is the mean score over the 5 generations just before t first exceeds 0.5. By then t is already 0.2–0.46 and teaching has started lengthening the chain.
  - The number therefore measures the take-off itself, not a slow lengthening that comes before it.
- **Evidence (`mechanism.py`):**

  Seeds with take-off at generation ≥ 100, aligned on the take-off generation:

  | Offset (generations) | Batch 22 (n = 33): t / score | Batch 24 (n = 81): t / score |
  |---|---|---|
  | −100 | 0.080 / 34.4 | 0.072 / 35.5 |
  | −50 | 0.072 / 35.2 | 0.074 / 35.4 |
  | −20 | 0.080 / 35.6 | 0.085 / 35.8 |
  | −10 | 0.124 / 37.2 | 0.129 / 37.1 |
  | −5 | 0.210 / 44.4 | 0.225 / 46.5 |
  | −1 | 0.461 / 74.2 | 0.453 / 73.1 |

  - Seeds that never crossed 0.5 have score 32.3 at generations 0–20, 35.3 at 100–149 and 35.4 at 250–299.
  - So the chain is flat at ~35 in every seed until ~10 generations before take-off. It rises only together with t.
  - The 32 → 35 rise happens in all seeds in the first ~100 generations. It does not distinguish later escapers.
- **Reading the data support instead:**
  - a drift spike in t comes first, about 10–20 generations before crossing;
  - that spike then lengthens the chain;
  - positive feedback takes over from there.

  This is still a positive-feedback story, but it is not "the chain lengthens slowly first".
- **Fix:** Rewrite the mechanism bullet. Report the aligned trajectory above, or drop the 56-vs-32 comparison.

### M3. False statement: "3 LOW seeds crossed 0.5 and fell back".
- **Location:**
  - §4: [T.LOW_ever_crossed_0.5]. The label's value (3) is correct; the interpretation is wrong.
  - Repeated in `b22_RESULTS.md` and used as the stated basis of the batch 24 prereg.
- **Evidence:**
  - The 3 LOW seeds first crossed 0.5 at generations 290, 291 and 298, i.e. inside the 250–299 readout window. They are late take-offs whose window mean is still below 0.3. They did not fall back.
  - The 2 MID seeds (_b22s068, _b22s095) are also take-offs at generations 280 and 279.
  - Across all 48 crossers in batch 22 K60, only 1 seed ever dipped below 0.5 after its first crossing. Its minimum was 0.48.
  - In batch 24, 0 of 90 escapers ever dipped below 0.5 after crossing. The lowest post-crossing t was 0.501.
- **Impact:**
  - The correct fact strengthens the absorption finding.
  - But the paper reports a non-event as an observation, and that non-event motivated a confirmatory batch.
- **Fix:**
  - Replace with: "3 LOW and 2 MID seeds took off inside the readout window (generations 279–298); no seed that crossed 0.5 fell back."
  - Add an erratum note to `b22_RESULTS.md`, and note in the paper that the b24 prereg's basis misdescribed this.

### M4. Abstract: imitation is described as "cheaper per step". In the model it is 5× more expensive per step for the learner.
- **Location:** Abstract, "Culture" bullet: "Otherwise it imitates a successful adult, which is cheaper per step but less faithful."
- **Evidence:** `C_I = 0.5` trials per step for imitation vs `C_T = 0.1` for teaching (`k3_sim.py` lines 38–39; paper §2).
- **Problem:** For the learner, teaching is both more faithful and cheaper. Its only cost is the parent's fecundity (K_T·t).
- **Fix:** For example: "Otherwise it imitates a successful adult, which costs the parent nothing but is less faithful and slower for the learner." With M1, also note that the imitation cost is capped at the budget.

### M5. The interpretation goes beyond the design: "stochastic escape into an absorbing state", "delays rather than rules out", the waiting time, and the non-cumulative comparison at K60.
- **Location:** title, Abstract ("So the split is not stable bistability ... median waiting time of about 380 generations"; "Reading: ... delays teaching rather than ruling it out"), §5, §6.

**1. The waiting time depends on population size and gene noise, but this is not said.**
- Escape is a drift event: a spike in mean t from ~0.08 to 0.5 within ~20 generations (M2).
- In larger populations, drift-driven escape over a selective barrier typically becomes much rarer.
- So "delays rather than rules out" and "median ~380 generations" are specific to N = 100, SD_T = 0.05, founders at t = 0.1 and D = 300.
- `b22_RESULTS.md` itself suggests testing population size. §6 lists "100 agents" but not this consequence.
- Fix: say "at N = 100" in the abstract and the reading, and state the expected N-dependence.

**2. "Not bistability" is a false dichotomy.**
- The LOW state is a selective attractor: t sits at mutation–selection balance, ~0.07–0.08, below the founder value of 0.1.
- Noise-driven escape from it to a stable HIGH state is the ordinary behaviour of a bistable system with metastability.
- The data show that LOW is metastable at N = 100 on this horizon. They do not show the absence of two attractors.
- The registered interpretation was applied as registered, but the paper should not present "escape" and "bistability" as exclusive.
- Fix: "the LOW state is metastable (finite escape time at N = 100); HIGH was never left within 1000 generations".

**3. "Absorbing" holds only within the horizon tested.**
- It rests on 0 of 90 losses within ≤ 1000 generations (I verified this is even stronger than P-2: no post-crossing dip below 0.5).
- Fix: write "never lost within 1000 generations", not "absorbing" without qualification.

**4. Is the non-cumulative comparison at K60 fair?**
- *At a matched horizon, yes.* At 300 generations, cumulative K60 is 43/100 HIGH, and 48/100 crossed 0.5. Non-cumulative K60 is 0/100, and its maximum t over all 100 × 300 seed-generations is 0.146.
- *But the run lengths are asymmetric.* The cumulative world was run to 1000 generations and reinterpreted as "delayed, not ruled out"; the non-cumulative world was not.
- The same reasoning could apply to the non-cumulative world: its LOW state may also be metastable with a longer wait.
- "Non-cumulative populations never evolved teaching (0/100)" must say "within 300 generations".
- The comparative reading "more likely to evolve" should be "more likely within 300 generations". "Faster" is supported by P-2, at K5.
- M1 applies to this comparison too.

**5. Generality.**
- The provenance box and §6 hedge well.
- But the title and the abstract's "Reading" state the result as a general relation ("cumulative culture makes teaching both more likely and faster to evolve").
- Fix: keep "in this model" in the title or subtitle.

---

## MINOR

### m1. The abstract overstates "not in the non-cumulative one" at K_T 20.
- Per-seed t_late in TEVO_NC_K20 ranges from 0.118 to 0.822.
- 6 of 20 seeds are above 0.3, and 2 are above 0.6 (0.656 and 0.822).
- The arm mean is still rising: 0.248 at generations 200–249, 0.276 at 250–299.
- §3's "stays rare" is fair; the abstract's "not" is not.
- Fix: "and far less (mean 0.28; 2/20 seeds above 0.6) in the non-cumulative one".

### m2. The exploratory K60 contrast hides its sign split.
- X.b20.K60.cum_minus_nc is +0.205 [+0.069, +0.361], but `pos` = 10/20 and the median difference is −0.002.
- The mean is driven by 5–7 seeds.
- Fix: report "10/20 seeds positive".

### m3. "7 of 20 evolved teaching (t_late 0.20 to 0.91)" uses an ad hoc ≥ 0.2 cut.
- Under the registered batch 22 bands, batch 20 K60 is 5 HIGH, 15 LOW and 0 MID. The values 0.202 and 0.219 are probably take-offs inside the readout window, as in M3.
- The batch 22 prereg's basis says "Only 2 of 20 were between 0.3 and 0.6". In fact **0** were.
- Fix: correct this in the paper's account and add an erratum note.

### m4. Survival curve shape.
- The per-capita hazard per 100 generations is 0.09, 0.15, 0.18, 0.27, 0.17, 0.24, 0.21, 0.22, 0.33, 0.17.
- It is lower for the first ~100–200 generations (a lag), then roughly 0.2 per 100.
- "Roughly steady" is acceptable only after the lag.
- `b24_RESULTS.md`'s "about 10% of seeds per 100 generations at first, then more slowly" is wrong in per-capita terms: the hazard rises. The absolute drops are 9, 14, 14, 17, 8, ... points.
- For reference:
  - an exponential fit with censoring gives a median of 348;
  - the median among escapers only is 337;
  - survival first falls to ≤ 0.5 at generation 376.

### m5. The explanation of the imitation plateau is incomplete, and IMIT_NC is dropped from the table.
- §3 says imitation plateaus at ~35 because "copying errors break a chain".
- IMIT_NC has no chains, yet it plateaus at 44.1 (K.cells.score_late.IMIT_NC). The per-step trial cost of imitation is at least as important.
- The IMIT_NC column is in `b20_RESULTS.md` but missing from the paper's table.
- Fix: restore the column and soften the explanation.

### m6. Provenance of the freeze can only be partly verified.
- **Not verifiable:** the freeze commits (21413e9, a0a760d, 06fdae8) are in the authors' private repository. The runner logs have times but no dates.
  - For batches 20 and 22, the commits the pool checked out (ad152f61…, 9d81878e…) are not the stated freeze commits, and they change mid-batch.
  - Only batch 24's first checkout (06fdae89) equals its freeze commit.
  - No smoke-test outputs are shipped.
- **Mitigation, verified:**
  - Every run's `config.json` has `code_crc32` = 3445299262, which equals the CRC32 of the shipped `k3_sim.py`. So all scored runs used the frozen simulator.
  - All consts match the arm, with 0 mismatches in my config audit.
  - Run start times follow the stated freeze times in all three batches: 05:17 > 04:54, 06:42 > 06:21, 07:33:28 > 07:33:27.
  - Scoring times follow the last job: 06:20:23 > 06:19:41, 07:31:50 > 07:30:35, 07:51:39 > 07:50:44.
- **Note:** `reproduce_numbers.py` does not hash-check the three prereg `.md` files. I checked them: all match their registered hash in LF-normalised form.
- **Fix:**
  - Ship the freeze-commit diff or `git log` for the research repository, or state that the commits are unverifiable.
  - Add the prereg `.md` files to `REG`.

### m7. The trajectory analysis has weak tests.
- "Indistinguishable over the first 20 generations" is a weak test of predetermination when take-off happens around generation 131. The aligned analysis in M2 is more informative.
- The take-off median and the 10–90% range are conditional on being HIGH by generation 300, so they are right-censored and biased early. Say so.
- §2 omits that t is clipped to [0, 1]. Clipping at 0 sustains the LOW-state background of t ≈ 0.07–0.08, i.e. ~7% of newborns are still taught. That background is the substrate for escape and should be described.

### m8. Check the related-work characterisation of Nakata & Takezawa (2023).
- The paper describes them as showing "teaching and cumulative knowledge co-evolve in agent-based models".
- Their model studies conditions under which teaching time, traded against innovation, promotes cumulative cultural evolution, with task difficulty as a moderator. The prereg's G25 summary says the same.
- "Co-evolve" suggests an evolving teaching trait, which I could not confirm from the abstract.
- Fix: rephrase to match the paper.

---

## NITS

- **n1.** `repro/numbers.txt` records `"match": "raw"` for b20_score.py, readout_guard.py, b22_score.py and b24_score.py. The shipped bytes match only in LF-normalised form; my rerun reports `"lf"`. So `numbers.txt` was generated from differently encoded files. All other values are identical.
- **n2.** Label problems:
  - "43 ... 55 without, 2 in between [B.P-1.*]": B.P-1 has no LOW field. Cite B.modes.TEVO_K60.*.
  - "P-3b" in the P-3 row lacks the `K.contrasts.` prefix.
  - "about 32 early" in §5 is unlabelled; it is T.HIGH.score_early.
  - The pilot numbers in §2 ("at K_T 20 ... only in the cumulative world; at 60, in neither") are unlabelled. They come from the prereg.
  - "Agree within sampling error" (0.43 vs 0.36) states no test. A two-proportion z is 1.01; give it.
- **n3.** The Kirby, Cornish & Smith (2008) title is truncated. The full title adds ": An experimental approach to the origins of structure in human language".
- **n4.** "Near-universal teaching" for HIGH: the band is > 0.6. The observed HIGH t_late is ~0.85–0.92, which is fine, but say so.
- **n5.** D1 is definition-neutral. The frozen code already branches on `len(done) > 50`, which only makes sense for a censored population median. +inf censoring gives 378.5. A median over escapers only would give 337.0, and the paper rightly does not use it.
- **n6.** `b22_trajectory.py` uses `if g` (a take-off at generation 0 would count as none). This has no effect here.
- **n7.** The P-4 bootstrap CI depends on RNG stream order. The authors use one shared stream across contrasts and get [0.144, 0.444]. A fresh seed per contrast gives [0.149, 0.442]. The difference is immaterial.

---

## Task-by-task record

### 1. Independent re-derivation (`rederive.py`; no author scorer imported)

| Item | Paper | Re-derived | Status |
|---|---|---|---|
| B20 P-1 | +0.635 [+0.536, +0.718], 20/20 | 0.6346 [0.5363, 0.7182], 20/20 | ✓ |
| B20 P-2 | +0.611 [+0.568, +0.650], 20/20 | 0.6106 [0.5684, 0.6509], 20/20 | ✓ (CI differs only in the 4th decimal; RNG stream order) |
| B20 P-3a / P-3b | +166.9 / +26.6 | 166.887 / 26.640 | ✓ |
| B20 P-4 | 0.285 [0.144, 0.444] | 0.2852 [0.149, 0.442] | ✓ (stream order) |
| B20 cells table (all 18 cells) | as printed | t_late, t50 and score_late identical to 4 decimal places | ✓ |
| B22 modes K60 | LOW 0.55, MID 0.02, HIGH 0.43; histogram 51, 2, 2, 1, 1, 0, 1, 1, 29, 12 | identical | ✓ |
| B22 non-cumulative K60 | all in lowest bin | 100 in lowest bin; max t_late 0.098 | ✓ |
| B22 K45 / K75 shares | 0.86 / 0.10 | 0.86 / 0.10; histograms identical | ✓ |
| B22 P-2 | +0.43 [+0.34, +0.53] | identical | ✓ |
| B22 score by mode | 185 vs 36 | 185.24 vs 36.12 | ✓ |
| B24 shares at 300 / 600 / 1000 | 0.63/0.01/0.36; 0.32/0.01/0.67; 0.10/0.01/0.89 | identical | ✓ |
| B24 P-1 | +0.53 [+0.43, +0.63] | identical | ✓ |
| B24 fall-backs | 0 | 0 (also 0 from 600 to 1000 and from 300 to 600) | ✓ |
| B24 survival curve | 1.00 … 0.10 | identical at all 21 points | ✓ |
| B24 median waiting time | 378.5 | 378.5 | ✓ |
| B24 escapers / crossed then LOW | 90 / 0 | 90 / 0 | ✓ |
| T.* | 0.078 / 0.079; 32.4 / 32.3; 131 [46, 241]; 56; 3 | identical | ✓ numbers; ✗ interpretation of "3" (M3) and of "56" (M2) |
| X.* | per-seed values, 7, +0.21 [+0.07, +0.36] | identical; pos = 10/20 is not reported in the paper | ✓ (m2) |

`reproduce_numbers.py` on a scratch copy reproduces `numbers.txt` byte for byte, apart from the hash "match" form (n1). The frozen b24 scorer exits with rc = 1, as reported.

### 2. Prereg conformity

- **Hashes:** all registered files match: the scorers, simulator, mancheck script, specs, queues, and the three prereg `.md` files (LF form).
- **Timing:** freeze times precede the runs (m6).
- **Rules applied as registered:**
  - Batch 20: HIT = CI excludes 0; P-3 needs both parts; P-4 needs CI upper < 0.2.
  - Batch 22: P-1 conjunction and P-2 paired bootstrap.
  - Batch 24: P-1 bootstrap and P-2 ≤ 1 fall-back.
- **Exploratory material is labelled:** K45/K75, the trajectory analysis and X.* are all marked exploratory.
- **D1 is definition-neutral** (n5).
- **Misstatements in the prereg bases:**
  - the b22 basis: "2 of 20 between 0.3 and 0.6" (m3);
  - the b24 basis: "3 seeds crossed 0.5 and fell back" (M3).

### 3. Model description vs `k3_sim.py`

Accurate:
- vertical teaching by the genetic parent with probability t_parent;
- fidelities 0.99 and 0.9; costs 0.1 and 0.5 trials per step;
- only the usable prefix is transmitted in the cumulative world;
- best-of-3 oblique imitation;
- fecundity = score + 1 − K_T·t, floored at 0.01;
- Wright–Fisher parent sampling;
- asexual inheritance of t with SD 0.05; founders at t = 0.1;
- non-cumulative world: random unknown step and count score.

Discrepancies or omissions:
- the budget cap with free receipt (**M1**);
- "cheaper per step" (**M4**);
- clipping of t (m7).

My accounting check confirms that the TFIX plateau at ~200 is consistent with the code: gap-refill variance at a 40-trial budget.

### 4. Overclaims

See M5, M2, m1, m4. In short:
- "More likely and faster in this model": supported at K5 and K20, and at K60 within 300 generations, subject to M1.
- "Stochastic escape into an absorbing state" and "delays rather than rules out": valid at N = 100 within 1000 generations only.
- The mechanism's evidence is misread.
- The K60 non-cumulative comparison is fair only at a matched 300-generation horizon.

### 5. Labels

- Every bracketed label exists in `numbers.txt`, or names a parent of listed subkeys, and its value supports the printed number.
- The exceptions are the issues in n2, plus the interpretive misuse of T.LOW_ever_crossed_0.5 (M3) and T.HIGH.score_before_takeoff (M2).

### 6. References (web lookup)

All 9 references are correct in authors, year, venue, volume and pages or article number:
- Caro & Hauser 1992, QRB 67:151–174
- Castro & Toro 2004, PNAS 101:10235–10240
- Castro & Toro 2014, JTB 347:74–83 (doi:10.1016/j.jtbi.2014.01.006)
- Fogarty, Strimling & Laland 2011, Evolution 65:2760–2770
- Kirby, Cornish & Smith 2008, PNAS 105:10681–10686 (title truncated, n3)
- Kline 2015, BBS 38:e31
- Lewis & Laland 2012, Phil Trans R Soc B 367:2171–2180
- Nakata & Takezawa 2023, Sci Rep 13:20986

Only the characterisation of Nakata & Takezawa should be checked (m8).

---

## Verdict

**MATERIAL issues exist. The paper is NOT ready to publish.**

- **M1 is material.** An undisclosed simulator rule makes over-budget imitation free. It plausibly inflates the headline cumulative vs non-cumulative difference, and it contradicts the code's own documentation. At minimum it must be disclosed and qualified. Ideally the contrast is re-tested with a pre-registered ablation.
- **M2–M4 must be corrected before release:**
  - M2: the misread mechanism evidence;
  - M3: the false "fell back" observation;
  - M4: the false "cheaper per step".
- **M5's scope qualifiers are required:** N = 100, within the horizon, and the matched horizon for the non-cumulative comparison.

The confirmatory numbers themselves are reproducible and were scored as registered.
