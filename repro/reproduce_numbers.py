"""Paper 10: re-derive every number quoted in paper.md from the shipped run outputs (numpy only; no simulator is run).
    python reproduce_numbers.py      # prints each number with its label and writes numbers.json
Label prefixes:
  C.  hash checks (accepting raw, LF-normalised or CRLF bytes; C.sha.*.match records which) and run counts
  K.  batch 20 (b20_score.py, frozen with prereg/b20_k3_teaching.md); K.mancheck = its registered gate
  B.  batch 22 (b22_score.py); B.mancheck
  E.  batch 24 (b24_score_d1.py = frozen b24_score.py + deviation D1); E.frozen_scorer_rc records the frozen scorer's
      crash on the reported median; E.mancheck
  N.  batch 26 (b26_score.py): non-cumulative K_T 60 over 1000 generations, compared with batch 24; N.mancheck
  S.  batch 27 (b27_score.py): batch 20 design + K_T 60 escape contrast under STRICT_BUDGET 1 (red team M1); S.mancheck
      k3_sim_b27.py is the batch 27 simulator (STRICT_BUDGET 0 reproduces batches 20-26); k3_sim_b20.py is the batch 20
      simulator byte for byte (its CRC32 3445299262 is the code_crc32 in every batch 20-26 run config)
  Q.  batch 28 (b28_score.py): cumulative K_T 60 escape at N 50 / 100 / 200 (corrected rule); Q.mancheck
  U.  batch 28b (b28b_score.py): non-cumulative K_T 60 at N 50 / 200 vs batch 28; U.mancheck
  M.  batch 31 (b31_score.py): escape mechanism (founder seeding, mutation SD); M.mancheck
  Y.  batch 34 (b34_score.py): mutation SD x N; Y.mancheck
  J.  batch 35 (b35_score.py): jump vs Gaussian mutation kernels at matched variance; J.mancheck
  k3_sim.py is the batch 35 simulator; k3_sim_b31.py (batches 31, 34) and k3_sim_b27.py (batches 27-28b) are the
  earlier files; each adds only options that default to off, verified log-identical in each prereg
  V.  version 2 exploratory numbers after red-team review v2-1 (analysis/p10_v2.py)
  T.  batch 22 exploratory trajectory analysis (b22_trajectory.py)
  X.  exploratory post-scoring numbers (analysis/p10_extra.py)
  R.  exploratory numbers added in response to red-team review 1 (analysis/p10_rt1.py)
Interval values are {mean, ci: [2.5%, 97.5%], ...} (percentile bootstrap over seeds, B 10000, seed 12345)."""
import hashlib
import json
import os
import subprocess
import sys

