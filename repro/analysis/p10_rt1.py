"""Paper 10: exploratory numbers added in response to red-team review 1 (not pre-registered). Reads shipped logs only.
  aligned.<batch>      seeds whose first t > 0.5 is at generation >= 100, aligned on that generation: mean t and score
                       at offsets -100, -50, -20, -10, -5, -1 (M2); never-crossers' mean score at generations 0-20,
                       100-149, 250-299
  crossers.<batch>     seeds that ever crossed t 0.5 within the run; how many later dipped below 0.5; lowest
                       post-crossing t; first-crossing generations of seeds that end LOW or MID at 300 (M3)
  b20.K60.bands        batch 20 cumulative K60 under the registered batch 22 bands (LOW < 0.3, MID 0.3-0.6, HIGH > 0.6)
  b20.K60.diff_sign    seeds with cumulative - non-cumulative t_late > 0 at K60, and the median difference (m2)
  b20.K20_nc           per-seed t_late range of non-cumulative K20, seeds > 0.3 and > 0.6, arm mean at 200-249 (m1)
  b22.high_tlate       range of t_late among batch 22 HIGH seeds (n4)
  b24.hazard           per-capita escape hazard per 100 generations (escapes in the interval / seeds not yet
                       escaped at its start) (m4)
  b22_vs_b24_z         two-proportion z for the HIGH share at 300 generations, batch 22 vs batch 24
  b27.nc_K20           per-seed t_late range of non-cumulative K20 under STRICT_BUDGET 1, seeds > 0.6 and < 0.3
  b27.cum_K60_escape   block B cumulative K60: seeds that crossed 0.5, median first-crossing generation (never = +inf)
  b27.K60_bands        batch 27 block A cumulative K_T 60 under batch 22's bands; seeds that crossed 0.5 (review 2, M1)
  b27.nc_K20 extras    median paired cum - non-cum t_late at K_T 20, non-cumulative mean at 200-249 (review 2, m4)
  corrected_high300    HIGH share at 300 generations, corrected rule, N 100: batch 27 block B (review 2, M1)
  corrected_N100_median pooled median escape, corrected rule, N 100: batch 27 block B + batch 28 N100 (review 2, m3)
  b28_fisher           two-sided Fisher exact p for batch 28 HIGH at 1000, N50 vs N200 and N100 vs N200 (review 2, m3)
  b27_K60_binom_p      P(X >= HIGH count | Bin(20, 0.4)), the block A K_T 60 HIGH count vs the 0.40 seen at N 100 elsewhere
  b26.max_t            maximum mean t over all non-cumulative K60 seed-generations of batch 26 (1000 generations)
  python analysis/p10_rt1.py"""
import csv
import glob
import json
import math
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")


def logs(name, b):
    out = {}
    for d in sorted(glob.glob(os.path.join(J, f"k3_{name}_b{b}_*"))):
        for td in sorted(glob.glob(os.path.join(d, "_b*"))):
            r = list(csv.DictReader(open(os.path.join(td, "log.csv"))))
            out[os.path.basename(td)] = dict(t=np.array([float(x["t"]) for x in r]), s=np.array([float(x["score"]) for x in r]))
    return out


def first_cross(t):
    up = np.flatnonzero(t > 0.5)
    return int(up[0]) if len(up) else None


def aligned(L):
    offs = (-100, -50, -20, -10, -5, -1)
    al = {o: ([], []) for o in offs}
    never = []
    n = 0
    for v in L.values():
        g = first_cross(v["t"])
        if g is None:
            never.append(v["s"])
        elif g >= 100:
            n += 1
            for o in offs:
                al[o][0].append(v["t"][g + o]); al[o][1].append(v["s"][g + o])
    out = dict(n=n, **{f"off{o}": dict(t=round(float(np.mean(a)), 3), score=round(float(np.mean(b)), 1)) for o, (a, b) in al.items()})
    out["never_crossed"] = dict(n=len(never), **{k: round(float(np.mean([s[g0:g1 + 1].mean() for s in never])), 1)
                                                 for k, (g0, g1) in (("score_0_20", (0, 20)), ("score_100_149", (100, 149)),
                                                                     ("score_250_299", (250, 299)))})
    return out


def crossers(L):
    cr = {k: first_cross(v["t"]) for k, v in L.items()}
    cr = {k: g for k, g in cr.items() if g is not None}
    post = {k: float(L[k]["t"][g:].min()) for k, g in cr.items()}
    late = sorted(g for k, g in cr.items() if g < 300 and L[k]["t"][250:300].mean() <= 0.6)
    return dict(n_crossed=len(cr), n_dipped_below_0p5=sum(1 for v in post.values() if v < 0.5),
                min_post_cross_t=round(min(post.values()), 3), late_takeoff_gens_not_high_at_300=late)


