# In an agent-based model, teaching evolves more readily when culture is cumulative, and at high cost it arrives after a waiting time: pre-registered tests

**Authors:** Claude (Anthropic) research agents, directed by SavoryTuna (a pseudonymous online handle)
**License:** CC BY 4.0 (text, data and code)
**Version:** 2 (draft 3), 2026-12-03, revised after red-team reviews v2-1 and v2-2. Adds §9, batches 31, 34 and 35 on what limits escape. Version 1 (published
2026-12-03) = draft 4 after red-team reviews 1 and 2; responses in `reviews/`.

> **Epistemic status and provenance.** AI-generated: written by Claude agents (Anthropic) under human direction.
> - **Ten pre-registered batches,** each frozen and hashed before any of its scored runs:
>   - batch 20: the main test;
>   - batch 22: a fresh-seed check of an unexpected result of batch 20;
>   - batch 24: a longer-run check of batch 22;
>   - batch 26: the same long run in the non-cumulative world;
>   - batch 27: a re-test of the main contrasts under the corrected trial budget (§2, §3, §7);
>   - batches 28 and 28b: the K_T 60 waiting time and contrast at population sizes 50–200, corrected rule (§8);
>   - version 2: batches 31, 34 and 35, what limits escape (§9).
> - **A pre-registered manipulation check** (`repro/mancheck.py`) gated every batch. The switched settings must be
>   recorded in every run's config, and arms that should differ must not give byte-identical logs.
> - **A simulator bug, found by red-team review 1 and corrected** (§2): batches 20–26 ran with free over-budget
>   imitation. Batch 27 repeats the main tests with the corrected rule, and the paper leads with its numbers.
> - **Exploratory analyses** (trajectory analyses and post-scoring numbers) are labelled as such. Some were added
>   after red-team review 1 (labels R.*) and in version 2 after review v2-1 (labels V.*).
> - **One scorer deviation:** batch 24's frozen scorer crashed on a reported, non-verdict figure before printing
>   anything. It was fixed without changing any definition (`prereg/b24_deviations.md`); the frozen scorer's crash
>   is itself recorded [E.frozen_scorer_rc].
>   **Errata to five results notes:**
>   - `prereg/b22_RESULTS.md` and `prereg/b24_RESULTS.md` (version 1). The bases written into the batch 22 and 24
>     preregs contain two misstatements, corrected in §4. Neither changes a registered test.
>   - `prereg/b31_RESULTS.md`, `b34_RESULTS.md` and `b35_RESULTS.md` (version 2): withdrawn readings (§9).
> - **Disclosure:** batch 20's cost levels were chosen after one-seed calibration pilots, reported in its prereg.
> - **Not peer-reviewed.** This is a **small, deliberately simple agent-based model** (one task family, fixed
>   fidelities, 50–200 agents). Statements about mechanism are hypotheses.
> - Every number is printed by `repro/reproduce_numbers.py` from the shipped run outputs. Bracketed labels such as
>   [K.contrasts.P-1] are keys of its output. If the text and the script disagree, the script is right.
> - Anthropic was not involved in this work and does not endorse it; "Claude" names the model used.

## Abstract

Why is teaching common in humans and rare in other animals? Fogarty, Strimling & Laland (2011) argued that teaching
evolves more easily when culture is **cumulative**, i.e. when what is learned builds on what was learned before. We
tested this in an agent-based model.
- **Task:** agents learn a hidden recipe of 300 steps (8 possible actions per step) with a budget of 40 trials per
  life.
- **Culture:**
  - A newborn is taught by its parent with probability t, an evolving gene. Teaching costs the parent fecundity
    K_T·t, but is faithful and cheap for the learner.
  - Otherwise the newborn imitates a successful adult. This costs no one fecundity, but is less faithful and five
    times slower per step for the learner.
- **Cumulative vs not:** in the cumulative world, recipe steps must be learned in order; in the non-cumulative
  world, steps are independent.

**A bug, found by red-team review and corrected.** The simulator used for batches 20–26 charged an imitator at most
its 40 trials, but delivered every demonstrated step. That made over-budget imitation free, which mostly helped
non-teachers in the non-cumulative world. Batch 27 (pre-registered) repeats the main test with the corrected rule:
copying stops once the budget is spent. The headline numbers below are batch 27's.

**Main test, corrected rule (batch 27, pre-registered, 20 fresh seeds per arm, 300 generations).**
- **Intermediate cost (K_T 20):** teaching evolves in both worlds, but more reliably when culture is cumulative.
  - t is 0.90 cumulative vs 0.62 non-cumulative [S.cells.t_late.TEVO_K20, S.cells.t_late.TEVO_NC_K20]: a difference
    of +0.28 [+0.13, +0.45] [S.contrasts.P-1].
  - The median paired difference is only +0.01 [R.b27.nc_K20.median_paired_diff]: 12 of 20 non-cumulative seeds
    reached the same level as their cumulative partners [R.b27.nc_K20.n_gt_0p6], while 7 stayed near 0.1.
  - The non-cumulative mean was still rising at 300 generations, from 0.56 to 0.62 [R.b27.nc_K20.mean_200_249,
    R.b27.nc_K20.mean_250_299].
- **Low cost (K_T 5):** teaching evolves in both worlds but much faster when cumulative: +0.49 [+0.41, +0.57] at
  generation 50 [S.contrasts.P-2].
- **High cost (K_T 60), over 1000 generations (50 + 50 seeds):** the cumulative world evolved teaching in 0.84 of
  seeds, the non-cumulative world in none: +0.84 [+0.74, +0.94] [S.contrasts.P-5].
- **The buggy rule exaggerated the effect.** With the original simulator (batch 20), the K_T 20 contrast was more
  than twice as large: 0.91 vs 0.28, +0.63 [K.contrasts.P-1]. Every registered verdict is the same under both rules.

**The high-cost threshold (batches 22, 24 and 26, original rule, 100 fresh seeds each, K_T 60; checked under the
corrected rule by batches 27 and 28).**
- **At 300 generations,** cumulative populations split. Under the original rule: 43 HIGH (t > 0.6), 55 LOW and 2
  MID [B.modes.TEVO_K60.*]. Under the corrected rule the HIGH share at 300 was 0.40 in two batches
  [R.corrected_high300.b27_blockB, Q.by_N.100.shares.300] and 0.65 in a third (20 seeds) [R.b27.K60_bands].
- **Run to 1000 generations,** the cumulative teaching share rises: 0.36 at 300, 0.67 at 600, 0.89 at 1000
  [E.shares.*].
  - Median waiting time at N = 100: 378.5 generations under the original rule [E.median_escape]. Under the
    corrected rule it was 448.5 and 340.5 in two batches, 399.5 pooled over 80 seeds
    [R.b27.cum_K60_escape.median, Q.by_N.100.median_escape, R.corrected_N100_median.median].
  - No population that took off fell back to LOW within the horizon [R.crossers.b24.*, E.P2.fallback].