H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, "..", "prereg")
REG = {"k3_sim_b27.py": ("b27_k3_strict_budget.sha256", "k3_sim.py"), "k3_sim_b31.py": ("b31_k3_escape_mechanism.sha256", "k3_sim.py"),
       "k3_sim.py": "b35_k3_jump_kernel.sha256",
       "b31_score.py": "b31_k3_escape_mechanism.sha256", "../prereg/mancheck_b31.json": "b31_k3_escape_mechanism.sha256",
       "runs/b31_queue_msi.json": "b31_k3_escape_mechanism.sha256", "../prereg/b31_k3_escape_mechanism.md": "b31_k3_escape_mechanism.sha256",
       "b34_score.py": "b34_k3_supply_by_N.sha256", "../prereg/mancheck_b34.json": "b34_k3_supply_by_N.sha256",
       "runs/b34_queue_msi.json": "b34_k3_supply_by_N.sha256", "../prereg/b34_k3_supply_by_N.md": "b34_k3_supply_by_N.sha256",
       "b35_score.py": "b35_k3_jump_kernel.sha256", "../prereg/mancheck_b35.json": "b35_k3_jump_kernel.sha256",
       "runs/b35_queue_msi.json": "b35_k3_jump_kernel.sha256", "../prereg/b35_k3_jump_kernel.md": "b35_k3_jump_kernel.sha256",
       "k3_sim_b20.py": ("b20_k3_teaching.sha256", "k3_sim.py"),
       "b27_score.py": "b27_k3_strict_budget.sha256",
       "b28_score.py": "b28_k3_popsize.sha256", "../prereg/mancheck_b28.json": "b28_k3_popsize.sha256",
       "runs/b28_queue_pit.json": "b28_k3_popsize.sha256", "runs/b28_queue_msi.json": "b28_k3_popsize.sha256",
       "../prereg/b28_k3_popsize.md": "b28_k3_popsize.sha256",
       "b28b_score.py": "b28b_k3_popsize_nc.sha256", "../prereg/mancheck_b28b.json": "b28b_k3_popsize_nc.sha256",
       "runs/b28b_queue_pit.json": "b28b_k3_popsize_nc.sha256", "runs/b28b_queue_msi.json": "b28b_k3_popsize_nc.sha256",
       "../prereg/b28b_k3_popsize_nc.md": "b28b_k3_popsize_nc.sha256", "../prereg/mancheck_b27.json": "b27_k3_strict_budget.sha256",
       "runs/b27_queue_pit.json": "b27_k3_strict_budget.sha256", "../prereg/b27_k3_strict_budget.md": "b27_k3_strict_budget.sha256",
       "b20_score.py": "b20_k3_teaching.sha256", "readout_guard.py": "b20_k3_teaching.sha256",
       "mancheck.py": "b20_k3_teaching.sha256", "b22_score.py": "b22_k3_bistability.sha256", "b24_score.py": "b24_k3_escape.sha256",
       "../prereg/mancheck_b20.json": "b20_k3_teaching.sha256", "../prereg/mancheck_b22.json": "b22_k3_bistability.sha256",
       "../prereg/mancheck_b24.json": "b24_k3_escape.sha256", "runs/b20_queue_msi.json": "b20_k3_teaching.sha256",
       "runs/b22_queue_msi.json": "b22_k3_bistability.sha256", "runs/b24_queue_msi.json": "b24_k3_escape.sha256",
       "b26_score.py": "b26_k3_nc_escape.sha256", "../prereg/mancheck_b26.json": "b26_k3_nc_escape.sha256",
       "runs/b26_queue_pit.json": "b26_k3_nc_escape.sha256",
       "../prereg/b20_k3_teaching.md": "b20_k3_teaching.sha256", "../prereg/b22_k3_bistability.md": "b22_k3_bistability.sha256",
       "../prereg/b24_k3_escape.md": "b24_k3_escape.sha256", "../prereg/b26_k3_nc_escape.md": "b26_k3_nc_escape.sha256"}
OUT = {}


def hash_match(path, reg_hash):
    raw = open(path, "rb").read()
    lf = raw.replace(b"\r\n", b"\n")
    for mode, b in (("raw", raw), ("lf", lf), ("crlf", lf.replace(b"\n", b"\r\n"))):
        if hashlib.sha256(b).hexdigest() == reg_hash:
            return mode
    return None


def registered(regfile, path):
    base = os.path.basename(path)
    if isinstance(regfile, tuple):  # (hash file, registered name): the batch 20 simulator, shipped as k3_sim_b20.py
        regfile, base = regfile
    for line in open(os.path.join(P, regfile), encoding="utf-8"):
        p = line.split()
        if len(p) == 2 and os.path.basename(p[1].lstrip("*")) == base:
            return p[0]
    raise SystemExit(f"{path} not in {regfile}")


def run(args, check=True, capture=False):
    return subprocess.run([sys.executable] + args, cwd=H, check=check, text=True,
                          stdout=subprocess.PIPE if capture else subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                          env=dict(os.environ, PYTHONIOENCODING="utf-8"))


def mancheck(spec):
    r = run(["mancheck.py", spec, "--root", "runs/j2live"], check=False, capture=True)
    return dict(passed=r.returncode == 0, lines=[ln for ln in r.stdout.splitlines() if not ln.startswith("PASS field")])


