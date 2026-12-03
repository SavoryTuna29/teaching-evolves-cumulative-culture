"""Batch 20 (K3) scorer (designs/b20_k3_teaching.md; frozen with it). Reads <root>/k3_<name>_b20_<block>/<tag>/log.csv.
Per run: t_late = mean teaching gene over generations 250-299; t50 = mean over 45-55; score_late = mean score over
250-299. Paired by seed tag (_b20s00.._b20s19; the same tag gives the same recipe and seed in every arm). Bootstrap over
tags, B 10000, seed 12345. HIT = registered direction with the 95% CI excluding 0; P-4 one-sample (CI upper < 0.2).
  python b20_score.py [--root runs/j2live] [--out runs/b20_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

from readout_guard import require

B = 10000
TAGS = [f"_b20s{i:02d}" for i in range(20)]
NAMES = ["NONE", "IMIT", "TFIX", "IMIT_NC", "TEVO_K5", "TEVO_NC_K5", "TEVO_K20", "TEVO_NC_K20", "TEVO_K60", "TEVO_NC_K60"]


class Cells:
    def __init__(self):
        self.c = {}

    def cell(self, a):
        return self.c[a]


def load(root):
    c = Cells()
    for n in NAMES:
        c.c[n] = {t: None for t in TAGS}
        for b in range(4):
            d = os.path.join(root, f"k3_{n}_b20_{b}")
            try:
                if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                    continue
            except Exception:
                continue
            for t in TAGS:
                f = os.path.join(d, t, "log.csv")
                if not os.path.isfile(f):
                    continue
                r = list(csv.DictReader(open(f)))
                w = lambda g0, g1, k: float(np.mean([float(x[k]) for x in r if g0 <= int(x["gen"]) <= g1]))  # noqa: E731
                c.c[n][t] = dict(t_late=w(250, 299, "t"), t50=w(45, 55, "t"), score_late=w(250, 299, "score"))
    return c


def boot(x, rng):
    bs = x[rng.integers(0, len(x), (B, len(x)))].mean(1)
    return [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b20_score.json"))
    a = ap.parse_args()
    c = load(a.root)
    if not all(v is not None for n in NAMES for v in c.cell(n).values()):
        print("pending"); return
    for k in ("t_late", "t50", "score_late"):
        require(c, NAMES, k)
    rng = np.random.default_rng(12345)
    d = lambda n1, n2, k: np.array([c.c[n1][t][k] - c.c[n2][t][k] for t in TAGS])  # noqa: E731
    C = {}
    for pid, (n1, n2, k) in {"P-1": ("TEVO_K20", "TEVO_NC_K20", "t_late"), "P-2": ("TEVO_K5", "TEVO_NC_K5", "t50"),
                             "P-3a": ("TFIX", "IMIT", "score_late"), "P-3b": ("IMIT", "NONE", "score_late")}.items():
        x = d(n1, n2, k)
        C[pid] = dict(mean=float(x.mean()), ci=boot(x, rng), n=len(x), pos=int((x > 0).sum()))
    x = np.array([c.c["TEVO_K60"][t]["t_late"] for t in TAGS])
    C["P-4"] = dict(mean=float(x.mean()), ci=boot(x, rng), n=len(x))
    up = lambda v: v["mean"] > 0 and v["ci"][0] > 0  # noqa: E731
    V = {"P-1": up(C["P-1"]), "P-2": up(C["P-2"]), "P-3": up(C["P-3a"]) and up(C["P-3b"]), "P-4": C["P-4"]["ci"][1] < 0.2}
    cells = {k: {n: float(np.mean([c.c[n][t][k] for t in TAGS])) for n in NAMES} for k in ("t_late", "t50", "score_late")}
    out = dict(verdicts={k: ("HIT" if v else "miss") for k, v in V.items()}, contrasts=C, cells=cells)
    json.dump(out, open(a.out, "w"), indent=1)
    print(out["verdicts"])


if __name__ == "__main__":
    main()