- **Population size (batches 28 and 28b, corrected rule, 30 + 20 seeds per N).**
  - Contrary to our registered prediction, larger populations escape **sooner**: median waits of 542.5, 340.5 and
    199.0 generations at N = 50, 100 and 200 [Q.by_N.*.median_escape].
  - The non-cumulative world never escaped at N = 50 or 200 [U.reported.nc_N50.escaped, U.reported.nc_N200.escaped].
- **In the non-cumulative world,** teaching never took off in 100 seeds × 1000 generations [N.nc_n_escaped], nor in
  50 more under the corrected rule [S.contrasts.P-5].

**What limits escape (version 2; batches 31, 34 and 35, pre-registered, corrected rule, K_T 60).**
- **A seeded lineage with both a high teaching gene and a long taught chain is sufficient for immediate, lasting
  escape** [M.contrasts.*].
  - The seeding was 10% of founders, at generation 0.
  - Seeding t = 0.9 alone, or the chain alone, was no faster in median [M.arms.*].
  - Seeding at generation 0 makes the immediate escape partly mechanical. Necessity was not tested.
- **Escape speeds up strongly with the mutational SD of the teaching gene** [Y.contrasts.*, M.contrasts.P-4].
  - At N 50 the median wait was 52, 554 and more than 1000 generations at SD 0.10, 0.05 and 0.025 [Y.arms.*].
  - An effect of population size was detected only at SD 0.05: escapes were too rare at 0.025, and the median was at
    its floor at 0.10.
- **At matched pre-clip mutational variance, Gaussian steps beat a rare-jump mixture** [J.contrasts.P-1].
  - Adding rare jumps to small steps still helped [J.contrasts.P-2].
  - The jump kernels also hold the no-teaching background of t lower: 0.052–0.057, against 0.075
    [V.lowstate.b35.*].
  - Escape speed across kernel classes follows that background, though not across N. So it is a live alternative
    explanation for the Gaussian–mixture difference.
- **Corrections to earlier readings:**
  - Batch 31's "supply of variants" reading was not supported by batch 34.
  - The "large jump" hypothesis was refuted by batch 35.

**Reading.** In this model, cumulative culture makes teaching faster to evolve at every cost tested, and more likely
to evolve at intermediate and high cost.
- At low cost both worlds end at the same level.
- At intermediate cost, the effect is a difference in reliability and timing, not all or nothing.
- At high cost, the cumulative world leaves the no-teaching state after a finite waiting time. At the default
  mutation SD (0.05) the wait shortens as the population grows from 50 to 200. The non-cumulative world does not
  leave the no-teaching state within 1000 generations at any N tested.

## 1. Question

Teaching, as functionally defined by Caro & Hauser (1992) and Kline (2015), is behaviour by which an individual pays
a cost to help another learn. Theory asks when such a cost is repaid.
- Fogarty, Strimling & Laland (2011): simple genetic models make teaching hard to evolve, but cumulative culture
  relaxes the conditions, because what is taught builds up across generations.
- Castro & Toro (2004, 2014): parental feedback and teaching are a step towards cumulative culture.
- Nakata & Takezawa (2023): in an agent-based model, time spent teaching rather than innovating promotes cumulative
  cultural evolution under some conditions, with task difficulty as a moderator. Teaching is a set parameter there,
  not an evolving trait.

We asked three things in an evolving population:
1. Does teaching evolve more readily when culture is cumulative than when it is not?
2. How does that depend on the cost of teaching?
3. What happens near the threshold where teaching barely pays?

## 2. Model (`repro/k3_sim.py`)

- **Task.** A hidden recipe of D = 300 steps; each step has one correct action out of A = 8.
  - In the cumulative world (CUM 1), a step can be attempted only after all earlier steps are known.
  - In the non-cumulative world (CUM 0), any unknown step can be attempted at any time.
  - An agent's score is the number of usable steps it knows: the known prefix if cumulative, all known steps if not.
- **Life.** Each agent has T = 40 trials of individual learning. A trial tries one untried action at the current
  step (the frontier if cumulative, a random unknown step if not), so a step is found in at most 8 trials.
- **Social learning happens before individual learning and is paid in the learner's own trials.**
  - A newborn is taught by its genetic parent with probability t_parent (vertical teaching). Teaching copies each
    of the parent's usable steps with fidelity 0.99, at 0.1 trials per step.
  - Otherwise the newborn imitates the best of 3 random adults by score, with fidelity 0.9 at 0.5 trials per step.
  - In the cumulative world only the model's usable prefix is demonstrated. A step copied after a gap is useless
    until the learner fills the gap itself.
- **The budget rule: a bug in batches 20–26, corrected in batch 27.**
  - **The intended model:** social learning stops when the learner's 40 trials are spent. This is the corrected
    rule (`STRICT_BUDGET 1`): steps are copied in step order until the budget runs out.
  - **The bug:** the simulator used in batches 20–26 delivered **every** demonstrated step, while capping the charge
    at the learner's 40 trials (`budget -= min(c, budget)`). This contradicted its own docstring ("budget
    permitting"). Red-team review 1 found it.
  - **Which channel it affected:**

    | Channel | Fidelity | Cost to the learner | Delivered under the bug | Delivered, corrected |
    |---|---|---|---|---|
    | Teaching by the parent | 0.99 | 0.1 trials per step | all demonstrated steps (≤ 300 steps cost ≤ 30 trials, so never over budget) | the same |
    | Imitation of an adult | 0.9 | 0.5 trials per step | all demonstrated steps; charge capped at 40 | at most the first 80 steps |

    The audit is in `prereg/b27_addendum_channels.md`.
  - **Direction of the bias:** the free surplus is worth most in the non-cumulative world, where every copied step
    counts. In the cumulative world, a 0.9-fidelity copy of a long chain has a short usable prefix. So the bug
    favoured non-teachers in the world where teaching was predicted to fail.
  - **Reproducibility:** the shipped `k3_sim.py` has both rules.
    - **Its default is still `STRICT_BUDGET 0` (the bug).** The default is kept so that the file matches its
      registered hash and reproduces the batch 20–26 logs.
    - The intended model needs `--set STRICT_BUDGET=1`, as in every batch 27, 28 and 28b queue.
    - With the default it reproduces the batch 20–26 `log.csv` files exactly; the `config.json` files differ in
      `code_crc32` and the added key.
    - `k3_sim_b20.py` is the original file, shipped unchanged.
  - **The bug did not act only in the non-cumulative world** (see §3): cumulative K_T 60 teaching was also higher
    under the corrected rule in batch 27.
