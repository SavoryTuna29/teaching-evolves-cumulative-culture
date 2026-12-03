"""K3: teaching and the cultural ratchet (PROGRAMME_PLAN K3; designs/b20_k3_teaching.md). numpy, CPU, deterministic.

Task. A hidden recipe of D steps; step j has one correct action out of A. CUMULATIVE world (CUM = 1): step j can only
be attempted once steps 0..j-1 are known (a chain); NON-CUMULATIVE world (CUM = 0): every step can be attempted at
any time (independent sub-skills). An agent's knowledge is a boolean vector over steps; score = number of known steps.

Life (T trials of individual learning). In the cumulative world the agent works at its frontier (first unknown step);
in the non-cumulative world at a uniformly random unknown step. A trial picks an untried action at that step (memory
of failed actions per step); success makes the step known. A step is found in at most A trials.

Transmission (before individual learning; costs the LEARNER trials, so social learning competes with exploration):
  each newborn picks a MODEL: the best of TOUR random adults of the previous generation by score (payoff bias).
  - imitation (IMIT = 1): the learner observes the model's known steps; each step is acquired with probability F_I at a
    cost of C_I trials per observed step. STRICT_BUDGET 0 (batches 20-26): every observed step is received and the
    charge is capped at the budget; STRICT_BUDGET 1: copying stops once the budget is spent. In the cumulative world a step acquired after a
    missing one cannot be used until the gap is filled, so the learner keeps it but must re-find the gap itself.
  - teaching (VERTICAL, as in Fogarty, Strimling & Laland 2011): with probability t_parent (the genetic parent's
    teaching gene) the newborn's own parent teaches it: each known step is acquired with probability F_T at a cost of
    C_T trials per step (budget permitting). A newborn not taught imitates (if IMIT) a payoff-biased oblique model.
  - none (IMIT = 0 and teaching off): no transmission.
Fecundity = score + BASE - K_T * t (teaching effort paid up front, in proportion to the propensity), floored at FLOOR.
Genetic parents are drawn with probability proportional to fecundity; the teaching gene t (in [0, 1]) is inherited with
Gaussian mutation SD_T.

Logged per generation g: score mean / max; t = mean teaching gene of generation g; taught = share of generation g
taught by its parent; transmitted = mean steps acquired socially; fit = mean fecundity of generation g-1.
  python k3_sim.py --arm TEVO --tags _x0,_x1 --gens 300 --outdir DIR [--set K=V ...]"""
import argparse
import csv
import json
import os
import time
import zlib

import numpy as np

D, A, T, N = 300, 8, 40, 100
TOUR = 3
F_I, C_I = 0.9, 0.5
F_T, C_T = 0.99, 0.1
K_T = 0.2
BASE, FLOOR = 1.0, 0.01
SD_T, T0 = 0.05, 0.1
CUM = 1
IMIT = 1
TEACH = 1          # 0: no teaching possible (t forced to 0)
T_FIXED = -1.0     # >= 0: every agent's t is fixed at this value (no evolution of t)
SEED_N = 0         # batch 31: the first SEED_N founders get teaching gene SEED_T (if SEED_T >= 0) and, after their
SEED_T = -1.0      #   generation-0 life, know the first SEED_K recipe steps. 0 / -1 / 0 = off (batches 20-28)
SEED_K = 0
JUMP_P = 0.0       # batch 35: each birth's mutation of t is, with prob JUMP_P, drawn with SD JUMP_SD instead of SD_T
JUMP_SD = 0.0      #   (0 = off: no extra random draws, batches 20-34 unchanged)
STRICT_BUDGET = 0  # 1 (batch 27, red team M1): social learning stops when the learner's T trials are spent;
                   # 0 (batches 20-26): every demonstrated step is received, the charge is capped at T
ARMS = {
    "NONE": dict(IMIT=0, TEACH=0),
    "IMIT": dict(IMIT=1, TEACH=0),
    "TFIX": dict(IMIT=1, TEACH=1, T_FIXED=1.0),
    "TEVO": dict(IMIT=1, TEACH=1),
    "TEVO_NC": dict(IMIT=1, TEACH=1, CUM=0),
    "IMIT_NC": dict(IMIT=1, TEACH=0, CUM=0),
}
LOG_COLS = ["gen", "score", "score_max", "t", "taught", "transmitted", "fit"]


def life(rng, know, budget):
    """Individual learning with `budget` trials on boolean knowledge `know` (D,). Returns the updated knowledge."""
    tried = np.zeros((D, A), bool)
    while budget >= 1:
        unk = np.flatnonzero(~know)
        if not len(unk):
            break
        j = unk[0] if CUM else unk[rng.integers(len(unk))]
        cand = np.flatnonzero(~tried[j])
        a = cand[rng.integers(len(cand))]
        tried[j, a] = True
        budget -= 1
        if a == RECIPE[j]:
            know[j] = True
    return know


def score_of(know):
    if CUM:
        z = np.flatnonzero(~know)
        return int(z[0]) if len(z) else D
    return int(know.sum())


