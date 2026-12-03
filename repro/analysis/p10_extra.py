"""Paper 10: exploratory post-scoring numbers (not pre-registered). Reads shipped logs only.
  b20.K60.per_seed       t_late per seed, cumulative K60 (batch 20), and the count with t_late >= 0.2
  b20.K60.cum_minus_nc   t_late cumulative - non-cumulative at K60, paired over the 20 batch-20 seeds (bootstrap)
  b22.score_by_mode      mean score (generations 250-299) of HIGH and LOW seeds, cumulative K60 (batch 22)
Bootstrap B 10000, seed 12345.  python analysis/p10_extra.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")


def t_late(name, b, tag, k="t"):
    r = list(csv.DictReader(open(os.path.join(J, f"k3_{name}_b{b}", tag, "log.csv"))))
    return float(np.mean([float(x[k]) for x in r if 250 <= int(x["gen"]) <= 299]))


def main():
    out = {}
    tags = [f"_b20s{i:02d}" for i in range(20)]
    blk = lambda i: f"20_{i // 5}"  # noqa: E731
    cum = np.array([t_late("TEVO_K60", blk(i), t) for i, t in enumerate(tags)])
    nc = np.array([t_late("TEVO_NC_K60", blk(i), t) for i, t in enumerate(tags)])
    out["b20.K60.per_seed"] = dict(values=sorted(round(float(v), 3) for v in cum), n_ge_0p2=int((cum >= 0.2).sum()), n=len(cum))
    d = cum - nc
    rng = np.random.default_rng(12345)
    bs = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
    out["b20.K60.cum_minus_nc"] = dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))
    hi, lo = [], []
    for b in range(10):
        for i in range(b * 10, b * 10 + 10):
            t = f"_b22s{i:03d}"
            tl = t_late("TEVO_K60", f"22_{b}", t); sc = t_late("TEVO_K60", f"22_{b}", t, "score")
            (hi if tl > 0.6 else lo if tl < 0.3 else []).append(sc)
    out["b22.score_by_mode"] = dict(HIGH=float(np.mean(hi)), LOW=float(np.mean(lo)), n_high=len(hi), n_low=len(lo))
    json.dump(out, open(os.path.join(H, "runs", "p10_extra.json"), "w"), indent=1)
    print(json.dumps(out)[:600])


if __name__ == "__main__":
    main()