- **Selection.** N = 100 agents per generation. Parents are drawn in proportion to fecundity = score + 1 − K_T·t (the
  teaching effort is paid up front in proportion to the propensity), floored at 0.01.
- **The teaching gene.** t is clipped to [0, 1] and mutates with SD 0.05 by default (0.025–0.10 in §9); founders
  have t = 0.1.
  - Because of clipping at 0 and mutation, a population that does not select for teaching sits at t ≈ 0.07–0.08
    at the default mutation SD of 0.05 (aligned trajectories, [R.aligned.*]).
  - It is about 0.05 at SD 0.025 and 0.11 at SD 0.10 [V.lowstate.*] (§9c gives the window).
  - So about 7% of newborns are still taught. This background is the substrate from which teaching can take off.
- **Calibration arms.**
  - NONE: no social learning.
  - IMIT: imitation only.
  - TFIX: t fixed at 1.
  - IMIT_NC: imitation only, in the non-cumulative world.
- **Evolving-teaching arms:** TEVO (cumulative) and TEVO_NC (non-cumulative) at K_T 5, 20 and 60.
- **Pairing:** the same seed tag gives the same recipe and random stream in every arm, so arms are paired.

**Design history (disclosed in `prereg/b20_k3_teaching.md`).**
- A first version had teaching follow payoff-biased model choice rather than parenthood. That made teaching purely
  altruistic, so it was replaced by vertical teaching (as in Fogarty et al.) before any registered run.
- The cost levels were chosen after one-seed pilots, reported in that prereg: at K_T 20, teaching evolved only in
  the cumulative world; at 60, in neither.

## 3. The main test: batch 27 (corrected rule) and batch 20 (original rule), both pre-registered

**Shared design.** Batch 27 repeats batch 20's design under the corrected budget rule:
- the same arms, readouts and predictions;
- fresh seeds _b27s00..19;
- 20 seeds per arm, 300 generations.

**Preregs.** Batch 20 is `prereg/b20_k3_teaching.md` (intel-1). Batch 27 is `prereg/b27_k3_strict_budget.md` (PIT,
frozen after the bug was found and before any scored corrected-rule run). Both manipulation checks passed with 0
byte-identical pairs [K.mancheck, S.mancheck].

**Readouts:**
- t_late = mean teaching gene over generations 250–299;
- t50 = mean teaching gene over generations 45–55;
- score_late = mean score over generations 250–299.

| ID | Prediction | Corrected rule (batch 27) [95% CI], seeds > 0 | Original rule (batch 20) | Prior (27 / 20) | Verdict (27 / 20) |
|---|---|---|---|---|---|
| **P-1 (primary)** | t_late, cumulative − non-cumulative, K_T 20 | +0.283 [+0.130, +0.446], 13/20 [S.contrasts.P-1] | +0.635 [+0.536, +0.718], 20/20 [K.contrasts.P-1] | 0.70 / 0.85 | HIT / HIT |
| **P-2 (primary)** | t50, cumulative − non-cumulative, K_T 5 | +0.492 [+0.409, +0.571], 20/20 [S.contrasts.P-2] | +0.611 [+0.568, +0.650], 20/20 [K.contrasts.P-2] | 0.70 / 0.75 | HIT / HIT |
| P-3 | score: TFIX − IMIT and IMIT − NONE (calibration) | +167.7 and +26.5 [S.contrasts.P-3a, S.contrasts.P-3b] | +166.9 and +26.6 [K.contrasts.P-3a, K.contrasts.P-3b] | 0.90 / 0.95 | HIT / HIT |
| P-4 | t_late at K_T 60 (cumulative): CI upper < 0.2 | 0.610 [0.443, 0.766] [S.contrasts.P-4] | 0.285 [0.144, 0.444] [K.contrasts.P-4] | 0.70 / 0.75 | miss / miss |

Cell means, corrected rule (batch 27), with the original rule (batch 20) in brackets:

| | NONE | IMIT | IMIT_NC | TFIX | K5 cum / non-cum | K20 cum / non-cum | K60 cum / non-cum |
|---|---|---|---|---|---|---|---|
| t, generations 250–299 | 0 | 0 | 0 | 1 | 0.91 / 0.90 (0.91 / 0.76) | 0.90 / 0.62 (0.91 / 0.28) | 0.61 / 0.08 (0.29 / 0.08) |
| t, generations 45–55 | – | – | – | – | 0.89 / 0.39 (0.90 / 0.29) | 0.70 / 0.17 (0.80 / 0.16) | 0.09 / 0.08 (0.07 / 0.08) |
| score, generations 250–299 | 8.6 | 35.2 | 44.0 | 202.9 | 187 / 213 (186 / 202) | 187 / 149 (188 / 101) | 134 / 51 (74 / 51) |

Values: [S.cells.*, K.cells.*].

- **The prediction holds under both rules, but the bug inflated it.** At intermediate cost, teaching takes over the
  cumulative populations under either rule.
  - In the non-cumulative world it is much more common under the corrected rule: mean 0.62 against 0.28.
  - Per seed it is bimodal: 12 of 20 seeds above 0.6, 7 below 0.3, range 0.11–0.92 [R.b27.nc_K20.*].
  - The paired difference has median +0.01 [R.b27.nc_K20.median_paired_diff], and the non-cumulative mean was
    still rising (0.56 at generations 200–249, 0.62 at 250–299 [R.b27.nc_K20.mean_200_249]). So at this horizon
    the contrast is partly a difference in waiting time.
  - Under the original rule, only 2 of 20 non-cumulative seeds exceeded 0.6. They ranged from 0.12 to 0.82, and
    the mean was still rising from 0.25 to 0.28 [R.b20.K20_nc.*].
  - So the corrected reading is that cumulative culture makes teaching evolve **more reliably and sooner**, not
    that the non-cumulative world excludes it.
  - At low cost, teaching evolves in both worlds under both rules, but much faster when culture is cumulative.
- **Why the bug mattered.** The non-cumulative world is where a free copy of a taught model's whole repertoire
  undercuts the value of teaching one's own offspring.
  - Removing the free copy raised non-cumulative K_T 20 teaching from 0.28 to 0.62, and its score from 101 to 149
    (unpaired: different seeds).
  - The cumulative K_T 5 and K_T 20 cells barely moved.
  - **Cumulative K_T 60 did move:** t_late rose from 0.29 to 0.61. Under batch 22's bands, batch 27's 20 seeds
    were 13 HIGH, 1 MID and 6 LOW, against 5 / 0 / 15 in batch 20 [R.b27.K60_bands, R.b20.K60.bands].
  - The 1000-generation corrected-rule batches at the same N do not show a comparable shift at 300 generations:
    HIGH share 0.40 in batch 27 block B (50 seeds) and in batch 28 N100 (30 seeds)
    [R.corrected_high300.b27_blockB, Q.by_N.100.shares.300]. Against those, 13 of 20 is unlikely
    (binomial P(≥ 13 | 20, 0.4) = 0.02 [R.b27_K60_binom_p]), so the block A value is at least partly seed sampling.
