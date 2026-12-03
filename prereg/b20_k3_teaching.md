# Batch 20 (K3): teaching and the cultural ratchet. PRE-REGISTRATION
(written from 04:54:03 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b20_k3_teaching.sha256)

PROGRAMME_PLAN K3, approved by the lead (12-03) after the queue. The plan's question: does only teaching ratchet?
That question is largely set by the fidelity parameters, so it is kept as a calibration prediction (P-3). The
confirmatory question is Fogarty, Strimling & Laland (2011): **teaching evolves more readily when culture is
cumulative.**

## G25 (standard web search, 2026-12-03)
- Lewis & Laland 2012: transmission fidelity is key to cumulative culture (combination model).
- Fogarty, Strimling & Laland 2011, *Evolution*: teaching is hard to evolve under simple genetic models, but
  cumulative culture relaxes the conditions. This is the hypothesis tested here.
- Nakata & Takezawa 2023, Sci Rep: an agent-based model of teaching versus innovation time; task difficulty
  moderates teaching's benefit.
- Agent-based work showing cumulative change from simple social learning (PMC5303232).
- Cook et al. 2024 (NeurIPS): cultural accumulation in RL.
- **Our contribution:** an explicit agent-based test of Fogarty et al.'s cumulative vs non-cumulative contrast across
  a cost gradient, with an evolving teaching gene, vertical teaching, oblique payoff-biased imitation, and
  transmission paid in the learner's own trial budget.

## Model: k3_sim.py (new)
- **Recipe:** D 300 steps × A 8 actions; T 40 trials per life; N 100.
- **Cumulative world (CUM 1):** steps must be known in order. **Non-cumulative (CUM 0):** any step, any time.
- **Teaching:** vertical. With probability t_parent the genetic parent teaches; fidelity 0.99, 0.1 learner trials
  per step.
- **Imitation:** otherwise, of a best-of-3 model by score; fidelity 0.9, 0.5 trials per step.
- **Fecundity:** score + 1 − K_T·t, floored at 0.01.
- **Teaching gene:** t ∈ [0, 1], founders 0.1, mutation SD 0.05.

## Disclosure (calibration pilots before freezing; seeds _p0, _c0)
- A first version had teaching follow payoff-biased model choice (not vertical), which made teaching purely
  altruistic. It was replaced by vertical teaching, as in Fogarty et al.
- Pilot, D 300, 200 generations:
  - scores: NONE 9, IMIT 35, TFIX about 200 (limited by the learner's trial budget);
  - t at K_T 0.2: cumulative 0.88, non-cumulative 0.72.
- Cost scan, t at generation 199 (cumulative / non-cumulative):
  - K_T 5: 0.90 / 0.84, cumulative faster (0.89 vs 0.33 at generation 50);
  - K_T 20: 0.87 / 0.17;
  - K_T 60: 0.10 / 0.06.
- The cost levels and predictions below were chosen after this scan. The confirmatory runs use fresh seeds
  _b20s00.._b20s19.

## Arms (300 generations, 20 seeds each, paired by tag; msi, pinned; runs/b20_queue_msi.json, 40 jobs)
- NONE, IMIT, TFIX (t fixed 1), IMIT_NC (cumulative except IMIT_NC).
- TEVO and TEVO_NC (t evolvable) at K_T 5, 20 and 60.

## Readouts (b20_score.py)
t_late = mean t over generations 250–299; t50 = mean t over 45–55; score_late = mean score over 250–299.

## Predictions (bootstrap over tags, B 10000, seed 12345)
| ID | Contrast | Meaning | Prior |
|---|---|---|---|
| **P-1 (primary)** | t_late: TEVO_K20 − TEVO_NC_K20 > 0 | at intermediate cost, teaching evolves only/more when culture is cumulative | 0.85 |
| **P-2 (primary)** | t50: TEVO_K5 − TEVO_NC_K5 > 0 | at low cost, it evolves faster when cumulative | 0.75 |
| P-3 | score_late: TFIX − IMIT > 0 AND IMIT − NONE > 0 | calibration: teaching ratchets past imitation, imitation past individual learning | 0.95 |
| P-4 | t_late(TEVO_K60): CI upper < 0.2 | at high cost, teaching does not evolve | 0.75 |
HIT = registered direction with the 95% CI excluding 0.

## Manipulation check (designs/mancheck_b20.json)
- **Smoke, before freezing** (4 generations, all 200 runs): PASSED.
  - CUM, IMIT, TEACH, T_FIXED and K_T are recorded per arm in each run's config.json.
  - Cumulative vs non-cumulative at each K_T, K5 vs K20, K20 vs K60, NONE vs IMIT, IMIT vs TFIX and IMIT vs
    IMIT_NC: 0 identical pairs.
- **Gate, before scoring:** the same on the 300-generation runs, strict.