def main():
    out = {}
    b22, b24 = logs("TEVO_K60", 22), logs("TEVO_K60", 24)
    out["aligned"] = dict(b22=aligned(b22), b24=aligned(b24))
    out["crossers"] = dict(b22=crossers(b22), b24=crossers(b24))
    tl = lambda v: float(v["t"][250:300].mean())  # noqa: E731
    c20, n20 = logs("TEVO_K60", 20), logs("TEVO_NC_K60", 20)
    x = np.array([tl(c20[k]) for k in sorted(c20)])
    out["b20.K60.bands"] = dict(LOW=int((x < 0.3).sum()), MID=int(((x >= 0.3) & (x <= 0.6)).sum()), HIGH=int((x > 0.6).sum()))
    d = np.array([tl(c20[k]) - tl(n20[k]) for k in sorted(c20)])
    out["b20.K60.diff_sign"] = dict(pos=int((d > 0).sum()), n=len(d), median=round(float(np.median(d)), 3))
    k20 = logs("TEVO_NC_K20", 20)
    y = np.array([tl(v) for v in k20.values()])
    out["b20.K20_nc"] = dict(min=round(float(y.min()), 3), max=round(float(y.max()), 3), n_gt_0p3=int((y > 0.3).sum()),
                             n_gt_0p6=int((y > 0.6).sum()), n=len(y),
                             mean_200_249=round(float(np.mean([v["t"][200:250].mean() for v in k20.values()])), 3),
                             mean_250_299=round(float(y.mean()), 3))
    hi = [tl(v) for v in b22.values() if tl(v) > 0.6]
    out["b22.high_tlate"] = dict(min=round(min(hi), 3), max=round(max(hi), 3), n=len(hi))
    esc = [first_cross(v["t"]) for v in b24.values()]
    hz = []
    for g0 in range(0, 1000, 100):
        at_risk = sum(1 for e in esc if e is None or e >= g0)
        ev = sum(1 for e in esc if e is not None and g0 <= e < g0 + 100)
        hz.append(round(ev / at_risk, 2) if at_risk else None)
    out["b24.hazard"] = hz
    h22 = sum(1 for v in b22.values() if tl(v) > 0.6); h24 = sum(1 for v in b24.values() if tl(v) > 0.6)
    n22, n24 = len(b22), len(b24)
    p = (h22 + h24) / (n22 + n24)
    z = (h22 / n22 - h24 / n24) / math.sqrt(p * (1 - p) * (1 / n22 + 1 / n24))
    out["b22_vs_b24_z"] = dict(b22=h22 / n22, b24=h24 / n24, z=round(z, 2), p_two_sided=round(math.erfc(abs(z) / math.sqrt(2)), 3))
    c27 = logs("TEVO_K60", 27)
    z = np.array([tl(v) for v in c27.values()])
    out["b27.K60_bands"] = dict(LOW=int((z < 0.3).sum()), MID=int(((z >= 0.3) & (z <= 0.6)).sum()), HIGH=int((z > 0.6).sum()),
                                crossed=sum(1 for v in c27.values() if first_cross(v["t"][:300]) is not None), n=len(z))
    cu, nc = logs("TEVO_K20", 27), logs("TEVO_NC_K20", 27)
    dd = np.array([tl(cu[k]) - tl(nc[k]) for k in sorted(cu)])
    extra_k20 = dict(median_paired_diff=round(float(np.median(dd)), 3),
                             mean_200_249=round(float(np.mean([v["t"][200:250].mean() for v in nc.values()])), 3),
                             mean_250_299=round(float(np.mean([tl(v) for v in nc.values()])), 3))
    bb = logs("TEVO_K60", "27e")
    out["corrected_high300"] = dict(b27_blockB=round(float(np.mean([v["t"][250:300].mean() > 0.6 for v in bb.values()])), 3), n=len(bb))
    q100 = logs("TEVO_K60_N100", 28)
    pooled = [first_cross(v["t"]) for v in list(bb.values()) + list(q100.values())]
    out["corrected_N100_median"] = dict(median=float(np.median([g if g is not None else math.inf for g in pooled])), n=len(pooled))
    b26 = logs("TEVO_NC_K60", 26)
    out["b26.max_t"] = round(float(max(v["t"].max() for v in b26.values())), 3)
    y = np.array([tl(v) for v in logs("TEVO_NC_K20", 27).values()])
    out["b27.nc_K20"] = dict(min=round(float(y.min()), 3), max=round(float(y.max()), 3), n_gt_0p6=int((y > 0.6).sum()),
                             n_lt_0p3=int((y < 0.3).sum()), n=len(y))
    e = [first_cross(v["t"]) for v in logs("TEVO_K60", "27e").values()]
    out["b27.cum_K60_escape"] = dict(n_crossed=sum(1 for g in e if g is not None), n=len(e),
                                     median=float(np.median([g if g is not None else math.inf for g in e])))
    out["b27.nc_K20"].update(extra_k20)
    from scipy.stats import fisher_exact
    hq = {n: [float(v["t"][950:1000].mean() > 0.6) for v in logs(f"TEVO_K60_N{n}", 28).values()] for n in (50, 100, 200)}
    fp = lambda a, b: float(fisher_exact([[sum(a), len(a) - sum(a)], [sum(b), len(b) - sum(b)]])[1])  # noqa: E731
    from scipy.stats import binom
    out["b27_K60_binom_p"] = round(float(binom.sf(out["b27.K60_bands"]["HIGH"] - 1, 20, 0.4)), 3)
    out["b28_fisher"] = dict(N50_vs_N200=round(fp(hq[50], hq[200]), 3), N100_vs_N200=round(fp(hq[100], hq[200]), 3))
    json.dump(out, open(os.path.join(H, "runs", "p10_rt1.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