def flat(prefix, d, depth=0):
    for k, v in d.items():
        key = f"{prefix}.{k}"
        if isinstance(v, dict) and not ({"mean", "ci"} <= set(v)) and depth < 3:
            flat(key, v, depth + 1)
        else:
            OUT[key] = v


def main():
    for path, reg in REG.items():
        mode = hash_match(os.path.join(H, path), registered(reg, path))
        regname = reg[0] if isinstance(reg, tuple) else reg
        OUT[f"C.sha.{os.path.basename(path)}.{regname.split('.')[0]}"] = dict(matches_registered=mode is not None, match=mode)
        if mode is None:
            raise SystemExit(f"{path} does not match its registered hash in {regname}")
    for key, spec, score, out in (("K", "mancheck_b20.json", ["b20_score.py"], "b20_score.json"),
                                  ("B", "mancheck_b22.json", ["b22_score.py"], "b22_score.json")):
        OUT[f"{key}.mancheck"] = mancheck(os.path.join("..", "prereg", spec))
        run(score)
        flat(key, json.load(open(os.path.join(H, "runs", out))))
    OUT["E.mancheck"] = mancheck(os.path.join("..", "prereg", "mancheck_b24.json"))
    OUT["E.frozen_scorer_rc"] = run(["b24_score.py"], check=False).returncode
    run(["b24_score_d1.py"])
    flat("E", json.load(open(os.path.join(H, "runs", "b24_score.json"))))
    OUT["N.mancheck"] = mancheck(os.path.join("..", "prereg", "mancheck_b26.json"))
    run(["b26_score.py"])
    flat("N", json.load(open(os.path.join(H, "runs", "b26_score.json"))))
    OUT["S.mancheck"] = mancheck(os.path.join("..", "prereg", "mancheck_b27.json"))
    run(["b27_score.py"])
    flat("S", json.load(open(os.path.join(H, "runs", "b27_score.json"))))
    OUT["Q.mancheck"] = mancheck(os.path.join("..", "prereg", "mancheck_b28.json"))
    run(["b28_score.py"])
    flat("Q", json.load(open(os.path.join(H, "runs", "b28_score.json"))))
    OUT["U.mancheck"] = mancheck(os.path.join("..", "prereg", "mancheck_b28b.json"))
    run(["b28b_score.py"])
    flat("U", json.load(open(os.path.join(H, "runs", "b28b_score.json"))))
    for key, spec, sc, out in (("M", "mancheck_b31.json", "b31_score.py", "b31_score.json"),
                               ("Y", "mancheck_b34.json", "b34_score.py", "b34_score.json"),
                               ("J", "mancheck_b35.json", "b35_score.py", "b35_score.json")):
        OUT[f"{key}.mancheck"] = mancheck(os.path.join("..", "prereg", spec))
        run([sc])
        flat(key, json.load(open(os.path.join(H, "runs", out))))
    run(["analysis/p10_v2.py"])
    flat("V", json.load(open(os.path.join(H, "runs", "p10_v2.json"))))
    run(["b22_trajectory.py"])
    t = json.load(open(os.path.join(H, "runs", "b22_trajectory.json")))
    flat("T", {k: v for k, v in t.items() if k != "per_seed"})
    run(["analysis/p10_extra.py"])
    flat("X", json.load(open(os.path.join(H, "runs", "p10_extra.json"))))
    run(["analysis/p10_rt1.py"])
    flat("R", json.load(open(os.path.join(H, "runs", "p10_rt1.json"))))
    jd = os.path.join(H, "runs", "j2live")
    OUT["C.jobs"] = {b: sum(1 for d in os.listdir(jd) if f"_b{b}_" in d) for b in ("20", "22", "24", "26", "27", "27e", "28", "28b", "31", "34", "35")}
    json.dump(OUT, open(os.path.join(H, "numbers.json"), "w"), indent=1, default=float)
    for k, v in OUT.items():
        print(k, json.dumps(v, default=float))


if __name__ == "__main__":
    main()
