"""Batch 28 scorer (designs/b28_k3_popsize.md; frozen with it). TEVO K_T 60, STRICT_BUDGET 1, N in {50, 100, 200},
30 seeds each (_b28s00..29), 1000 generations: <root>/k3_TEVO_K60_N<n>_b28_<b>/<tag>/log.csv. HIGH at 1000 = mean t
over generations 950-999 > 0.6; escape = first generation with t > 0.5 (never = +inf).
  P-1 HIGH share N50 - N200 > 0; P-2 HIGH share N100 - N200 > 0; unpaired bootstrap over seeds (B 10000, seed 12345),
      CI excluding 0.
  python b28_score.py [--root runs/j2live] [--out runs/b28_score.json]"""
import argparse
import csv
import json
import math
import os

import numpy as np

TAGS = [f"_b28s{i:02d}" for i in range(30)]
NS = (50, 100, 200)


def load(root, n):
    out = {}
    for b in range(3):
        d = os.path.join(root, f"k3_TEVO_K60_N{n}_b28_{b}")
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                return None
        except Exception:
            return None
        for t in TAGS[b * 10:b * 10 + 10]:
            tt = np.array([float(x["t"]) for x in csv.DictReader(open(os.path.join(d, t, "log.csv")))])
            up = np.flatnonzero(tt > 0.5)
            out[t] = dict(t_h={h: float(tt[h - 50:h].mean()) for h in (300, 600, 1000)}, esc=int(up[0]) if len(up) else math.inf)
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b28_score.json"))
    a = ap.parse_args()
    D = {n: load(a.root, n) for n in NS}
    if any(v is None or len(v) != 30 for v in D.values()):
        print("pending"); return
    hi = {n: np.array([float(D[n][t]["t_h"][1000] > 0.6) for t in TAGS]) for n in NS}
    rng = np.random.default_rng(12345)
    C = {}
    for pid, (x, y) in {"P-1": (50, 200), "P-2": (100, 200)}.items():
        bx, by = hi[x], hi[y]
        bs = bx[rng.integers(0, 30, (10000, 30))].mean(1) - by[rng.integers(0, 30, (10000, 30))].mean(1)
        ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
        C[pid] = dict(mean=float(bx.mean() - by.mean()), ci=ci, verdict="HIT" if bx.mean() > by.mean() and ci[0] > 0 else "miss")
    rep = {n: dict(shares={h: float(np.mean([D[n][t]["t_h"][h] > 0.6 for t in TAGS])) for h in (300, 600, 1000)},
                   median_escape=float(np.median([D[n][t]["esc"] for t in TAGS])),
                   n_escaped=int(sum(np.isfinite(D[n][t]["esc"]) for t in TAGS)),
                   survival={g: float(np.mean([D[n][t]["esc"] > g for t in TAGS])) for g in range(0, 1001, 100)},
                   fallback=int(sum(D[n][t]["t_h"][600] > 0.6 and D[n][t]["t_h"][1000] <= 0.6 for t in TAGS))) for n in NS}
    out = dict(verdicts={k: v["verdict"] for k, v in C.items()}, contrasts=C, by_N=rep)
    json.dump(out, open(a.out, "w"), indent=1, default=str)
    print(out["verdicts"])


if __name__ == "__main__":
    main()
