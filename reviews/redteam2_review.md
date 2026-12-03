# Red-team review (second and final pass): "In an agent-based model, teaching evolves more readily when culture is cumulative, and at high cost it arrives after a waiting time"

Reviewer: independent red-team pass 2. Date: 2026-12-03. Scope: `repo/paper.md` (draft 2), `paper.pdf`, `prereg/`, `repro/`, `reviews/`.

**What I did and did not do**
- I did not run `k3_sim.py` or `k3_sim_b20.py` in any form, and I did not modify `./repo`.
- I ran `reproduce_numbers.py` (and through it the scorers, `mancheck.py` and `analysis/*.py`) on a scratch copy of the repo.
- Helper scripts are in this directory. None of them imports author code:
  - `rederive2.py`: independent re-derivation of batches 27, 28 and 28b and all R.* numbers from the shipped `log.csv` files. Output in `rederive2_out.txt`.
  - `labels_check.py`: checks every bracketed label in `paper.md` against `numbers.txt`.
  - `boot_fragility.py`: how robust the reversed batch 28 contrasts are (bootstrap-seed sweep and Fisher exact tests).
  - `aligned_corrected.py`: the aligned pre-take-off trajectories under the corrected rule (batch 27 block B and batch 28). Output in `aligned_corrected_out.txt`.
- I checked `paper.pdf` against `paper.md`; they match (draft 2).

---

## Summary

**The numbers are sound.**
- Every batch 27, 28, 28b and R.* number I checked re-derives exactly from the shipped logs.
- All 48 registered hashes match a shipped file.
- All 153 run configs record the expected `code_crc32`, `STRICT_BUDGET`, `N`, `K_T` and `CUM`.
- `reproduce_numbers.py` reproduces `numbers.txt` exactly, except for the hash-"match" field (see m1).

**The bug is handled correctly.**
- The corrected rule is implemented as described, for both channels.
- The diff between the two simulator files is minimal and guarded, so `STRICT_BUDGET 0` plausibly reproduces the old logs.
- The paper leads with the corrected numbers in the title, abstract, §3 and §7, and calls the old rule a bug.

**What is left is text.** One factual statement about batch 27's own table is wrong, and a related corrected-rule result is left out (M1). Several provenance and interpretation claims about batches 28/28b go further than the files support (m2–m4). Some review-1 responses are claimed as fixed but are not, or only partly (m1, m5, n1). **None of this needs new runs.**

---

## MAJOR

### M1. "The cumulative arms barely moved" is false for K_T 60. The corrected-rule K_T 60 split is not reported, and the abstract still gives the buggy-rule split.
- **Location:** §3 "Why the bug mattered" ("The cumulative arms barely moved"); §3 P-4 bullet; Abstract ("which mostly helped non-teachers in the non-cumulative world"; "At 300 generations, cumulative populations split: 43 HIGH, 55 LOW and 2 MID"); §2 "Direction of the bias".
- **Evidence (`rederive2_out.txt`, which matches S.cells.*):**
  - Cumulative K_T 60, t_late: 0.29 under the bug (batch 20) vs **0.61** corrected (batch 27). Score: **74 vs 134**.
  - That change in t (+0.33) is as large as the non-cumulative K_T 20 change the paper highlights (+0.35). The paper's own cell table shows it.
  - Under batch 22's registered bands, batch 27 block A cumulative K_T 60 is **6 LOW, 1 MID, 13 HIGH** (HIGH share 0.65); 14 of 20 seeds crossed 0.5. The paper reports bands only for batch 20 (5/15/0), even though P-4 is in a table that leads with batch 27.
  - Other corrected-rule N = 100 estimates of the HIGH share at 300 generations are 0.40 (batch 27 block B, 50 seeds) and 0.40 (batch 28 N100, 30 seeds). The buggy-rule estimates are 0.43 (batch 22) and 0.36 (batch 24).
  - So block A's 13/20 is probably partly sampling: P(X ≥ 13 | Bin(20, 0.4)) = 0.021, and Fisher's test vs block B gives p = 0.07. Either way, the paper cannot say the cumulative arms "barely moved" while its own table shows the largest change in t of any cell.
