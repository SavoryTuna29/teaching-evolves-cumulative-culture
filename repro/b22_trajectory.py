"""Batch 22, EXPLORATORY (after scoring; not pre-registered): trajectories of the K_T 60 cumulative populations.
For each seed: final mode (HIGH t_late > 0.6, LOW < 0.3), take-off generation (first generation with t > 0.5), the mean
teaching gene and score over generations 0-20, and the score just before take-off. Compares HIGH vs LOW seeds.
  python b22_trajectory.py [--root runs/j2live] [--out runs/b22_trajectory.json]"""
import argparse
import csv
import glob
import json
import os

import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="runs/j2live")
    ap.add_argument("--out", default="runs/b22_trajectory.json")
    a = ap.parse_args()
    rows = {}
    for d in sorted(glob.glob(os.path.join(a.root, "k3_TEVO_K60_b22_?"))):
        for t in sorted(glob.glob(os.path.join(d, "_b22s*"))):
            r = list(csv.DictReader(open(os.path.join(t, "log.csv"))))
            tt = np.array([float(x["t"]) for x in r]); sc = np.array([float(x["score"]) for x in r])
            tl = tt[250:300].mean()
            up = np.flatnonzero(tt > 0.5)
            g = int(up[0]) if len(up) else None
            rows[os.path.basename(t)] = dict(mode="HIGH" if tl > 0.6 else ("LOW" if tl < 0.3 else "MID"), takeoff=g,
                                           t_early=float(tt[:21].mean()), score_early=float(sc[:21].mean()),
                                           t_max_early=float(tt[:21].max()),
                                           score_before=float(sc[max(0, g - 5):g].mean()) if g else None,
                                           score_late=float(sc[250:300].mean()))
    out = {"per_seed": rows}
    for m in ("HIGH", "LOW"):
        v = [x for x in rows.values() if x["mode"] == m]
        out[m] = dict(n=len(v), t_early=float(np.mean([x["t_early"] for x in v])), score_early=float(np.mean([x["score_early"] for x in v])),
                      t_max_early=float(np.mean([x["t_max_early"] for x in v])), score_late=float(np.mean([x["score_late"] for x in v])))
    to = [x["takeoff"] for x in rows.values() if x["mode"] == "HIGH" and x["takeoff"] is not None]
    out["HIGH"]["takeoff_gen"] = dict(median=float(np.median(to)), q=[float(np.percentile(to, 10)), float(np.percentile(to, 90))])
    out["HIGH"]["score_before_takeoff"] = float(np.mean([x["score_before"] for x in rows.values() if x["mode"] == "HIGH" and x["score_before"] is not None]))
    out["LOW_ever_crossed_0.5"] = sum(1 for x in rows.values() if x["mode"] == "LOW" and x["takeoff"] is not None)
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "per_seed"}, indent=1))


if __name__ == "__main__":
    main()
