"""Batch 26 scorer (designs/b26_k3_nc_escape.md; frozen with it). Non-cumulative K_T 60, 100 seeds (_b26s000..099),
1000 generations: <root>/k3_TEVO_NC_K60_b26_<b>/<tag>/log.csv. Compared with batch 24 (cumulative K_T 60, 100 seeds,
<root>/k3_TEVO_K60_b24_<b>/<tag>/log.csv). Mode at generation 1000 from mean t over generations 950-999 (HIGH > 0.6).
  P-1 HIGH share at 1000: non-cumulative (b26) < cumulative (b24); unpaired bootstrap of the difference (B 10000,
      seed 12345), CI excluding 0.
  Reported: non-cumulative shares at 300 / 600 / 1000, survival curve every 50 generations, median waiting time
  (censored seeds = +inf; "> 1000" if fewer than half escaped), fall-backs.
  python b26_score.py [--root runs/j2live] [--out runs/b26_score.json]"""
import argparse
import csv
import json
import math
import os

import numpy as np


def load(root, name, b_id, tags):
    out = {}
    for b in range(10):
        d = os.path.join(root, f"k3_{name}_b{b_id}_{b}")
        if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
            raise SystemExit(f"unfinished {d}")
        for t in tags[b * 10:b * 10 + 10]:
            tt = np.array([float(x["t"]) for x in csv.DictReader(open(os.path.join(d, t, "log.csv")))])
            up = np.flatnonzero(tt > 0.5)
            out[t] = dict(t_h={h: float(tt[h - 50:h].mean()) for h in (300, 600, 1000)}, esc=int(up[0]) if len(up) else None)
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b26_score.json"))
    a = ap.parse_args()
    nc = load(a.root, "TEVO_NC_K60", 26, [f"_b26s{i:03d}" for i in range(100)])
    cu = load(a.root, "TEVO_K60", 24, [f"_b24s{i:03d}" for i in range(100)])
    hi = lambda D, h: np.array([float(v["t_h"][h] > 0.6) for v in D.values()])  # noqa: E731
    x, y = hi(nc, 1000), hi(cu, 1000)
    rng = np.random.default_rng(12345)
    bs = x[rng.integers(0, len(x), (10000, len(x)))].mean(1) - y[rng.integers(0, len(y), (10000, len(y)))].mean(1)
    ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    p1 = dict(nc=float(x.mean()), cum=float(y.mean()), diff=float(x.mean() - y.mean()), ci=ci,
              verdict="HIT" if x.mean() - y.mean() < 0 and ci[1] < 0 else "miss")
    esc = [v["esc"] for v in nc.values()]
    done = [e for e in esc if e is not None]
    out = dict(P1=p1, nc_shares={h: float(hi(nc, h).mean()) for h in (300, 600, 1000)},
               nc_survival={g: float(np.mean([(e is None) or (e > g) for e in esc])) for g in range(0, 1001, 50)},
               nc_median_escape=float(np.median([e if e is not None else math.inf for e in esc])) if len(done) > 50 else "> 1000",
               nc_n_escaped=len(done), nc_fallback=sum(1 for v in nc.values() if v["t_h"][600] > 0.6 and v["t_h"][1000] <= 0.6))
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "nc_survival"}))


if __name__ == "__main__":
    main()