- **Why material:** the paper's account of the bug is that it "mostly helped non-teachers in the non-cumulative world" and left the cumulative world alone. One of its own corrected cells contradicts that, and the paper does not say so.
- **Fix:**
  - Replace "The cumulative arms barely moved" with: "the cumulative K_T 5 and K_T 20 cells barely moved. Cumulative K_T 60 rose from 0.29 to 0.61 (13/20 HIGH under the registered bands, vs 5/20). The 1000-generation runs (batch 27 block B: 0.40 HIGH at 300; batch 28 N100: 0.40) do not show a comparable shift, so this is at least partly seed sampling."
  - Add the batch 27 bands to the P-4 bullet.
  - In the abstract's threshold bullet, label 43/55/2 as "original rule", or add the corrected-rule HIGH shares at 300 (block A 0.65; block B 0.40).

---

## MINOR

### m1. Response n1 is claimed fixed but is not: `numbers.txt` still records the wrong hash-match form.
- **Location:** `repro/numbers.txt`, lines 3–4, 9, 17–18, 20–21, 28 and 31–34. The response says "n1: `numbers.txt` is regenerated from the shipped files."
- **Evidence:**
  - Re-running `reproduce_numbers.py` on a byte-exact copy gives `"match": "lf"` for 12 files where `numbers.txt` says `"raw"`: b20/b22/b24/b26/b27/b28/b28b_score.py, readout_guard.py and the b20/b22/b24/b26 prereg `.md` files.
  - My own hash audit agrees: those shipped files match only in LF-normalised form.
  - Every other line is identical.
- **Fix:** regenerate `numbers.txt` from the shipped tree, or correct the response.

### m2. The claim that batch 28b was added "before any batch 28 output was seen" cannot be verified, and the logs make it doubtful for the freeze.
- **Location:** §8 ("added … after batch 28 was frozen, and before any batch 28 output was seen"); `prereg/b28b_k3_popsize_nc.md` ("No batch 28 output had been seen when this was written").
- **Evidence (PIT clock):**
  - Batch 28 prereg written from 08:37:07. First batch 28 jobs started 08:37:46 (msi) and 08:37:50 (PIT).
  - Batch 28b prereg written from **08:38:59**.
  - The first batch 28 job finished at **08:39:11** (N50 block 0, which escaped early), only 12 s later. More finished at 08:40:07 and 08:40:55 (N50 ×3 and N200 blocks 0–1).
  - Batch 28b's runs started at 08:41:06 (PIT), 11 s after the PIT batch 28 queue finished. Its msi jobs started at 08:45:23, after the msi batch 28 jobs ended (08:45:12).
  - No freeze time or commit is recorded anywhere for batch 28b (nor for 26, 27 or 28; see m6). In 12 s an agent would have had to write the prereg, run the 4-job smoke test and mancheck, hash and commit. So the freeze almost certainly came after batch 28 output existed on disk.
  - The msi pool for batch 28b also switched to a new commit (b3af8719) at 08:46:58, after batch 28 was scored (08:45:33).
- **Mitigation:** the 28b predictions are about the non-cumulative arm, which never escapes in any batch. P-2's note and its 0.50 prior read like genuine uncertainty about N200. So the risk of outcome-dependent design is low.
- **Fix:** write what the files support: "the 28b prereg text was begun before any batch 28 job had finished; its freeze time is not recorded, and 5 of 9 batch 28 jobs had finished before 28b's runs started." Ship the 28b freeze commit time if it exists.

### m3. Batch 28: the reversal is reported plainly, but the reading departs from the registered interpretation, and some wording overclaims.
- **Location:** §8 bullets; Abstract population-size bullet; §5 mechanism step 1; §9.
- **What is fine:**
  - Both primaries are labelled "miss (reversed)" in §8 and in the abstract ("Contrary to our registered prediction").
  - P-1 is robust: −0.30 [−0.50, −0.10]. Its CI excludes 0 for 200/200 bootstrap seeds; Fisher two-sided p = 0.010.