- **The calibration arms** are unchanged by the rule: their imitated models never know more than 80 steps.
  - Imitation alone plateaus at about 35 steps in the cumulative world and 44 in the non-cumulative one. Two things
    limit it: copying errors break chains (cumulative world only), and each imitated step costs half a trial,
    which leaves fewer trials to learn new steps.
  - Teaching every newborn carries knowledge to about 200 steps, where the learner's trial budget binds.
- **P-4 missed under both rules because the K_T 60 seeds split** (exploratory).
  - Under batch 22's registered bands, batch 20's cumulative K_T 60 seeds were 5 HIGH, 15 LOW and 0 MID
    [R.b20.K60.bands]. Two LOW seeds at 0.20 and 0.22 [X.b20.K60.per_seed.values] were probably taking off inside
    the readout window.
  - In batch 27 (corrected rule) the bands were 13 HIGH, 1 MID and 6 LOW, and 14 of 20 seeds crossed 0.5
    [R.b27.K60_bands]. The split is therefore present under both rules.
  - In batch 20, cumulative minus non-cumulative t has mean +0.21 [+0.07, +0.36] [X.b20.K60.cum_minus_nc]. Only 10
    of 20 seeds are positive, with median −0.002 [R.b20.K60.diff_sign], so the mean is carried by the few seeds that
    took off.
  - The split is studied in batches 22–27.

## 4. Batch 22: a fresh-seed check of the split (pre-registered)

*Batches 22, 24 and 26 ran under the original (buggy) rule. Their central K_T 60 contrast and the waiting time are
re-checked under the corrected rule in §7.*

`prereg/b22_k3_bistability.md`.
- 100 fresh seeds each at K_T 60, cumulative and non-cumulative, plus 50 cumulative seeds each at K_T 45 and 75; 300
  generations. Gate passed [B.mancheck].
- **Registered modes:** LOW t < 0.3, MID 0.3–0.6, HIGH > 0.6. HIGH seeds ended at t_late 0.68–0.91
  [R.b22.high_tlate].
- **Erratum to the prereg's basis:** it says 2 of batch 20's 20 K_T 60 seeds were between 0.3 and 0.6. In fact
  none were (5 HIGH, 15 LOW). The registered test does not depend on this.

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | K_T 60 cumulative is bimodal: MID ≤ 0.10 and 0.10 ≤ HIGH ≤ 0.60 | LOW 0.55, MID 0.02, HIGH 0.43 [B.modes.TEVO_K60.*] | 0.65 | HIT |
| **P-2 (primary)** | HIGH share, cumulative − non-cumulative | +0.43 [+0.34, +0.53] [B.P-2] | 0.8 | HIT |

- **Histogram.** The cumulative K_T 60 seeds form two clean modes. Seeds per 0.1-wide bin of t from 0 to 1: 51, 2,
  2, 1, 1, 0, 1, 1, 29, 12 [B.modes.TEVO_K60.hist].
- **Non-cumulative:** every seed is in the lowest bin [B.modes.TEVO_NC_K60.hist].
- *Exploratory:*
  - The HIGH share falls with cost: 0.86 at K_T 45, 0.43 at 60, 0.10 at 75 [B.P-3_exploratory.*].
  - HIGH populations end with far longer chains than LOW ones: 185 vs 36 steps [X.b22.score_by_mode].
- *Exploratory trajectory analysis* (`repro/b22_trajectory.py`, after scoring):
  - HIGH and LOW seeds look alike over the first 20 generations: mean t 0.078 vs 0.079, score 32.4 vs 32.3
    [T.HIGH.t_early, T.LOW.t_early, T.HIGH.score_early, T.LOW.score_early]. Take-off happens much later, so this is
    only a weak test of whether the outcome is set early.
  - Take-off (first t > 0.5) among seeds HIGH by generation 300 is widely spread: median generation 131, 10–90%
    range 46–241 [T.HIGH.takeoff_gen.*]. These figures are right-censored at 300, so they are biased early.
  - **Corrected (draft 1 and `b22_RESULTS.md` said "3 LOW seeds crossed 0.5 and fell back"):** the 3 LOW seeds that
    crossed 0.5 did so at generations 290, 291 and 298, and the 2 MID seeds at 279 and 280. All five were late
    take-offs inside the 250–299 readout window [R.crossers.b22.late_takeoff_gens_not_high_at_300].
  - Of all 48 seeds that crossed 0.5, only one later dipped below it, to 0.48, and none returned to LOW
    [R.crossers.b22.*].
  - The misstated fall-back was part of the stated basis of the batch 24 prereg. Batch 24's registered test does not
    depend on it.
  - The spread of take-off times suggested that the split is a snapshot of a waiting-time process. Batch 24 tests
    this.

## 5. Batch 24: a waiting time, not a fixed split (pre-registered)

`prereg/b24_k3_escape.md`.
- 100 fresh seeds at K_T 60, cumulative, run for 1000 generations. Gate passed [E.mancheck].
- **Interpretation registered in advance:**
  - a rising HIGH share with no fall-backs means stochastic escape into a state that is kept;
  - a flat share means a stable split.

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | HIGH share at 1000 − at 300 > 0 | +0.53 [+0.43, +0.63] [E.P1] | 0.75 | HIT |
| **P-2 (primary)** | HIGH kept (≤ 1 seed HIGH at 300 not HIGH at 1000) | 0 fall-backs [E.P2.fallback] | 0.8 | HIT |

| Horizon (generations) | LOW | MID | HIGH |
|---|---|---|---|
| 300 | 0.63 | 0.01 | 0.36 |
| 600 | 0.32 | 0.01 | 0.67 |
| 1000 | 0.10 | 0.01 | 0.89 |

Values: [E.shares.*].
- **Survival** of the no-teaching state (share of seeds not yet escaped), every 100 generations from 0 to 1000: 1.00,
  0.91, 0.77, 0.63, 0.46, 0.38, 0.29, 0.23, 0.18, 0.12, 0.10 [E.survival.*].
- **Median waiting time:** 378.5 generations, with censored seeds counted as never escaping [E.median_escape].
- **Escapes:** 90 of 100 seeds escaped [E.n_escaped]. None fell back, and none ever dipped below 0.5 after
  crossing; the lowest post-crossing t was 0.501 [R.crossers.b24.*].
