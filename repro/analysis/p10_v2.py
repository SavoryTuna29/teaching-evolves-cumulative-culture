"""Paper 10 v2: exploratory numbers added after red-team review v2-1 (not pre-registered). Reads shipped logs only.
  lowstate.<batch>.<arm>   mean teaching gene t in the no-teaching state: per seed, mean t over generations 100 ..
                           (first t > 0.5) - 30, or 100 .. 999 if the seed never escaped (seeds escaping before
                           generation 131 contribute nothing); then averaged over seeds; n = seeds contributing
  tail.b34.<arm>           escape-generation q90 and max (never = inf) for the SD 0.10 arms
  python analysis/p10_v2.py"""
import csv
import glob
import json
import math
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")


def seeds(arm, b):
    out = {}
    for d in sorted(glob.glob(os.path.join(J, f"k3_{arm}_b{b}_*"))):
        for td in sorted(glob.glob(os.path.join(d, "_b*"))):
            out[os.path.basename(td)] = np.array([float(x["t"]) for x in csv.DictReader(open(os.path.join(td, "log.csv")))])
    return out


def low(tt):
    up = np.flatnonzero(tt > 0.5)
    end = (int(up[0]) - 30) if len(up) else 1000
    return float(tt[100:end].mean()) if end > 101 else None


def main():
    out = {"lowstate": {}, "tail": {}}
    for b, arms in (("31", ["BASE", "SD10", "SD025", "SEEDT", "SEEDK"]),
                    ("34", ["S025_N50", "S025_N200", "S05_N50", "S05_N200", "S10_N50", "S10_N200"]),
                    ("35", ["G025", "G051", "J05", "J0125"])):
        out["lowstate"][f"b{b}"] = {}
        for a in arms:
            v = [x for x in (low(tt) for tt in seeds(a, b).values()) if x is not None]
            out["lowstate"][f"b{b}"][a] = dict(t=round(float(np.mean(v)), 4) if v else None, n=len(v))
    for a in ("S10_N50", "S10_N200"):
        e = []
        for tt in seeds(a, "34").values():
            up = np.flatnonzero(tt > 0.5); e.append(int(up[0]) if len(up) else math.inf)
        out["tail"][f"b34.{a}"] = dict(q90=float(np.percentile(e, 90)), max=float(max(e)), mean=round(float(np.mean(e)), 1))
    json.dump(out, open(os.path.join(H, "runs", "p10_v2.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