- **Problems:**
  1. **Registered interpretation not followed or flagged.** The b28 prereg fixed in advance: "P-1 miss: paper 10 states that escape was insensitive to N over 50–200." The paper instead states that escape speeds up with N. The data support the directional reading for N50 vs N200, but the switch from the registered interpretation should be stated, and the directional claim labelled as an unregistered (two-sided, post hoc) reading.
  2. **P-2 is borderline.** N100 vs N200 is 22/30 vs 28/30: −0.20 [−0.40, −0.03]. Fisher two-sided p = 0.080, and some bootstrap seeds give an upper bound of 0.00 (my seed 779). "Reversed" is too strong for P-2 alone.
  3. **The N = 100 waiting time is noisy, and the paper has two corrected-rule estimates.** Batch 28 N100: median 340.5, HIGH at 1000 = 0.73. Batch 27 block B: median 448.5, HIGH = 0.84 (Fisher p = 0.26 for the HIGH shares). Pooled over 80 seeds: median 399.5.
     - The abstract gives "450 under the corrected rule" and then "341 at N = 100" with no reconciliation.
     - §7 places 448.5 next to batch 24's 378.5, which implies the correction lengthened the wait. Batch 28 N100 (340.5) gives no support for that.
  4. **"That rules out the simplest drift-over-a-barrier account"** (§8) is stronger than §9's "we cannot separate selection on rare lineages from drift". With a fourfold range of N, 30 seeds per arm and one robust contrast, "is inconsistent with" is the defensible wording.
  5. **"'Delayed, not ruled out' does not depend on small populations"** (§8 heading). N = 200 is still a small population, and the Lande-type concern is about large N. §9 says this correctly; §8's heading does not. Use: "is not specific to N = 100 (within N 50–200)".
- **A supporting observation the authors could use (`aligned_corrected_out.txt`):**
  - The flat-then-sharp pre-take-off pattern of §5 replicates under the corrected rule.
  - The final rise is sharper at larger N. Mean t 10 generations before take-off is 0.181 (N50), 0.117 (N100) and 0.092 (N200).
  - That fits a faster, selection-driven sweep in larger populations. It is exploratory and should be labelled so.
- **Fix:**
  - State the departure from the registered interpretation.
  - Report P-2 as "reversed in sign, CI upper −0.03, exact p = 0.08".
  - Give both N = 100 corrected estimates (or the pooled median of 399.5).
  - Soften "rules out" and the §8 heading.

### m4. Batch 27 P-1: the K_T 20 contrast is carried by 7–8 non-cumulative seeds, the median paired difference is about 0, and the non-cumulative mean is still rising.
- **Location:** Abstract K_T 20 bullet; §3 table and bullets.
- **Evidence:**
  - Paired cumulative − non-cumulative t_late: mean +0.283, but **median +0.007**.
  - All 20 cumulative seeds are 0.89–0.92. Of the non-cumulative seeds, 12 are 0.90–0.92 (7 of them above their cumulative partner), 1 is at 0.60 and 7 are at 0.11–0.17.
  - "Positive in 13/20" therefore counts several differences of about 0.01.
  - The non-cumulative arm mean rises from 0.564 (generations 200–249) to 0.621 (250–299). At this horizon the contrast is partly a waiting-time difference.
  - Review 1 asked for exactly this kind of reporting for batch 20 (m1, m2), and the authors accepted it.
- **Fix:** add "median paired difference +0.01; in 12/20 seeds teaching reached the same level in both worlds; the non-cumulative mean was still rising (0.56 → 0.62)". "More reliably and sooner" is then the accurate summary, and the paper already uses it.

### m5. Several review-1 responses describe text that is not in draft 2.
- **M2 response:** says the mechanism is "rewritten: a drift spike in t, then positive feedback (§5)". §5 now says "more plausibly selection amplifying a rare lineage … than pure drift". The response predates batch 28 and was not updated.
- **M5 response:** says "'at N = 100' is in the abstract". The abstract's waiting-time bullet ("about 380 generations, or 450") does not state N. Only the provenance box says "100 agents".
- **m1 response:** says "§3 gives the range and the rising mean". §3 gives the batch 27 range, but neither the batch 20 range (0.118–0.822) nor the rising mean (0.248 → 0.276). The labels R.b20.K20_nc.min/max/mean_200_249 are computed but never cited.
- **m6 response:** says "§8 states that the freeze commits are private". It is §9.
- **m8 response:** says "§1 and §9". It is §1 and §10.
- **Fix:** update `reviews/redteam1_responses.md`, and add "at N = 100" to the abstract's waiting-time bullet.

