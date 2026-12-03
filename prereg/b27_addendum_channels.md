# Batch 27 addendum: social-channel audit (written 08:16:01 PIT clock, 2026-12-03; after freeze 9dbc45a, before any scoring)

Lead (12-03) asked for two things: audit the TEACHING path for the same over-budget pattern, and confirm that
STRICT_BUDGET applies to every social channel. This note documents the audit. It changes no code, run, readout or
prediction.

**Channels.** k3_sim.py has exactly two social channels. Both call the same function, `transmit(rng, model_know,
fid, cost)`. The STRICT_BUDGET truncation is inside `transmit`, so it applies to both. The caller then charges
`budget -= min(c, budget)`. There is no other social channel: generation 0 and all individual learning use
`life()` only.

| Channel | Who | Steps demonstrated | Fidelity | Cost to the learner | Delivered, STRICT 0 (batches 20–26) | Delivered, STRICT 1 (batch 27) |
|---|---|---|---|---|---|---|
| Teaching (vertical) | genetic parent, with probability t_parent | cumulative: the usable prefix; non-cumulative: every known step | 0.99 per step | 0.1 trials per demonstrated step | all demonstrated steps | the first floor(40 / 0.1) = 400 steps in step order, i.e. all of them |
| Imitation (oblique) | best of 3 random adults by score, when not taught | same rule | 0.9 per step | 0.5 trials per demonstrated step | all demonstrated steps; charge capped at 40 | the first floor(40 / 0.5) = 80 steps in step order; charge ≤ 40 |

**Teaching audit.**
- At most D = 300 steps can be demonstrated, so a teaching charge is at most 30 trials, below the 40-trial budget.
- The over-budget pattern therefore cannot occur on the teaching path under either rule, and STRICT 1 never
  truncates it.
- Under both rules, a taught learner pays for every step demonstrated, including steps lost to the 0.01 copy
  failure.
- So only imitation was affected by the batch 20–26 rule: draft 1's free surplus was imitation-only.

**Common to both channels.** Charges are per step demonstrated, not per step acquired. Fidelity draws apply only
to the steps copied. Copying happens before individual learning, and the learner keeps the remaining trials.
