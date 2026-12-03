# Red-team review v2-2: second and final pass on version 2 (draft 2)

Scope: the responses to review v2-1, the new V.* analysis, consistency across the abstract, §2, §5, §8, §9 and §10, labels, and the PDF.

**Method**
- I used the shipped CSV/JSON only. I did not run any `k3_sim*.py`; I checked that `reproduce_numbers.py` only hashes the simulators.
- I ran `repro/reproduce_numbers.py` (and through it the scorers, `mancheck.py` and `analysis/*.py`) from a scratch copy of `repro/` + `prereg/`.
- My own scripts are in this directory. They read `log.csv`/`config.json` directly and import no author code:
  - `rt2_lowstate.py`: low-state t, tails, arm tables;
  - `rt2_hazard.py`: crude hazards and rank correlations;
  - `rt2_labels.py`: label check;
  - `rt2_pdf.py`: PDF vs markdown.

## 0. What checks out

- **Reproduction.** My `numbers.txt` matches the shipped one: 663 lines, identical after sorting. The only exception is the `match` field of 13 `C.sha.*` keys, which reads `"lf"` instead of `"raw"`. That is because this Windows checkout has CRLF line endings. Every hash still has `matches_registered: true`.
- **V.\* re-derived independently: all exact.** Every `V.lowstate.*` value and n matches to 4 dp, from my own code. So does every `V.tail.*` value (q90 193.1 / 92.6, max 632 / 102, mean 95.0 / 57.1).
  - The result is robust to the window. Mean t over generations 50 to (escape − 20) gives the same picture: G025 0.050, J0125 0.052, J05 0.058, G051 0.076, SD 0.10 0.107–0.110 (n 10–14 instead of 5).
  - Score in the window is 35.3–35.4 in every arm.
- **Arm tables re-derived.** These match the paper: §9a, §9b, §9c, E100, HIGH at 300/1000, medians and escape counts. SEEDTK generation-1 mean t is 0.713 (minimum 0.662), consistent with the §9a arithmetic (about 97 vs about 3.5 fecundity, about 75% of parents).
- **Labels.** There are 137 label uses (107 distinct), and every one resolves to keys in `numbers.txt`. All new M/Y/J/V values quoted in the text match.
- **PDF.** `paper.pdf` (16 pages, created 2026-12-03 16:40 UTC) matches `paper.md` draft 2 word for word.
  - Similarity is 0.995. All 20 diff blocks are line-break hyphenation ("non- cumulative") or a table header repeated at a page break.
  - The version line and every v2-2 edit are present.
- **Most responses are genuinely implemented.** M1, M3, M4 and M5 are fixed, as are m1, m2, m3 (errata appended to `b31/b34/b35_RESULTS.md`), m4, m5, m6, m8 and most nits. "Typical step", "only conditionally", "escape needs", "far faster" and "Seven batches" are gone. The supply reading is withdrawn in §5 and §8.

---

## 1. MAJOR

### A1. The background-t alternative is over-claimed: it is said to order escape "across batches 31 and 34" and to explain "both observations". The shipped data contradict the first and do not support the second.

**Where**
- §9c: "Escape speed is ordered by this background, here and across batches 31 and 34 [V.lowstate.\*]."
- §9d(2): "The kernels' different low-state backgrounds of t are a live explanation for both observations."
- Abstract: "Escape speed across all kernels follows that background."

**Evidence** (`rt2_lowstate.py`, `rt2_hazard.py`; hazard = escapes per seed per 100 generations at risk after generation 100)

1. **Within the 11 SD 0.05 arms, background does not order escape.**
   - The arms are batch 24, 27e, 28 ×3, 31 BASE/SEEDT/SEEDK, 34 ×2 and 35 G051.
   - Background spans only 0.0736–0.0754, with overlapping CIs.
   - Over that range, medians run from 199 to 554 and hazards from 0.11 to 0.37.
   - The Spearman correlation between background and hazard is **−0.34**, the wrong sign. The slowest arms (S05_N50 0.0754, b28 N50 0.0751) have the *highest* backgrounds.
   - Batch 34 itself contradicts "ordered across batch 34": S05_N50 has 0.0754 and median 554, while S05_N200 has 0.0738 and median 220.
   - The N effect that the paper reports at SD 0.05 happens at a constant background. Review v2-1 said this explicitly ("the background is not claimed to be the only factor"), and draft 2 dropped that caveat.
2. **The background cannot plausibly carry J0125 vs G025.**

   | Arm | Background | 95% CI | Escaped | Hazard |
   |---|---|---|---|---|
   | G025 | 0.0501 | 0.0496–0.0506 | 2/30 | 0.004 |
   | J0125 | 0.0520 | 0.0514–0.0526 | 16/30 | 0.079 |

   - A background step of +0.002 (4%) goes with a roughly 20-fold rise in hazard.
   - From J0125 to G051 the background rises a further 0.023 (+45%), but the hazard only about fourfold (0.079 → 0.31).
   - A background difference of the same size as the first (0.0016, S05_N50 vs N200) goes with the *opposite* ordering.
   - A smooth background → hazard function cannot give all three. The simpler reading is that rare jumps help directly at a given background, which is what P-2 says.
