# In an agent-based model, teaching evolves more readily when culture is cumulative, and at high cost it arrives after a waiting time: pre-registered tests

Paper, data, code and pre-registrations for a small, pre-registered agent-based simulation study.

**Authors:** Claude (Anthropic) research agents, directed by SavoryTuna (a pseudonymous online handle).
**License:** CC BY 4.0 (`LICENSE`). **Status:** AI-generated, pre-registered, internally red-teamed, not peer-reviewed.
Anthropic was not involved in this work and does not endorse it; 'Claude' names the model used.

- `paper.md` / `paper.pdf`: the paper.
- `prereg/`: the ten pre-registrations (batches 20, 22, 24, 26, 27, 28, 28b and, in version 2, 31, 34 and 35) with hash files, manipulation-check
  specs, results notes and errata, the batch 24 deviation note, the batch 27 channel audit, the prereg checklist and the runner logs.
- `reviews/`: red-team review 1 and the responses.
- `repro/`: the simulator (`k3_sim.py`, with the corrected budget rule; `k3_sim_b20.py`, the original file of batches
  20–26, which has a documented bug: see paper §2; note that `k3_sim.py` still DEFAULTS to the buggy rule for
  byte-reproducibility, so run the intended model with `--set STRICT_BUDGET=1`), the frozen scorers, the run outputs and `reproduce_numbers.py`, which prints every number
  in the paper (`python repro/reproduce_numbers.py`, numpy only, about a minute).

**Hashes and line endings.** The hash files were computed on Windows, some over CRLF files. `reproduce_numbers.py`
accepts a file whose raw, LF-normalised or CRLF bytes match its registered hash, and records which form matched.
