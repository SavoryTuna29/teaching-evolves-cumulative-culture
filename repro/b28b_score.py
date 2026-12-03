"""Batch 28b scorer (designs/b28b_k3_popsize_nc.md; frozen with it). Non-cumulative K_T 60, STRICT_BUDGET 1, N 50 and
200, 20 seeds (_b28n00..19): <root>/k3_TEVO_NC_K60_N<n>_b28b_<b>/<tag>/log.csv; compared (unpaired) with batch 28's
cumulative arms <root>/k3_TEVO_K60_N<n>_b28_<b> (30 seeds). HIGH at 1000 = mean t over 950-999 > 0.6.
  python b28b_score.py [--root runs/j2live] [--out runs/b28b_score.json]"""
import argparse
import csv
import json
import os

import numpy as np


def load(root, pat, nblk, tags):
    out = {}
    for b in range(nblk):
        d = os.path.join(root, pat.format(b=b))
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                return None
        except Exception:
            return None
        for t in tags[b * 10:b * 10 + 10]:
            out[t] = np.array([float(x["t"]) for x in csv.DictReader(open(os.path.join(d, t, "log.csv")))])
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b28b_score.json"))
    a = ap.parse_args()
    nt, ct = [f"_b28n{i:02d}" for i in range(20)], [f"_b28s{i:02d}" for i in range(30)]
    D = {}
    for n in (50, 200):
        D[("nc", n)] = load(a.root, f"k3_TEVO_NC_K60_N{n}_b28b_{{b}}", 2, nt)
        D[("cum", n)] = load(a.root, f"k3_TEVO_K60_N{n}_b28_{{b}}", 3, ct)
    if any(v is None for v in D.values()):
        print("pending"); return
    hi = {k: np.array([float(v[950:1000].mean() > 0.6) for v in D[k].values()]) for k in D}
    rng = np.random.default_rng(12345)
    C = {}
    for pid, n in (("P-1", 50), ("P-2", 200)):
        x, y = hi[("cum", n)], hi[("nc", n)]
        bs = x[rng.integers(0, len(x), (10000, len(x)))].mean(1) - y[rng.integers(0, len(y), (10000, len(y)))].mean(1)
        ci = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
        C[pid] = dict(cum=float(x.mean()), nc=float(y.mean()), mean=float(x.mean() - y.mean()), ci=ci,
                      verdict="HIT" if x.mean() > y.mean() and ci[0] > 0 else "miss")
    nhigh = int(hi[("nc", 50)].sum() + hi[("nc", 200)].sum())
    C["P-3"] = dict(nc_high=nhigh, n=40, verdict="HIT" if nhigh == 0 else "miss")
    rep = {f"nc_N{n}": dict(escaped=int(sum((v > 0.5).any() for v in D[("nc", n)].values())),
                            max_t=round(float(max(v.max() for v in D[("nc", n)].values())), 3)) for n in (50, 200)}
    out = dict(verdicts={k: v["verdict"] for k, v in C.items()}, contrasts=C, reported=rep)
    json.dump(out, open(a.out, "w"), indent=1)
    print(out["verdicts"])


if __name__ == "__main__":
    main()
