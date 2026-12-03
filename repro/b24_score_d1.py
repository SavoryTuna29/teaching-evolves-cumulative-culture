"""b24_score_d1.py = frozen b24_score.py + deviation D1 (designs/b24_deviations.md): the reported median waiting
time treats never-escaped seeds as censored (infinite). Verdict rules unchanged.
Batch 24 scorer (designs/b24_k3_escape.md; frozen with it). Reads <root>/k3_TEVO_K60_b24_<b>/<tag>/log.csv, 100 seeds
(_b24s000.._b24s099), K_T 60, cumulative world, 1000 generations.
Per seed: mode at horizon H in {300, 600, 1000} from mean t over generations H-50..H-1 (HIGH > 0.6, LOW < 0.3, else MID);
escape generation = first generation with t > 0.5 (None if never).
  P-1 HIGH share at 1000 - HIGH share at 300 > 0: paired bootstrap over seeds (B 10000, seed 12345), CI excluding 0.
  P-2 HIGH is absorbing: at most 1 seed HIGH at 300 is not HIGH at 1000.
  Reported: HIGH/MID/LOW shares at each horizon; the survival curve S(g) = share of seeds not yet escaped at
  generation g (every 50); median waiting time (or "> 1000"); number of seeds that crossed 0.5 and later fell LOW.
  python b24_score.py [--root runs/j2live] [--out runs/b24_score.json]"""
import argparse
import csv
import json
import math
import os

import numpy as np

from readout_guard import require

TAGS = [f"_b24s{i:03d}" for i in range(100)]
HZ = (300, 600, 1000)


class Cells:
    def __init__(self):
        self.c = {}

    def cell(self, a):
        return self.c[a]


def mode(v):
    return "HIGH" if v > 0.6 else ("LOW" if v < 0.3 else "MID")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b24_score.json"))
    a = ap.parse_args()
    c = Cells(); c.c["K60"] = {t: None for t in TAGS}
    for b in range(10):
        d = os.path.join(a.root, f"k3_TEVO_K60_b24_{b}")
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                continue
        except Exception:
            continue
        for t in TAGS[b * 10:b * 10 + 10]:
            r = list(csv.DictReader(open(os.path.join(d, t, "log.csv"))))
            tt = np.array([float(x["t"]) for x in r])
            up = np.flatnonzero(tt > 0.5)
            c.c["K60"][t] = dict(t_h={h: float(tt[h - 50:h].mean()) for h in HZ}, esc=int(up[0]) if len(up) else None,
                                 low_after_cross=bool(len(up) and tt[950:1000].mean() < 0.3), t_late=float(tt[950:1000].mean()))
    if not all(v is not None for v in c.cell("K60").values()):
        print("pending"); return
    require(c, ["K60"], "t_late")
    V = c.c["K60"]
    shares = {h: {m: float(np.mean([mode(V[t]["t_h"][h]) == m for t in TAGS])) for m in ("LOW", "MID", "HIGH")} for h in HZ}
    x = np.array([float(mode(V[t]["t_h"][1000]) == "HIGH") - float(mode(V[t]["t_h"][300]) == "HIGH") for t in TAGS])
    rng = np.random.default_rng(12345)
    bs = x[rng.integers(0, len(x), (10000, len(x)))].mean(1)
    p1 = dict(mean=float(x.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
    fallback = sum(1 for t in TAGS if mode(V[t]["t_h"][300]) == "HIGH" and mode(V[t]["t_h"][1000]) != "HIGH")
    esc = [V[t]["esc"] for t in TAGS]
    surv = {g: float(np.mean([(e is None) or (e > g) for e in esc])) for g in range(0, 1001, 50)}
    done = sorted(e for e in esc if e is not None)
    med = float(np.median([e if e is not None else math.inf for e in esc])) if len(done) > 50 else "> 1000"  # D1
    out = dict(shares=shares, P1=dict(p1, verdict="HIT" if p1["mean"] > 0 and p1["ci"][0] > 0 else "miss"),
               P2=dict(fallback=fallback, verdict="HIT" if fallback <= 1 else "miss"), survival=surv,
               median_escape=med, n_escaped=len(done),
               crossed_then_low=sum(1 for t in TAGS if V[t]["low_after_cross"]))
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "survival"}))


if __name__ == "__main__":
    main()