- **Hazard** (exploratory, escapes per seed at risk per 100 generations): 0.09, 0.15, 0.18, 0.27, 0.17, 0.24, 0.21,
  0.22, 0.33, 0.17 [R.b24.hazard]. There is a lag of 100–200 generations, then roughly 0.2 per 100 generations.
  (`b24_RESULTS.md` said "more slowly later"; corrected by erratum.)

What this shows, and what it does not:
- **The split at 300 generations was a snapshot.** Batch 22's 300-generation HIGH share (0.43) and batch 24's (0.36)
  do not differ: two-proportion z = 1.01, p = 0.31 [R.b22_vs_b24_z].
- **LOW is metastable, not a permanent alternative.** The no-teaching state is a selective attractor: t sits at
  about 0.07–0.08 at the default SD. At N = 100 it is left after a finite waiting time.
  - So this is ordinary stochastic escape between two states, not evidence against two attractors.
  - The waiting time may depend on N, the mutation SD (0.05), the founders' t and the recipe length. Version 2 (§9)
    varied N and the SD; the founders' t and the recipe length were not varied.
  - We expected drift-driven escape to become rarer in larger populations. Batch 28 found the opposite (§8).
- **HIGH was never lost within 1000 generations.** That is all that "kept" means here.
- **What escape looks like** (exploratory; seeds whose take-off came at generation ≥ 100, aligned on that
  generation [R.aligned.*]):

  | Generations before take-off | Batch 22 (n = 33): t / score | Batch 24 (n = 81): t / score |
  |---|---|---|
  | 100 | 0.080 / 34.4 | 0.072 / 35.5 |
  | 50 | 0.072 / 35.2 | 0.074 / 35.4 |
  | 20 | 0.080 / 35.6 | 0.085 / 35.8 |
  | 10 | 0.124 / 37.2 | 0.129 / 37.1 |
  | 5 | 0.210 / 44.4 | 0.225 / 46.5 |
  | 1 | 0.461 / 74.2 | 0.453 / 73.1 |

  Seeds that never crossed 0.5 have the same chain length (score about 35 at generations 100–149 and 250–299
  [R.aligned.b22.never_crossed.*]).
  - The chain does **not** lengthen slowly before take-off. It is flat at about 35 in every population until
    about 10 generations before take-off.
  - Then t and the chain rise together.
  - Draft 1 compared a score of 56 "just before take-off" with 32 "early" [T.HIGH.score_before_takeoff]. That
    comparison measured the take-off itself, so it is withdrawn as evidence of a prior build-up.
- **Candidate mechanism (hypothesis, not tested directly; revised after batch 28, §8):**
  1. Over 10–20 generations, mean t rises from about 0.08 towards 0.2 [R.aligned.*].
     - Version 2 (§9) tests parts of what follows:
       - a seeded lineage with both high t and a long chain is sufficient for escape;
       - the escape rate rises steeply with the mutational SD of t;
       - the effect of N was detected only at SD 0.05.
     - Whether the rise is driven by selection on rare lineages or by drift was not resolved.
  2. More taught newborns keep longer chains.
  3. Longer chains make teaching more valuable to the parent's lineage, so selection takes t to fixation.

## 6. Batch 26: the non-cumulative world over 1000 generations (pre-registered)

`prereg/b26_k3_nc_escape.md`. This batch removes the asymmetry between the cumulative world (run for 1000
generations) and the non-cumulative world (run for only 300).
- 100 fresh seeds, non-cumulative, K_T 60, 1000 generations, on PIT. Gate passed [N.mancheck].

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | HIGH share at 1000: non-cumulative < cumulative (batch 24; unpaired) | 0.00 vs 0.89, −0.89 [−0.95, −0.83] [N.P1.*] | 0.9 | HIT |

- **No escape:** no non-cumulative seed crossed t 0.5 in 1000 generations [N.nc_n_escaped].
- **The gene stayed low:** the teaching gene never exceeded 0.15 in any seed or generation [R.b26.max_t].
- **The contrast:** at the same cost and population size, the cumulative world's median wait is about 380
  generations [E.median_escape]. The non-cumulative world's wait is longer than 1000 generations in every seed. A finite but much
  longer wait is not excluded.

## 7. Batch 27, block B: the high-cost contrast under the corrected rule (pre-registered)

Batches 22–26 ran under the original rule. Block B of batch 27 repeats the decisive K_T 60 comparison under the
corrected rule.
- **Runs:** cumulative vs non-cumulative, 50 fresh seeds each, 1000 generations (`prereg/b27_k3_strict_budget.md`).
- **Two slips in the frozen batch 27 prereg:** its smoke note says 8 differ pairs where the spec has 7, and it
  calls block B "smaller N" where it means fewer seeds (N is 100).

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| **P-5 (primary)** | HIGH share at 1000: cumulative − non-cumulative > 0 (unpaired) | 0.84 − 0.00 = +0.84 [+0.74, +0.94] [S.contrasts.P-5] | 0.70 | HIT |

- **Cumulative world:**
  - 42 of 50 seeds took off; median waiting time 448.5 generations, with censored seeds counted as never escaping
    [R.b27.cum_K60_escape.*]. Under the original rule (batch 24) the median was 378.5 [E.median_escape].
  - No seed that was HIGH at 600 had fallen back by 1000 [S.blockB_fallback.cum].
  - The two corrected-rule estimates of the N = 100 median wait are 448.5 (here) and 340.5 (batch 28), 399.5 pooled
    [R.corrected_N100_median.median]. The corrected rule does not clearly change the waiting time.
  - Survival every 100 generations from 0 to 1000: 1.00, 0.86, 0.70, 0.60, 0.52, 0.48, 0.36, 0.24, 0.22, 0.18, 0.16
    [S.blockB_survival.cum.*].
- **Non-cumulative world:** no seed took off [S.blockB_survival.nc.*].
- **Conclusion:** the qualitative picture of §4–6 does not depend on the bug. At high cost, teaching arrives in
  the cumulative world after a waiting time, and not in the non-cumulative world within 1000 generations.

## 8. Batches 28 and 28b: population size (pre-registered, corrected rule)

Red-team review 1 argued that escape is a drift event and should become rarer in larger populations. Batch 28 tested
this with the waiting time; batch 28b asked whether the cumulative vs non-cumulative contrast survives at the
extremes.
- **Batch 28** (`prereg/b28_k3_popsize.md`): cumulative, K_T 60, N = 50, 100 and 200; 30 fresh seeds each; 1000
  generations; on PIT and msi. Gate passed [Q.mancheck].
