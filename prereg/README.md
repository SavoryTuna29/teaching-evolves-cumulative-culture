# Pre-registrations
- `b20_k3_teaching.md` + `.sha256`, `mancheck_b20.json`, `b20_RESULTS.md`: batch 20 (main test).
- `b22_k3_bistability.md` + `.sha256`, `mancheck_b22.json`, `b22_RESULTS.md`: batch 22 (fresh-seed check of the
  K_T 60 split; its results note also holds the exploratory trajectory analysis).
- `b24_k3_escape.md` + `.sha256`, `mancheck_b24.json`, `b24_RESULTS.md`, `b24_deviations.md`: batch 24 (1000
  generations).
- `b26_k3_nc_escape.md` + `.sha256`, `mancheck_b26.json`, `b26_RESULTS.md`: batch 26 (non-cumulative, 1000
  generations).
- `b27_k3_strict_budget.md` + `.sha256`, `b27_addendum_channels.md`, `mancheck_b27.json`, `b27_RESULTS.md`: batch 27
  (the corrected budget rule).
- `b28_k3_popsize.md` + `.sha256`, `mancheck_b28.json`, `b28_RESULTS.md`: batch 28 (population size).
- `b28b_k3_popsize_nc.md` + `.sha256`, `mancheck_b28b.json`, `b28b_RESULTS.md`: batch 28b (non-cumulative at N 50 / 200).
- `PREREG_CHECKLIST.md`: the protocol (strict config, registered manipulation check).
- `runner_logs/`: the remote-pool logs (job start and end times; PIT clock).
Files registered in a `.sha256` as `designs/<name>` are shipped here as `prereg/<name>`; scorers, the simulator and
`mancheck.py` are in `../repro/`. Freeze commits (authors' research repository, not public; PIT clock, 2026-12-03):
- batch 20 21413e9 (04:54:03), 22 a0a760d (06:21:58), 24 06fdae8 (07:33:27), 26 b92435f (07:56:23),
  27 9dbc45a (08:12:21), 28 1a19fc3 (08:37:36), 28b 4217724 (08:39:13).
- Each batch's first run started after its freeze (see the runner logs).
- For 28b, one batch 28 job had already finished, at 08:39:11; see paper §8.

Hosts:
- batches 20, 22 and 24: msi (intel-1);
- batches 26 and 27: PIT;
- batches 28 and 28b: PIT and msi.

k3 runs are host-independent: numpy random draws only, no BLAS.
