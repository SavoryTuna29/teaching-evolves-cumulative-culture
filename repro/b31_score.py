"""Batch 31 scorer (designs/b31_k3_escape_mechanism.md; frozen with it). Cumulative K_T 60, N 100, STRICT_BUDGET 1,
1000 generations; arms BASE SD10 SD025 SEEDT SEEDTK SEEDK; tags _b31s00..29: <root>/k3_<arm>_b31_<b>/<tag>/log.csv.
Escape = first generation with t > 0.5 (never = +inf); E100 = escaped by generation 100; HIGH = mean t over 950-999 > 0.6.
  P-1 E100 SEEDTK - BASE > 0; P-2 E100 SEEDTK - SEEDT > 0; P-3 E100 SEEDTK - SEEDK > 0; P-4 HIGH SD10 - SD025 > 0
  (paired bootstrap over tags, B 10000, seed 12345; HIT = direction with CI excluding 0)
  python b31_score.py [--root runs/j2live] [--out runs/b31_score.json]"""
import argparse
import csv
import json
import math
import os

import numpy as np

ARMS = ["BASE", "SD10", "SD025", "SEEDT", "SEEDTK", "SEEDK"]
TAGS = [f"_b31s{i:02d}" for i in range(30)]


def load(root, arm):
    out = {}
    for b in range(3):
        d = os.path.join(root, f"k3_{arm}_b31_{b}")
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                return None
        except Exception:
            return None
        for t in TAGS[b * 10:b * 10 + 10]:
            tt = np.array([float(x["t"]) for x in csv.DictReader(open(os.path.join(d, t, "log.csv")))])
            up = np.flatnonzero(tt > 0.5)
            e = int(up[0]) if len(up) else math.inf
            out[t] = dict(esc=e, e100=float(e <= 100), h300=float(tt[250:300].mean() > 0.6), h1000=float(tt[950:1000].mean() > 0.6),
                          t1_10=float(tt[1:11].mean()))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b31_score.json"))
    a = ap.parse_args()
    D = {arm: load(a.root, arm) for arm in ARMS}
    if any(v is None for v in D.values()):
        print("pending"); return
    rng = np.random.default_rng(12345)
    C = {}
    for pid, (x, y, k) in {"P-1": ("SEEDTK", "BASE", "e100"), "P-2": ("SEEDTK", "SEEDT", "e100"),
                           "P-3": ("SEEDTK", "SEEDK", "e100"), "P-4": ("SD10", "SD025", "h1000")}.items():
        d = np.array([D[x][t][k] - D[y][t][k] for t in TAGS])
        bs = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
        ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
        C[pid] = dict(mean=float(d.mean()), ci=ci, verdict="HIT" if d.mean() > 0 and ci[0] > 0 else "miss")
    rep = {arm: dict(E100=float(np.mean([D[arm][t]["e100"] for t in TAGS])), HIGH300=float(np.mean([D[arm][t]["h300"] for t in TAGS])),
                     HIGH1000=float(np.mean([D[arm][t]["h1000"] for t in TAGS])),
                     median_escape=float(np.median([D[arm][t]["esc"] for t in TAGS])),
                     survival={g: float(np.mean([D[arm][t]["esc"] > g for t in TAGS])) for g in (0, 10, 50, 100, 200, 300, 500, 1000)},
                     t_gen1_10=float(np.mean([D[arm][t]["t1_10"] for t in TAGS]))) for arm in ARMS}
    out = dict(verdicts={k: v["verdict"] for k, v in C.items()}, contrasts=C, arms=rep)
    json.dump(out, open(a.out, "w"), indent=1, default=str)
    print(out["verdicts"])


if __name__ == "__main__":
    main()