def transmit(rng, model_know, fid, cost):
    """Copy the model's usable knowledge step by step; returns (learner knowledge, trials spent)."""
    know = np.zeros(D, bool)
    steps = np.flatnonzero(model_know)
    if CUM:
        steps = steps[:score_of(model_know)]  # only the usable prefix is demonstrated / taught
    if STRICT_BUDGET and cost > 0:  # steps are copied in step order until the trial budget T is spent
        steps = steps[:int(np.floor(T / cost + 1e-9))]
    n = len(steps)
    hit = rng.random(n) < fid
    know[steps[hit]] = True
    return know, cost * n


def run(tag, gens, od):
    global RECIPE
    seed = zlib.crc32(f"k3|{tag}".encode()) % (2 ** 31)
    rng = np.random.default_rng(seed)
    RECIPE = rng.integers(0, A, D)
    evo = TEACH and T_FIXED < 0
    t = np.full(N, (T_FIXED if T_FIXED >= 0 else T0) if TEACH else 0.0)
    know = np.zeros((N, D), bool)
    for i in range(N):  # generation 0: individual learning only
        know[i] = life(rng, know[i], float(T))
    if SEED_N > 0:  # batch 31 founder seeding (no random draws, so other streams are unchanged)
        if SEED_T >= 0:
            t[:SEED_N] = SEED_T
        know[:SEED_N, :SEED_K] = True
    score = np.array([score_of(k) for k in know], float)
    os.makedirs(od, exist_ok=True)
    lg = open(os.path.join(od, "log.csv"), "w", newline=""); cw = csv.writer(lg); cw.writerow(LOG_COLS)
    cw.writerow([0, round(float(score.mean()), 4), int(score.max()), round(float(t.mean()), 5), 0.0, 0.0,
                 round(float((score + BASE).mean()), 4)])
    for g in range(1, gens):
        # fecundity of generation g-1: score + BASE - K_T * t (the expected teaching effort, paid up front)
        fec = np.maximum(score + BASE - (K_T * t if TEACH else 0.0), FLOOR)
        par = rng.choice(N, N, p=fec / fec.sum())
        if evo and JUMP_P > 0:  # batch 35: mixture kernel (rare large jumps)
            eps = rng.normal(0, SD_T, N)
            jmp = rng.random(N) < JUMP_P
            eps[jmp] = rng.normal(0, JUMP_SD, int(jmp.sum()))
            t_new = np.clip(t[par] + eps, 0.0, 1.0)
        else:
            t_new = np.clip(t[par] + rng.normal(0, SD_T, N), 0.0, 1.0) if evo else t[par].copy()
        know_new = np.zeros((N, D), bool)
        n_taught, transmitted = 0, 0.0
        for i in range(N):
            budget = float(T)
            p = par[i]
            if TEACH and rng.random() < t[p]:  # vertical: the genetic parent teaches
                k, c = transmit(rng, know[p], F_T, C_T)
                n_taught += 1
            elif IMIT:  # oblique imitation of a payoff-biased model
                cand = rng.integers(0, N, TOUR)
                m = cand[np.argmax(score[cand])]
                k, c = transmit(rng, know[m], F_I, C_I)
            else:
                k, c = np.zeros(D, bool), 0.0
            budget -= min(c, budget)
            transmitted += k.sum()
            know_new[i] = life(rng, k, budget)
        know, t = know_new, t_new
        score = np.array([score_of(k) for k in know], float)
        cw.writerow([g, round(float(score.mean()), 4), int(score.max()), round(float(t.mean()), 5),
                     round(n_taught / N, 4), round(transmitted / N, 4), round(float(fec.mean()), 4)])
    lg.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=tuple(ARMS))
    ap.add_argument("--tags", required=True)
    ap.add_argument("--gens", type=int, default=300)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--set", nargs="*", default=[])
    ap.add_argument("--device", default="cpu")
    a = ap.parse_args()
    for k, v in ARMS[a.arm].items():
        globals()[k] = v
    for kv in a.set:
        k, v = kv.split("=")
        assert k.isupper() and k in globals(), k
        globals()[k] = type(globals()[k])(float(v))
    t0 = time.time()
    os.makedirs(a.outdir, exist_ok=True)
    src = open(os.path.abspath(__file__), "rb").read()
    consts = {k: v for k, v in globals().items() if k.isupper() and isinstance(v, (int, float))}
    for tg in a.tags.split(","):
        cfg = dict(exp="K3", arm=a.arm, tag=tg, gens=a.gens, code_crc32=zlib.crc32(src), consts=consts)
        os.makedirs(os.path.join(a.outdir, tg), exist_ok=True)
        json.dump(cfg, open(os.path.join(a.outdir, tg, "config.json"), "w"), indent=1)
        run(tg, a.gens, os.path.join(a.outdir, tg))
    json.dump(dict(arm=a.arm, tags=a.tags.split(","), consts=consts, code_crc32=zlib.crc32(src),
                   minutes=round((time.time() - t0) / 60, 4)), open(os.path.join(a.outdir, "config.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
