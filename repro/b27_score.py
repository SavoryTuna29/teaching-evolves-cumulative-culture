"""Batch 27 scorer (designs/b27_k3_strict_budget.md; frozen with it). STRICT_BUDGET 1 on every run.
Block A: <root>/k3_<name>_b27_<b>/<tag>/log.csv, tags _b27s00.._b27s19, 300 generations; readouts and P-1..P-4 as
batch 20 (t_late gens 250-299, t50 gens 45-55, score_late gens 250-299; paired bootstrap over tags, B 10000, seed 12345).
Block B: <root>/k3_TEVO_K60_b27e_<b> and k3_TEVO_NC_K60_b27e_<b>, tags _b27e00.._b27e49, 1000 generations; HIGH at
1000 = mean t over 950-999 > 0.6. P-5: HIGH share cumulative - non-cumulative > 0, unpaired bootstrap, CI excl. 0.
Reported: batch 20 cell means beside the batch 27 ones (unpaired), mean transmitted per newborn, Block B survival.
  python b27_score.py [--root runs/j2live] [--out runs/b27_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

from readout_guard import require

B = 10000
TAGS = [f"_b27s{i:02d}" for i in range(20)]
ETAGS = [f"_b27e{i:02d}" for i in range(50)]
NAMES = ["NONE", "IMIT", "TFIX", "IMIT_NC", "TEVO_K5", "TEVO_NC_K5", "TEVO_K20", "TEVO_NC_K20", "TEVO_K60", "TEVO_NC_K60"]


class Cells:
    def __init__(self):
        self.c = {}

    def cell(self, a):
        return self.c[a]


def rows(d, t):
    return list(csv.DictReader(open(os.path.join(d, t, "log.csv"))))


def done(d):
    try:
        return "minutes" in json.load(open(os.path.join(d, "config.json")))
    except Exception:
        return False


def load_a(root, bid, tags):
    c = Cells()
    for n in NAMES:
        c.c[n] = {t: None for t in tags}
        for b in range(4):
            d = os.path.join(root, f"k3_{n}_{bid}_{b}")
            if not done(d):
                continue
            for t in tags:
                if not os.path.isfile(os.path.join(d, t, "log.csv")):
                    continue
                r = rows(d, t)
                w = lambda g0, g1, k: float(np.mean([float(x[k]) for x in r if g0 <= int(x["gen"]) <= g1]))  # noqa: E731
                c.c[n][t] = dict(t_late=w(250, 299, "t"), t50=w(45, 55, "t"), score_late=w(250, 299, "score"),
                                 transmitted=w(1, 299, "transmitted"))
    return c


def load_b(root, name):
    out = {}
    for b in range(5):
        d = os.path.join(root, f"k3_{name}_b27e_{b}")
        if not done(d):
            return None
        for t in ETAGS[b * 10:b * 10 + 10]:
            tt = np.array([float(x["t"]) for x in rows(d, t)])
            up = np.flatnonzero(tt > 0.5)
            out[t] = dict(t1000=float(tt[950:1000].mean()), t600=float(tt[550:600].mean()), esc=int(up[0]) if len(up) else None)
    return out


def boot(x, rng):
    bs = x[rng.integers(0, len(x), (B, len(x)))].mean(1)
    return [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b27_score.json"))
    a = ap.parse_args()
    c = load_a(a.root, "b27", TAGS)
    cu, nc = load_b(a.root, "TEVO_K60"), load_b(a.root, "TEVO_NC_K60")
    if not all(v is not None for n in NAMES for v in c.cell(n).values()) or cu is None or nc is None:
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
    hc = np.array([float(v["t1000"] > 0.6) for v in cu.values()])
    hn = np.array([float(v["t1000"] > 0.6) for v in nc.values()])
    bs = hc[rng.integers(0, len(hc), (B, len(hc)))].mean(1) - hn[rng.integers(0, len(hn), (B, len(hn)))].mean(1)
    C["P-5"] = dict(cum=float(hc.mean()), nc=float(hn.mean()), mean=float(hc.mean() - hn.mean()),
                    ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], n=[len(hc), len(hn)])
    up = lambda v: v["mean"] > 0 and v["ci"][0] > 0  # noqa: E731
    V = {"P-1": up(C["P-1"]), "P-2": up(C["P-2"]), "P-3": up(C["P-3a"]) and up(C["P-3b"]),
         "P-4": C["P-4"]["ci"][1] < 0.2, "P-5": up(C["P-5"])}
    keys = ("t_late", "t50", "score_late", "transmitted")
    cells = {k: {n: float(np.mean([c.c[n][t][k] for t in TAGS])) for n in NAMES} for k in keys}
    old = load_a(a.root, "b20", [f"_b20s{i:02d}" for i in range(20)])
    cells_b20 = {k: {n: (float(np.mean([v[k] for v in old.c[n].values()])) if all(v is not None for v in old.c[n].values()) else None)
                     for n in NAMES} for k in keys}
    surv = {nm: {g: float(np.mean([(v["esc"] is None) or (v["esc"] > g) for v in D.values()])) for g in range(0, 1001, 100)}
            for nm, D in (("cum", cu), ("nc", nc))}
    fb = {nm: sum(1 for v in D.values() if v["t600"] > 0.6 and v["t1000"] <= 0.6) for nm, D in (("cum", cu), ("nc", nc))}
    out = dict(verdicts={k: ("HIT" if v else "miss") for k, v in V.items()}, contrasts=C, cells=cells,
               cells_b20_unpaired=cells_b20, blockB_survival=surv, blockB_fallback=fb)
    json.dump(out, open(a.out, "w"), indent=1)
    print(out["verdicts"])


if __name__ == "__main__":
    main()