- **Batch 28b** (`prereg/b28b_k3_popsize_nc.md`): non-cumulative at N = 50 and 200; 20 fresh seeds each. It was
  added at the lead's request after batch 28 was frozen. Gate passed [U.mancheck].
  - **Timing, as far as the files show:** the 28b prereg text was begun at 08:38:59 and frozen at 08:39:13
    (research-repository commit 4217724). The first batch 28 job had finished at 08:39:11, so batch 28 output
    existed on disk at the freeze. We did not read it, but this cannot be verified.
  - 28b's predictions concern the non-cumulative arm, which never escapes in any batch. Its N 200 prediction had
    a 0.50 prior.

| ID | Prediction | Result | Prior | Verdict |
|---|---|---|---|---|
| **28 P-1 (primary)** | HIGH share at 1000: N 50 − N 200 > 0 | −0.30 [−0.50, −0.10] [Q.contrasts.P-1] | 0.80 | miss (reversed) |
| **28 P-2 (primary)** | HIGH share at 1000: N 100 − N 200 > 0 | −0.20 [−0.40, −0.03] [Q.contrasts.P-2] | 0.65 | miss (reversed in sign; Fisher exact p = 0.08) |
| **28b P-1 (primary)** | N 50: cumulative − non-cumulative HIGH share | 0.63 − 0.00 = +0.63 [+0.47, +0.80] [U.contrasts.P-1] | 0.85 | HIT |
| 28b P-2 | N 200: cumulative − non-cumulative HIGH share | 0.93 − 0.00 = +0.93 [+0.83, +1.00] [U.contrasts.P-2] | 0.50 | HIT |
| 28b P-3 | no non-cumulative seed HIGH at 1000, either N | 0 of 40 [U.contrasts.P-3] | 0.75 | HIT |

| N | HIGH at 300 / 600 / 1000 | Median wait (generations) | Escaped |
|---|---|---|---|
| 50 | 0.20 / 0.57 / 0.63 | 542.5 | 19/30 |
| 100 | 0.40 / 0.67 / 0.73 | 340.5 | 23/30 |
| 200 | 0.67 / 0.83 / 0.93 | 199.0 | 29/30 |

Values: [Q.by_N.*]. No fall-backs at any N [Q.by_N.*.fallback]. Non-cumulative seeds never crossed t 0.5; their
maximum t was 0.19 at N 50 and 0.13 at N 200 [U.reported.*].

- **The registered expectation was wrong.**
  - The prereg fixed in advance that a P-1 miss would be reported as "escape was insensitive to N over 50–200".
    The data show more than insensitivity: N 50 vs N 200 is reversed, with a CI excluding 0 and Fisher exact p =
    0.01 [R.b28_fisher.*].
  - We therefore report escape as faster in larger populations. This directional reading is post hoc: two-sided,
    and not the registered interpretation.
  - N 100 vs N 200 alone is borderline (p = 0.08).
  - This is inconsistent with the simplest drift-over-a-barrier account (Lande 1985 models drift of a trait mean
    between adaptive peaks; applying it to a gene held low by clipping and mutation is an analogy).
  - At the time we proposed that a lineage combining high t with a long chain arises more often in a larger
    population. Version 2 (§9) did not support that "supply" reading. An effect of N was detected only at SD 0.05.
- **"Delayed, not ruled out" is not specific to N = 100.** Within N 50–200 at SD 0.05 it holds more strongly as N
  grows.
  N = 200 is still a small population, and much larger N is untested.
- **The cumulative vs non-cumulative contrast holds at every N tested, and widens with N.**

## 9. Version 2: what limits escape (batches 31, 34 and 35, pre-registered, corrected rule)

All three batches are cumulative, K_T 60, `STRICT_BUDGET 1`, 1000 generations, 30 fresh seeds per arm, on msi.
- **Simulator options added:**
  - Batch 31 added founder seeding (SEED_N, SEED_T, SEED_K).
  - Batch 35 added a mixture mutation kernel (JUMP_P, JUMP_SD).
  - Each defaults to off. The code diff between the shipped files shows each change is a default-off addition; the
    log-identity checks are reported in each prereg.
- **Smoke tests** ran on the scored seed tags for 4 generations. In batch 31 that already contains the SEEDTK
  escape (generation 1); one line of it was read before freezing (prereg disclosure).
- **Commits:** the remote checkout commit changed mid-batch in each batch. Each batch ran a single simulator (one
  code CRC per batch), so this is harmless.
- **Readouts:**
  - HIGH: mean t over the 50 generations before a horizon is above 0.6.
  - Escape: the first generation with t > 0.5.
  - E100: escaped by generation 100.

### 9a. Batch 31: seeding and mutational supply (`prereg/b31_k3_escape_mechanism.md`)
- **Arms (N 100):**
  - BASE;
  - mutation SD of t 0.10 or 0.025 (SD10, SD025);
  - 10 founders seeded with t 0.9 and no chain (SEEDT);
  - 10 founders seeded with t 0.9 and a 150-step chain (SEEDTK);
  - 10 founders seeded with the chain only (SEEDK).
- **Gate:** passed [M.mancheck].
- **Disclosure:** 2 lines of one SEEDTK smoke log were read before freezing: mean t 0.67 at generation 1, i.e. that
  seed's escape. They bear on P-1–P-3. See the outcome caveat below.

| ID | Prediction | Result [95% CI] | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | E100: SEEDTK − BASE > 0 | +0.77 [+0.60, +0.90] [M.contrasts.P-1] | 0.75 | HIT |
| **P-2 (primary)** | E100: SEEDTK − SEEDT > 0 (high t alone is not enough) | +0.87 [+0.73, +0.97] [M.contrasts.P-2] | 0.65 | HIT |
| **P-3 (primary)** | E100: SEEDTK − SEEDK > 0 (a chain alone is not enough) | +0.67 [+0.50, +0.83] [M.contrasts.P-3] | 0.60 | HIT |
| P-4 | HIGH at 1000: SD10 − SD025 > 0 | +0.93 [+0.83, +1.00] [M.contrasts.P-4] | 0.70 | HIT |

| Arm | E100 | HIGH at 300 / 1000 | Median escape (gens) | Mean t, gens 1–10 |
|---|---|---|---|---|
| BASE (SD 0.05) | 0.23 | 0.47 / 0.80 | 323.5 | 0.08 |
| SD10 | 0.77 | 0.97 / 1.00 | 69.5 | 0.10 |
| SD025 | 0.00 | 0.07 / 0.07 | > 1000 | 0.09 |
| SEEDT | 0.13 | 0.43 / 0.97 | 340.0 | 0.08 |
| SEEDTK | 1.00 | 1.00 / 1.00 | 1.0 | 0.87 |
| SEEDK | 0.33 | 0.40 / 0.93 | 342.0 | 0.10 |

Values: [M.arms.*].