### m6. The provenance claims for batches 26–28b are not checkable from the repository.
- **Location:** §9 Provenance ("the run start times in the runner logs follow the prereg freeze times"); `prereg/README.md`.
- **Evidence:**
  - Freeze times or commits are given only for batches 20/22/24 (`prereg/README.md`) and for 27 (9dbc45a, but only in the response and the addendum, with no clock time).
  - For 26, 28 and 28b there is only a "written from" clock read.
  - Batch 26 was "written from 07:56:23", and its first run started at **07:56:28**, 5 s later.
  - `prereg/README.md` is stale. It lists three batches and says "Host for all scored runs: msi", but batches 26 and 27 ran on PIT and 28/28b on PIT and msi.
- **Fix:**
  - Give the freeze commit and clock time for 26, 27, 28 and 28b, or say they are unverifiable.
  - Restrict the §9 claim to the batches it can be checked for.
  - Update `prereg/README.md`.

### m7. The shipped simulator defaults to the buggy rule.
- **Location:** `repro/k3_sim.py` line 48 (`STRICT_BUDGET = 0`); §2 "Reproducibility"; §11.
- **Problem:**
  - Anyone who runs `k3_sim.py` without `--set STRICT_BUDGET=1` gets the bug.
  - The paper calls that rule a bug, not an alternative, but does not say it is the default. The file cannot change without breaking its registered hash.
- **Fix:** state in §2, §11 and the README that the default is 0 (kept for byte-reproducibility of batches 20–26) and that the intended model needs `--set STRICT_BUDGET=1`.

### m8. The batch 22–26 results stay under the bug. They are flagged, but no argument is given for why they should transfer.
- **Location:** §4 header note; §9.
- **Assessment:** the flagging is adequate:
  - §4 has an italic caveat;
  - §9 says only the K_T 60 contrast and the waiting time were re-checked;
  - the abstract heading says "original rule; checked under the corrected rule by batch 27".
- **What could strengthen it (my checks):**
  - **The cap rarely binds before take-off.** The over-80-step cap matters only when an imitated model knows more than 80 usable steps. In the pre-take-off LOW state (t ≤ 0.2), the population's best chain exceeded 80 in only 8.0% (batch 24), 7.1% (batch 27 block B) and 8.1% (batch 28 N100) of generations.
  - **The calibration arms never reach the cap.** Imitation-only arms have a maximum chain of at most 62 under both rules, so the §3 statement "their imitated models never know more than 80 steps" is correct.
  - **The aligned trajectories replicate under the corrected rule** (`aligned_corrected_out.txt`; batch 27 block B: t / score 0.073/35.0 at −100, 0.123/35.9 at −10, 0.468/72.5 at −1).
- **Fix (optional):** add one sentence with these three checks as exploratory support, labelled.

---

## NITS

- **n1. Labels that exist but do not exactly support their sentence.**
  - "The non-cumulative world never escaped at N = 50 or 200 [U.contrasts.P-3]": P-3 counts HIGH at 1000. "Never escaped" is U.reported.nc_N*.escaped.
  - "No population that took off lost teaching [E.P2.fallback]": E.P2.fallback counts HIGH at 300 and not HIGH at 1000. "Took off" corresponds to R.crossers.b24.*.
  - Also, under the corrected rule some crossers did dip below 0.5 afterwards (minimum post-crossing t 0.493 at N50 and 0.484 at N100), although none fell back.
- **n2. Unlabelled numbers:**
  - §2 "t ≈ 0.07–0.08" and "about 7%" (I find 0.073–0.074 at generations 100–149 in batch 28);
  - §3 "Two LOW seeds at 0.20 and 0.22" (X.b20.K60.per_seed.values);
  - §6 "about 380" and §7 "378.5" (E.median_escape);
  - §5 "from about 0.08 towards 0.2" (R.aligned.*).