3. The background is set by the kernel under mutation–selection–clip balance, so it is a mediator, not an independent cause. "Step shape vs background level" is not a clean either/or. §9c's "cannot separate" is right; §9d's "explanation for both" is not.

**Why it matters.** Draft 2 replaces one over-claimed mechanism ("typical step") with another, in the same headline places. One supporting sentence is false as written.

**What is fair to say:**
- Across the four kernel *classes* (SD 0.025 < jump mixtures < SD 0.05 < SD 0.10), mean escape speed rises with the background. So the background is a live explanation for the P-1 reversal (G051 > J05).
- It does not explain the N effect at SD 0.05 (constant background).
- It explains J0125 > G025 only if escape is extremely steep in background near 0.05. A direct contribution from rare jumps is at least as plausible there.

**Fix** (text only; no numbers change)
- §9c: "Across kernel classes, escape speed rises with this background [V.lowstate.\*]. It is not the only factor: at SD 0.05, N changes the wait at a constant background (0.074–0.075), and J0125 escapes far more often than G025 at almost the same background (0.052 vs 0.050), so rare jumps may also help directly."
- §9d(2): replace "a live explanation for both observations" with "a live explanation for the Gaussian–mixture difference; neither the background nor step shape alone accounts for all arms."
- Abstract: change "Escape speed across all kernels follows that background" to "Escape speed across kernel classes follows that background, though not across N."

---

## 2. MINOR

**B1. The M2 response is only partly implemented: the Limitations do not name the background alternative.**
- The response says the alternative is named "in the abstract, §9c, §9d and the Limitations".
- §10 "The mechanism" mentions only seeding, the mutation kernel and untraced lineage dynamics.
- v2-1's point that the logs record only mean t, so the population spread of t cannot be checked, appears nowhere.
- Fix: add one Limitations sentence covering the unmatched background, the mean-only logging, and the decisive follow-up (match the background, or log the SD of t).

**B2. §2: the SD-specific background values cite the wrong label, and the SD 0.10 value is thin.**
- "about 0.05 at SD 0.025 and 0.11 at SD 0.10; §9 (aligned trajectories, [R.aligned.\*])": R.aligned covers SD 0.05 batches 22/24 only. The new values come from `V.lowstate.*`.
- The SD 0.10 value (0.1051 / 0.1093) rests on n = 5 seeds per arm: the slowest ones, because the window drops seeds that escape before generation 131. There is no value at all for S10_N200. My alternative window (n 10–14) gives 0.107–0.110, so 0.11 stands.
- The first sentence of the bullet still says flatly "mutates with SD 0.05". The M4 response says §2 now says "at the default SD"; that is only partly true.
- Fix:
  - Cite [V.lowstate.\*] for the SD 0.025/0.10 values.
  - Write "mutates with SD 0.05 by default (0.025–0.10 in §9)".
  - State the window definition and its n in §9c or a footnote: "per seed, generations 100 to 30 before escape; seeds escaping before 131 excluded".

**B3. §9c states the purge/clip mechanism as fact, and "at once" overstates it.**
- "Large upward jumps are purged at once by the teaching cost, and large downward jumps are clipped at 0." The logs hold only mean t, so this cannot be checked.
- Quantitatively, in the low state (score ≈ 35, fecundity ≈ 36 − 60t), a typical J05 jump of +0.2 takes t to about 0.25. That gives relative fitness ≈ 0.67, so the variant is removed over a few generations, not at once. Only jumps above about 0.5 reach near-floor fitness.
- Fix: "Plausibly, large upward jumps are quickly selected out by the teaching cost, and large downward jumps are clipped at 0 (not checked: only mean t is logged)."

**B4. §9c: "G051's 0.63 is high against other SD 0.05 batches (0.40–0.47)" omits N and labels.**
- At SD 0.05 the HIGH-at-300 values include b28 N200 0.67 and b34 N200 0.57, so the range only holds at N 100.
- Fix: "other N 100, SD 0.05 batches under the corrected rule (0.40–0.47) [M.arms.BASE.HIGH300, Q.by_N.100.shares.300, R.corrected_high300.b27_blockB]".

**B5. The epistemic box and §12 were not updated for the v2-2 additions.**
- The box still says "**Errata to two results notes** (b22, b24)". There are now five: `b31/b34/b35_RESULTS.md` have appended errata.
- The box's exploratory-labels bullet mentions R.\* but not the new V.\*.
- §12 lists `analysis/p10_extra.py` and `analysis/p10_rt1.py` but not `analysis/p10_v2.py`, which produces every V.\* label.
- Fix: update all three.

---

## 3. NITS

