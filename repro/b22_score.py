"""Batch 22 scorer (designs/b22_k3_bistability.md; frozen with it). Reads <root>/k3_<name>_b22_<block>/<tag>/log.csv.
Per run: t_late = mean teaching gene t over generations 250-299. Modes (registered bands): LOW t_late < 0.3, MID
0.3 <= t_late <= 0.6, HIGH t_late > 0.6.
  P-1 (bimodal at K_T 60, cumulative): MID share <= 0.10 AND 0.10 <= HIGH share <= 0.60 (100 seeds).
  P-2: HIGH share, cumulative K60 > non-cumulative K60: difference with a 95% bootstrap CI excluding 0 (paired by tag).
  P-3 (exploratory, no verdict): HIGH share at K_T 45 / 60 / 75 (cumulative), with Wilson 95% intervals.
Bootstrap B 10000, seed 12345.  python b22_score.py [--root runs/j2live] [--out runs/b22_score.json]"""
import argparse
import csv
import json
import math
import os

import numpy as np

from readout_guard import require


class Cells:
    def __init__(self):
        self.c = {}

    def cell(self, a):
        return self.c[a]


PLAN = {"TEVO_K60": 100, "TEVO_NC_K60": 100, "TEVO_K45": 50, "TEVO_K75": 50}


def wilson(k, n):
    z = 1.96
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [c - h, c + h]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b22_score.json"))
    a = ap.parse_args()
    c = Cells()
    for name, ns in PLAN.items():
        c.c[name] = {f"_b22s{i:03d}": None for i in range(ns)}
        for b in range(ns // 10):
            d = os.path.join(a.root, f"k3_{name}_b22_{b}")
            try:
                if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                    continue
            except Exception:
                continue
            for t in list(c.c[name]):
                f = os.path.join(d, t, "log.csv")
                if os.path.isfile(f):
                    r = list(csv.DictReader(open(f)))
                    c.c[name][t] = dict(t_late=float(np.mean([float(x["t"]) for x in r if 250 <= int(x["gen"]) <= 299])))
    if not all(v is not None for n in PLAN for v in c.cell(n).values()):
        print("pending"); return
    require(c, list(PLAN), "t_late")
    tl = {n: np.array([c.c[n][t]["t_late"] for t in sorted(c.c[n])]) for n in PLAN}
    share = lambda x, lo, hi: float(((x >= lo) & (x <= hi)).mean())  # noqa: E731
    out = {"modes": {n: dict(low=float((x < 0.3).mean()), mid=share(x, 0.3, 0.6), high=float((x > 0.6).mean()),
                             n=len(x), high_wilson=wilson(int((x > 0.6).sum()), len(x)),
                             hist=np.histogram(x, bins=10, range=(0, 1))[0].tolist()) for n, x in tl.items()}}
    m = out["modes"]["TEVO_K60"]
    out["P-1"] = dict(mid=m["mid"], high=m["high"], verdict="HIT" if (m["mid"] <= 0.10 and 0.10 <= m["high"] <= 0.60) else "miss")
    d = (tl["TEVO_K60"] > 0.6).astype(float) - (tl["TEVO_NC_K60"] > 0.6).astype(float)
    rng = np.random.default_rng(12345)
    bs = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
    ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    out["P-2"] = dict(mean=float(d.mean()), ci=ci, verdict="HIT" if d.mean() > 0 and ci[0] > 0 else "miss")
    out["P-3_exploratory"] = {n: out["modes"][n]["high"] for n in ("TEVO_K45", "TEVO_K60", "TEVO_K75")}
    json.dump(out, open(a.out, "w"), indent=1)
    print({k: out[k]["verdict"] for k in ("P-1", "P-2")}, out["P-3_exploratory"])


if __name__ == "__main__":
    main()