- **n3. Rounding.** The abstract gives 542.5 → 543 and 340.5 → 341, while §8 prints 542.5 and 340.5. Use one convention.
- **n4. "Byte for byte".** `STRICT_BUDGET 0` can reproduce the batch 20–26 `log.csv` files only. `config.json` differs (`code_crc32` 4288399402 vs 3445299262, plus the added `STRICT_BUDGET` key). Say "logs".
- **n5. Batch 27 prereg (frozen, so note only in the paper).**
  - The smoke result says "8 differ pairs". `mancheck_b27.json` has 7, and the results note says 7.
  - Block B is described as "at smaller N" but runs at N = 100 (it means fewer seeds).
- **n6. Unpaired comparison.** §3 "Removing the free copy raised non-cumulative K_T 20 teaching from 0.28 to 0.62" compares different seeds across batches. Add "(unpaired)", as `b27_RESULTS.md` does.
- **n7. Lande citation.** The citation is correct (see References). The characterisation fits: Lande models a drift-driven shift of a trait mean between adaptive peaks. Applying it to a gene whose LOW state sits at a clipping boundary plus mutation balance is an analogy; one clause saying so would help.

---

## Task-by-task record

### 1. Responses to review 1

| Item | Status | Note |
|---|---|---|
| M1 bug | **Fixed** | Disclosed in the abstract and §2; batch 27 pre-registered; paper leads with corrected numbers. Residual: M1 here, m7. |
| M2 mechanism evidence | **Fixed** | Aligned table present (re-derives exactly); 56-vs-32 comparison withdrawn. Response text stale (m5). |
| M3 "fell back" | **Fixed** | §4 corrected; errata appended to `b22_RESULTS.md` and `b24_RESULTS.md` (verified). |
| M4 "cheaper per step" | **Fixed** | Abstract now says "five times slower per step for the learner". |
| M5 scope | **Mostly fixed** | Title has "In an agent-based model"; "absorbing" removed (grep: 0 hits); metastability wording used; batch 26 closes the horizon asymmetry; N varied. "At N = 100" is missing from the abstract's waiting-time bullet (m5). §8 overreaches (m3). |
| m1 | **Partly** | Batch 20 2/20 > 0.6 given; batch 20 range and rising mean not given (m5). The same issue recurs for batch 27 (m4). |
| m2 | Fixed | 10/20 and median −0.002 reported. |
| m3 | Fixed | Bands 5/15/0 and erratum. |
| m4 | Fixed | Hazard reported, lag described, erratum. |
| m5 | Fixed | IMIT_NC column restored; plateau explanation includes the per-step cost. |
| m6 | **Partly** | Prereg `.md` files added to REG (verified for all 7 batches). Freeze times for batches 26–28b not shipped; README stale (m6). |
| m7 | Fixed | |
| m8 | Fixed | §1 and §10 re-characterise Nakata & Takezawa. |
| n1 | **Not fixed** | m1. |
| n2 | Fixed | B.modes.TEVO_K60.*, K.contrasts.P-3b, T.HIGH.score_early and z = 1.01 are all present. |
| n3 | Fixed | Full Kirby et al. title. |
| n4 | Fixed | 0.68–0.91 stated. |

### 2. Batch 27 and the bug

**Diff of the two simulator files.** `k3_sim_b20.py` → `k3_sim.py` changes only:
- the docstring;
- a new constant `STRICT_BUDGET = 0`;
- two lines in `transmit()`: `if STRICT_BUDGET and cost > 0: steps = steps[:int(np.floor(T / cost + 1e-9))]`.

No RNG draw is added or reordered. With `STRICT_BUDGET 0` the code path is identical, so byte-identical logs are plausible (configs differ, n4). The prereg's `cmp` check on two batch 20 runs is consistent with this; I did not re-run it, per the rules.

**The corrected rule, both channels.**
- Truncation is inside `transmit()`, which both channels call, so it applies to both.
- Teaching: the cap is floor(40 / 0.1) = 400 > 300, so it never binds.
- Imitation: the cap is 80 steps, a charge of exactly 40.
- The cap uses the global T rather than the remaining budget. That is equivalent, because transmission happens first, with the full budget.
- Charges are per demonstrated step; fidelity draws apply only to copied steps; steps are taken in index order. This matches §2, the §2 table and `b27_addendum_channels.md`.

