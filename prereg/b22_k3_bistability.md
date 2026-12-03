# Batch 22 (K3 follow-up): is high-cost teaching bistable? PRE-REGISTRATION
(written from 06:21:57 PIT clock, 2026-12-03; freeze time = the git commit that adds designs/b22_k3_bistability.sha256)

Lead (12-03): report batch 20's cost-60 result as a finding, and check it on fresh seeds before any write-up
(paper 10 candidate).
**Batch 20 basis (disclosed):** at K_T 60, cumulative world, 7 of 20 seeds evolved teaching (t_late 0.20–0.91) and 13
stayed at 0.07–0.09. Only 2 of 20 were between 0.3 and 0.6.

## G25 (standard web search, 2026-12-03; beyond batch 20's)
- Castro & Toro 2004 (PNAS): parental evaluative feedback, "assessor" teaching, as the step to cumulative culture.
- Castro & Toro 2014 (J Theor Biol): the role of teaching in cumulative cultural evolution.
- Kline 2015 (BBS): a functional taxonomy of teaching (opportunity provisioning, stimulus enhancement, evaluative
  feedback, direct active teaching).
- Fogarty, Strimling & Laland 2011: teaching evolves more easily under cumulative culture (supported in batch 20).
- Nakata & Takezawa 2023: teaching and cumulative knowledge co-evolve.
- Bistability appears as a keyword in a culture-as-capital model (PMC10427485). We found no model that formally ties
  a cost threshold, bistability and teaching–culture coevolution together.
- **Candidate mechanism, stated before running:** positive feedback. Teaching raises the parent's transmissible
  knowledge, and in a cumulative world that raises the value of teaching it. So above a cost threshold the
  population can settle either with teaching (a long chain worth passing on) or without it (a short chain not worth
  the cost).

## Runs (k3_sim.py unchanged, frozen in batch 20; msi, pinned; runs/b22_queue_msi.json, 30 jobs)
- **Main:** TEVO (cumulative) and TEVO_NC at K_T 60, 100 fresh seeds each (_b22s000.._b22s099, paired by tag).
- **Exploratory:** TEVO at K_T 45 and 75, 50 seeds each.
- 300 generations, everything else as batch 20.

## Readout and predictions (b22_score.py)
- **Readout:** t_late = mean teaching gene over generations 250–299.
- **Registered modes:** LOW < 0.3; MID 0.3–0.6; HIGH > 0.6.

| ID | Prediction | Prior |
|---|---|---|
| **P-1 (primary)** | K60 cumulative is bimodal: MID share ≤ 0.10 AND 0.10 ≤ HIGH share ≤ 0.60 | 0.65 |
| **P-2 (primary)** | HIGH share, K60 cumulative − K60 non-cumulative > 0, paired-tag bootstrap CI excluding 0 | 0.8 |
| P-3 (exploratory) | HIGH share at K_T 45 / 60 / 75 (cumulative), Wilson intervals; expected to fall with cost | – |
Histograms (10 bins) are reported for every arm.

## Manipulation check (designs/mancheck_b22.json)
- **Smoke, before freezing** (4 generations, all 300 runs): PASSED. CUM / IMIT / TEACH / T_FIXED / K_T are
  recorded per arm; K60 cumulative vs non-cumulative, K45 vs K60 and K60 vs K75 have 0 identical pairs.
- **Gate, before scoring:** the same on the 300-generation runs, strict.