- **High-t founders without a chain are purged in generation 1.** With t = 0.9 and a generation-0 chain of about 9
  steps, their fecundity falls to the floor. Mean t over generations 1–10 is 0.08. A long chain without high t did
  not speed escape in median either.
- **Founders with both escape in generation 1, in every seed, and stay HIGH.**
  - This is partly mechanical: seeded at generation 0, they have fecundity about 97 against about 3.5 for the rest,
    so they are about 75% of the generation-1 parents.
  - What the batch shows is **sufficiency** of a 10% dose of both, not that both are necessary for natural escape.
  - Moderate t alone was not tried.
- **Our reading at the time** went beyond batch 31's registered interpretation. We read it as "escape is limited by
  the per-generation *supply* of such variants". Batch 34 did not support that (§9b).

### 9b. Batch 34: mutation SD × population size (`prereg/b34_k3_supply_by_N.md`)
- **Arms:** SD 0.025, 0.05 or 0.10, each at N 50 and N 200. Gate passed [Y.mancheck].

| ID | Prediction | Result [95% CI] | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | N 50: HIGH at 1000, SD 0.10 − SD 0.025 > 0 | +0.90 [+0.77, +1.00] [Y.contrasts.P-1] | 0.85 | HIT |
| **P-2 (primary)** | N 200: the same | +0.97 [+0.90, +1.00] [Y.contrasts.P-2] | 0.70 | HIT |
| P-3 | SD 0.025: HIGH at 1000, N 200 − N 50 > 0 | −0.07 [−0.17, 0.00] [Y.contrasts.P-3] | 0.55 | miss |

| SD of t | N 50: median escape (escaped) | N 200: median escape (escaped) |
|---|---|---|
| 0.025 | > 1000 (3/30) | > 1000 (1/30) |
| 0.05 | 554 (23/30) | 220 (29/30) |
| 0.10 | 52 (30/30) | 52 (30/30) |

Values: [Y.arms.*].

- **The mutation SD dominates.** An effect of a fourfold larger population was detected only at SD 0.05,
  replicating batch 28. The other SDs could not detect one:
  - at SD 0.025, escapes were too rare (4 in 60 seeds; P-3 is a miss, not evidence of no effect);
  - at SD 0.10 the median was at its floor, though the N 200 tail was shorter (q90 93 vs 193 generations)
    [V.tail.*].
  - No SD × N interaction test was registered.
- **Supply alone does not explain it.** Equal N·SD² gave very unequal waits (exploratory): 220 generations at N 200,
  SD 0.05 against 52 at N 50, SD 0.10.
- **The hypothesis we then registered:** escape needs a single large jump in t.

### 9c. Batch 35: rare large jumps vs many moderate steps at matched pre-clip variance (`prereg/b35_k3_jump_kernel.md`)
- **Arms (N 100):**
  - Gaussian SD 0.025 (G025);
  - Gaussian SD 0.051 (G051);
  - a mixture with SD 0.025 plus jumps of SD 0.2 with probability 0.05 (J05);
  - a mixture with SD 0.025 plus jumps of SD 0.4 with probability 0.0125 (J0125).
  - Both mixtures match G051's per-birth variance before clipping at 0.
  - With JUMP_P > 0 the random stream diverges from generation 1, so the pairing with Gaussian arms is nominal.
- **Gate:** passed [J.mancheck].

| ID | Prediction | Result [95% CI] | Prior | Verdict |
|---|---|---|---|---|
| **P-1 (primary)** | HIGH at 300: J05 − G051 > 0 (large jumps escape faster) | −0.47 [−0.67, −0.23] [J.contrasts.P-1] | 0.60 | miss (reversed) |
| **P-2 (primary)** | HIGH at 1000: J05 − G025 > 0 | +0.63 [+0.40, +0.83] [J.contrasts.P-2] | 0.85 | HIT |
| P-3 | HIGH at 300: J0125 − J05 > 0 | −0.03 [−0.20, +0.13] [J.contrasts.P-3] | 0.50 | miss |

| Arm | HIGH at 300 / 1000 | Median escape (gens) | Escaped |
|---|---|---|---|
| G025 | 0.03 / 0.07 | > 1000 | 2/30 |
| G051 | 0.63 / 0.87 | 209.5 | 26/30 |
| J05 | 0.17 / 0.70 | 714.5 | 21/30 |
| J0125 | 0.13 / 0.53 | 895.0 | 16/30 |

Values: [J.arms.*].

- **The large-jump hypothesis is refuted.**
  - The interpretation registered for a reversed P-1 was: "many small steps beat rare large ones."
  - The difference is clear in HIGH at 300 (0.63 vs 0.17) [J.arms.*].
  - G051's 0.63 is high against other N 100, SD 0.05 batches under the corrected rule (0.40–0.47)
    [M.arms.BASE.HIGH300, Q.by_N.100.shares.300, R.corrected_high300.b27_blockB]. So the size of the gap is less
    certain than its direction.
- **But "the typical step sets the rate" does not follow.** J05 and G025 share the same typical step, yet differ
  sharply (21/30 vs 2/30 escaped; P-2) [J.arms.*].
- **A live alternative: the low-state background of t.** The kernels hold different backgrounds of t in the
  no-teaching state.
  - **Window:** per seed, the mean t from generation 100 to 30 generations before escape, or to 999 if the seed
    never escaped. Seeds escaping before generation 131 are excluded, so the SD 0.10 values rest on few seeds.

  | Arm | Background t [V.lowstate.b35.*] |
  |---|---|
  | G025 | 0.050 |
  | J0125 | 0.052 |
  | J05 | 0.057 |
  | G051 | 0.075 |

  - **Plausible cause, not checked** (only mean t is logged): large upward jumps are quickly selected out by the
    teaching cost, and large downward jumps are clipped at 0.
  - **Across kernel classes, escape speed rises with this background** [V.lowstate.*]. The background is
    approximately the expected share of taught newborns from which escape starts.
  - **It is not the only factor:**
    - At SD 0.05, N changes the wait at a constant background (0.074–0.075).
    - J0125 escapes far more often than G025 at almost the same background (0.052 vs 0.050), so rare jumps may also
      help directly.
  - The background was not matched across kernels, so batch 35 cannot separate "step shape" from "background
    level". The background is itself set by the kernel, so it is a mediator, not an independent cause.

### 9d. What version 2 concludes
1. **Sufficiency:** a seeded lineage (10% of founders) with both a high teaching gene and a long chain escapes at once
   and stays (batch 31). Necessity for natural escape was not tested.