**Runs used the right simulator.**
- All batch 27/28/28b configs: `code_crc32` 4288399402 (= raw CRC32 of the shipped `k3_sim.py`) and `STRICT_BUDGET` 1.
- All batch 20–26 configs: 3445299262 (= `k3_sim_b20.py`) and no `STRICT_BUDGET` key.

**The paper leads with corrected numbers.**
- Title: neutral.
- Abstract: batch 27 numbers first; batch 20 given as "the buggy rule exaggerated the effect".
- §3: the batch 27 column comes first.
- §7: batch 27 block B.

**The old rule is called a bug, not an alternative:** in the provenance box, the abstract, the §2 heading, the README and `b27_RESULTS.md`. Exception: it is still the simulator default (m7).

### 3. Independent re-derivation (`rederive2.py`; no author code imported)

| Item | Paper / numbers.txt | Re-derived | Status |
|---|---|---|---|
| 27 P-1 | +0.283 [+0.130, +0.446], 13/20 | 0.2826 [0.1295, 0.4394]*, 13/20, median +0.007 | ✓ (median not reported, m4) |
| 27 P-2 | +0.492 [+0.409, +0.571], 20/20 | 0.4923 [0.4061, 0.5720]* | ✓ |
| 27 P-3a / P-3b | +167.7 / +26.5 | 167.696 / 26.542 | ✓ |
| 27 P-4 | 0.610 [0.443, 0.766] | 0.6101 [0.4437, 0.7687]*; bands 6/1/13 | ✓ (bands not reported, M1) |
| 27 P-5 | 0.84 − 0.00, [+0.74, +0.94] | identical | ✓ |
| 27 cells (t_late, t50, score_late, transmitted; 40 values) | as printed | identical to 4 decimal places | ✓ |
| 27 block B: escaped / median / survival / fall-backs | 42 / 448.5 / 1.00 … 0.16 / 0 | identical; non-cumulative max t 0.16 | ✓ |
| 28 shares 300/600/1000 | 0.20/0.57/0.63; 0.40/0.67/0.73; 0.67/0.83/0.93 | identical | ✓ |
| 28 medians / escaped | 542.5, 340.5, 199.0 / 19, 23, 29 | identical | ✓ |
| 28 survival, fall-backs | Q.by_N.* | identical; 0 fall-backs | ✓ |
| 28 P-1 / P-2 | −0.30 [−0.50, −0.10] / −0.20 [−0.40, −0.03] | −0.30 [−0.50, −0.10]* / −0.20 [−0.40, 0.00]* | ✓ means; P-2 CI bound depends on seed (m3) |
| 28b P-1 / P-2 / P-3 | +0.63 [+0.47, +0.80] / +0.93 [+0.83, +1.00] / 0 of 40 | identical; max t 0.1895 / 0.1264; 0 crossed | ✓ |
| R.aligned b22 / b24 (24 values plus never-crossers) | as in the §5 table | identical | ✓ |
| R.crossers b22 / b24 | 48, 1 dip, 0.48, [279, 280, 290, 291, 298] / 90, 0, 0.501, [284] | identical | ✓ |
| R.b24.hazard | 0.09 … 0.17 | identical | ✓ |
| R.b22_vs_b24_z | z = 1.01, p = 0.31 | 1.013, 0.311 | ✓ |
| R.b27.nc_K20 | 0.11–0.915, 12 > 0.6, 7 < 0.3 | identical | ✓ |
| R.b27.cum_K60_escape | 42/50, 448.5 | identical | ✓ |
| R.b26.max_t, R.b20.*, R.b22.high_tlate | 0.15; 15/0/5; 10, −0.002; 0.118–0.822, 6, 2, 0.248/0.276; 0.679–0.914 | identical | ✓ |

\* CIs differ only in the 3rd–4th decimal because I used a different bootstrap seed; the means and counts are exact.

**No mismatches.**

### 4. Preregs and deviations