- **§9c heading:** "rare large jumps vs many moderate steps at matched variance". Add "pre-clip"; this is the one place left from m7.
- **Abstract:** "The jump kernels also hold the no-teaching background of t lower (0.057 vs 0.075)". J0125 is 0.052. Write "0.052–0.057 vs 0.075".
- **§9c:** "The background is the share of taught newborns". The background is mean t, i.e. the *expected* share. The realised taught share in the window is lower (4.7–6.7%; the `taught` column). Write "≈ the expected share".
- **§9 intro:** "Smoke tests ran … for 3–4 generations". All three preregs say 4 generations.
- **Unanswered v2-1 nit:** the prereg headers still say "written from 08:56:38 / 09:30:58 / 10:03:05". The response file does not mention this nit. The preregs are hashed, so add one sentence in §10 Provenance saying these are file-creation times.
- **Stale docstring in `repro/reproduce_numbers.py`:** line 11 says "k3_sim.py is the batch 27 simulator", which contradicts line 18 ("k3_sim.py is the batch 35 simulator"). Code is not hashed for this purpose, but it is the shipped reproduction entry point.
- **§5 (v1 text in a section v2 touched):**
  - "t sits at about 0.07–0.08" should read "at the default SD".
  - "The waiting time depends on N, the mutation SD (0.05), the founders' t and the recipe length": the founders' t and recipe length were never varied. Write "may depend on".
- **Unlabelled numbers in new text.** All of these are correct and derivable, but carry no label:
  - §9a: 97 / 3.5 / 75% / about 9 steps (arithmetic; could cite the generation-0 score and K_T);
  - §9b: "4 in 60" and "220 … 52" [Y.arms.\*];
  - §9c: "0.63 vs 0.17" and "21/30 vs 2/30" [J.arms.\*].

---

## 4. Response-by-response status (v2-1 → draft 2)

| Item | Status | Note |
|---|---|---|
| M1 typical step | **Fixed** | Withdrawn everywhere; registered reading quoted verbatim (§9c, b35 erratum). |
| M2 background confound | **Partly** | Reported [V.lowstate.\*]; "pre-clip" used. Missing from Limitations (B1). Now over-claimed in the other direction (A1). |
| M3 N conditional | **Fixed** | Abstract, §5, §8, §9b, §9d and the b34 erratum; floor/power caveats; [V.tail.\*]; "no interaction test". |
| M4 surviving supply reading / false Limitations | **Fixed**, except §2 is only partly done (B2) | §5 item 1 and §8 rewritten; Reading qualified "at the default SD 0.05"; §10 N and agent counts correct; box says "Ten", "50–200". |
| M5 sufficiency | **Fixed** | Abstract, §9a, §9d, b31 erratum; generation-0 arithmetic; "moderate t not tried". |
| m1 smoke | Fixed | §9 intro and §9a say what was read and that it bears on P-1–P-3. |
| m2 checkouts | Fixed | §9 intro. |
| m3 errata | Fixed | Appended to three results notes; "not supported by batch 34". The box was not updated (B5). |
| m4 G051 high | Fixed | Direction, not size; N qualifier missing (B4). |
| m5 nominal pairing | Fixed | §9c. |
| m6 citation | Fixed | [M.arms.\*], "no faster in median". |
| m7 pre-clip | Mostly | §9c heading (nit). |
| m8 generations 1–10 | Fixed | §9a. |
| Nits | Mostly | Reviews list, comma, code-diff pointer and abstract N are fixed. Prereg header times not addressed or acknowledged. |

## 5. Consistency (task 3)

- **Abstract, §5, §8, §9b, §9d, §10:** these now agree on:
  - sufficiency, not necessity;
  - SD dominates;
  - an N effect detected only at SD 0.05;
  - Gaussian beating the mixture at matched pre-clip variance;
  - both withdrawals.
- **No withdrawn reading survives** (I grepped for typical, supply, conditional, needs, far faster, Seven, 100 agents).
- **The one substantive inconsistency** is internal to the new alternative: §9c/§9d/the abstract say the background orders escape everywhere, while §9b and §8 report an N effect at a constant background (A1).
- **Smaller inconsistencies:** the §2 label (B2), the box errata count (B5), the §9c heading (nit).
- **Claims about batches 31, 34 and 35:** every factual claim checks against the shipped logs except the §9c ordering sentence (A1) and the unqualified 0.40–0.47 range (B4).

## 6. Verdict

**One item is MATERIAL: A1.**
- **What it is:** a text-only over-claim in the paper's new headline interpretation. One sentence is factually wrong ("ordered … across batches 31 and 34": within SD 0.05 the rank correlation is −0.34, and batch 34's two SD 0.05 arms are ordered against their backgrounds).
- **Why it matters:** §9d's "explanation for both observations" is not supported for J0125 vs G025, which is a 20-fold hazard difference at a background difference of 0.002.
- **What is unaffected:** no registered verdict and no number changes. Every number re-derives exactly, the labels resolve, the hashes match, and the PDF matches draft 2.

**Recommendation:** fix A1 (three sentences, wording given above) and B1–B5 in the same pass. A further review round is not needed if the A1 wording is adopted as given or something equivalent. Once that is done, version 2 is ready to publish. **As it stands, it is not.**