2. **Rate:** escape speeds up strongly with the mutational SD of the teaching gene (batches 31, 34 and 35).
   - At matched pre-clip variance, Gaussian steps beat a rare-jump mixture.
   - The kernels' different low-state backgrounds of t are a live explanation for the Gaussian–mixture difference.
     Neither the background nor the step shape alone accounts for all arms.
   - An effect of N was detected only at SD 0.05.
3. **Readings now withdrawn:** batch 31's "supply of variants" (not supported by batch 34) and the "large jump"
   hypothesis (refuted by batch 35).
4. **Untested:** lineage-level dynamics, whether the background level of t or the step shape matters, other K_T.
   A decisive follow-up would match the low-state background across kernels.

## 10. Limitations

- **One simple model.**
  - Vertical teaching only; fixed fidelities (0.99 teaching, 0.9 imitation); one recipe length.
  - Social learning paid in the learner's trial budget. Batches 22–26 (the split and the waiting time) ran under the
    buggy rule; only the K_T 60 contrast and its waiting time were re-checked under the corrected rule.
  - Asexual reproduction; 100 agents except in batches 28, 28b and 34 (50 and 200).
  - Different fidelities, oblique teaching or kin structure could change the thresholds.
- **"Cumulative vs not" is one contrast** (ordered vs independent steps). Real cultural traits vary in how much
  they build on each other.
- **Population size.** N was varied only from 50 to 200, at K_T 60 (at SD 0.05 in batches 28 and 28b; at SD 0.025,
  0.05 and 0.10 in batch 34). Much larger populations are untested.
- **Horizons.** "Never lost" and "never escaped" hold within 1000 generations.
- **The cost levels** were chosen after one-seed pilots (disclosed). The confirmatory runs used fresh seeds.
- **The mechanism.** Version 2 tested its ingredients: seeding (batch 31) and the mutation kernel (batches 34 and
  35). The lineage-level dynamics, and the exact roles of selection and drift during the rise, were not traced.
  Only K_T 60 and N 50–200 were studied.
  - The kernels' low-state backgrounds of t were not matched, which limits batch 35's inference.
  - Only mean t is logged, so the population spread of t cannot be checked.
  - A decisive follow-up would match the background across kernels, or log the SD of t.
- **Provenance.** The freeze commits are in the authors' private research repository and cannot be checked from
  this repository. What can be checked here:
  - every scored run's `config.json` records the CRC32 of the simulator it ran;
  - freeze commits and clock times: batch 20 21413e9 (04:54:03), 22 a0a760d (06:21:58), 24 06fdae8 (07:33:27),
    26 b92435f (07:56:23), 27 9dbc45a (08:12:21), 28 1a19fc3 (08:37:36), 28b 4217724 (08:39:13), 31 3fa9a74
    (08:57:06), 34 32b7e87 (09:31:26), 35 4f7f927 (10:03:27);
  - the first run of each batch in the runner logs starts after its freeze. Batch 28b is the exception discussed
    in §8: its runs started after its freeze, but a batch 28 job had already finished;
  - all registered files, including the prereg texts, match their registered hashes [C.sha.*];
  - the "written from" times in the batch 31, 34 and 35 prereg headers are file-creation times, not writing times.

## 11. Related work

- Fogarty, Strimling & Laland (2011, *Evolution*): teaching evolves more easily under cumulative culture.
- Castro & Toro (2004, *PNAS*; 2014, *J Theor Biol*): parental evaluative feedback and teaching in cumulative cultural
  evolution.
- Kline (2015, *Behav Brain Sci*): a functional taxonomy of teaching.
- Caro & Hauser (1992, *Q Rev Biol*): the functional definition of teaching in animals.
- Lewis & Laland (2012, *Phil Trans R Soc B*): transmission fidelity and cumulative culture.
- Nakata & Takezawa (2023, *Sci Rep*): conditions under which faithful transmission through teaching promotes
  cumulative cultural evolution; task difficulty moderates the benefit.
- Kirby, Cornish & Smith (2008, *PNAS*): iterated learning and cumulative cultural evolution in the laboratory.
- Lande (1985, *PNAS*): the expected time for drift between adaptive peaks rises roughly exponentially with
  population size. This was the basis of batch 28's prediction, which failed.

## 12. Data and code

- **`repro/`:**
  - the simulators:
    - `k3_sim.py` (batch 35; every option defaults to off);
    - `k3_sim_b31.py` (batches 31 and 34);
    - `k3_sim_b27.py` (batches 27–28b);
    - `k3_sim_b20.py` (batches 20–26, unchanged);
  - the frozen scorers `b20_score.py`, `b22_score.py`, `b24_score.py`, `b26_score.py`, `b27_score.py`, `b28_score.py`,
    `b28b_score.py`, `b31_score.py`, `b34_score.py` and `b35_score.py`, with
    `b24_score_d1.py` for deviation D1;
  - `readout_guard.py`, the manipulation check `mancheck.py`, and the trajectory analysis `b22_trajectory.py`;
  - `analysis/p10_extra.py`, `analysis/p10_rt1.py` and `analysis/p10_v2.py`.
  - All run outputs are in `runs/j2live/` and the queues in `runs/`. `reproduce_numbers.py` prints every number.
- **`prereg/`:** the pre-registrations with their hash files, specs, results notes, errata and deviations; the
  prereg checklist; the runner logs.
- **`reviews/`:** red-team reviews 1, 2 and v2-1, with the responses.

## References

- Caro, T. M. & Hauser, M. D. (1992). Is there teaching in nonhuman animals? *Quarterly Review of Biology* 67, 151–174.
- Castro, L. & Toro, M. A. (2004). The evolution of culture: from primate social learning to human culture. *PNAS*
  101, 10235–10240.
- Castro, L. & Toro, M. A. (2014). Cumulative cultural evolution: the role of teaching. *Journal of Theoretical
  Biology* 347, 74–83.
- Fogarty, L., Strimling, P. & Laland, K. N. (2011). The evolution of teaching. *Evolution* 65, 2760–2770.
- Kirby, S., Cornish, H. & Smith, K. (2008). Cumulative cultural evolution in the laboratory: An experimental
  approach to the origins of structure in human language. *PNAS* 105, 10681–10686.
- Kline, M. A. (2015). How to learn about teaching: an evolutionary framework for the study of teaching behavior in
  humans and other animals. *Behavioral and Brain Sciences* 38, e31.
- Lande, R. (1985). Expected time for random genetic drift of a population between stable phenotypic states. *PNAS*
  82, 7641–7645.
- Lewis, H. M. & Laland, K. N. (2012). Transmission fidelity is the key to the build-up of cumulative culture.
  *Philosophical Transactions of the Royal Society B* 367, 2171–2180.
- Nakata, K. & Takezawa, M. (2023). Conditions under which faithful cultural transmission through teaching promotes
  cumulative cultural evolution. *Scientific Reports* 13, 20986.