- **Hashes:** every entry in all 7 `.sha256` files matches a shipped file (raw or LF form). The batch 22/24/26 `k3_sim.py` entries match `k3_sim_b20.py`; the batch 27/28/28b entries match the new `k3_sim.py`.
- **Gates:** S, Q and U mancheck all PASS with 0 identical pairs.
- **Readouts and tests applied as registered:**
  - Batch 27: paired bootstrap for P-1..P-3; CI upper < 0.2 for P-4; unpaired for P-5.
  - Batch 28: unpaired HIGH-share contrasts.
  - Batch 28b: unpaired contrasts, and 0/40 for P-3.
- **Timing:**
  - Batch 27: written 08:09:06; runs 08:12:33–08:32:55; scored 08:33:05. The addendum (08:16:01) changes nothing.
  - Batch 28: written 08:37:07; runs 08:37:46–08:45:02; scored 08:45:33.
  - Batch 28b: see m2.
  - No freeze times are shipped for batches 26–28b (m6).
- **Batch 28's reversed predictions are reported plainly:** "miss (reversed)" in §8, "Contrary to our registered prediction" in the abstract, and stated in `b28_RESULTS.md`. The departure from the registered interpretation is not flagged (m3).

### 5. Overclaims

- **K_T 20 after correction:** "more reliably" is accurate. The abstract's "teaching evolves in both worlds, but more reliably when cumulative" is fair. The median of about 0 and the rising non-cumulative mean should be added (m4).
- **"More likely and faster":**
  - Faster: supported (K_T 5 P-2, and t50 at K_T 20).
  - More likely: supported at K_T 60 within 1000 generations (P-5, 28b), and at K_T 20 within 300 generations.
  - At K_T 5 both worlds reach the same t (0.91 vs 0.90). The "Reading" should say that "more likely" applies at intermediate and high cost.
- **Mechanism:** framed as an untested hypothesis in §5 and §9. §8's "rules out" overreaches (m3).
- **"Delayed, not ruled out":** fine within N 50–200 and 1000 generations; §9 is correct; the §8 heading overreaches (m3).
- **Non-cumulative "never":** every occurrence carries a horizon (1000 generations) in the abstract "Reading", §6, §7, §8 and §9, except the abstract population bullet. That bullet sits inside 1000-generation context, but the label is imprecise (n1).
- **Batches 22–26 under the bug:** flagged adequately; see m8 for optional support.

### 6. Labels

- All 73 distinct bracketed labels (85 uses) exist in `numbers.txt`, as exact keys or parents of listed subkeys.
- Their values support the printed numbers, except the two imprecise uses in n1.
- Unlabelled numbers are listed in n2.

### 7. References

- **Lande (1985):** verified via PubMed Central (PMC391389). *PNAS* 82(22): 7641–7645, doi:10.1073/pnas.82.22.7641, title as cited. The abstract states that the expected time for a shift between adaptive peaks "increases approximately exponentially with effective population size", which matches the paper's characterisation.
- The other references were verified in review 1 and are unchanged; the Kirby et al. title is now complete.

---

## Verdict

**There is one material issue, M1, and it is a text correction only.**

- **What it is:** §3 says "the cumulative arms barely moved" under the corrected rule, but the paper's own table shows cumulative K_T 60 teaching rising from 0.29 to 0.61. The corrected-rule K_T 60 split (13 HIGH / 1 MID / 6 LOW) is not reported, and the abstract presents the bug-rule 300-generation split without saying so.
- **What it does not affect:** no registered verdict and no headline conclusion. The cumulative vs non-cumulative contrast holds under the corrected rule at every cost and every N tested, and every number re-derives exactly.
- **Also required before release, all text-only:**
  - fix or withdraw the unverifiable "before any batch 28 output was seen" claim (m2);
  - flag the departure from batch 28's registered interpretation and soften "rules out" (m3);
  - report the median and rising mean for the K_T 20 contrast (m4);
  - correct the responses that claim fixes not present (m1, m5).

**Once M1 and m2–m5 are corrected, the paper is ready to publish; no new simulations are needed.** As it stands, it is **not yet ready**.

Sources:
- [Lande 1985, PNAS (PMC391389)](https://pmc.ncbi.nlm.nih.gov/articles/PMC391389)
