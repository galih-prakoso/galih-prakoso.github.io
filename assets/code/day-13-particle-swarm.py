"""
Optimization in Industrial Engineering | Day 13: Particle swarm optimization (PSO)
==================================================================================
Companion script for the blog post series at https://galih-prakoso.github.io/

Copyright (c) 2026 Galih Prakoso <galih.prakoso3003@gmail.com>

MIT License. Permission is granted, free of charge, to use, copy, modify, merge,
publish and distribute this script, PROVIDED THAT the copyright notice above and
this permission notice are included in all copies or substantial portions of it.
THE SCRIPT IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

Requires: Python 3.9+, numpy, matplotlib
Run:  python day-13-particle-swarm.py   [--no-plot] [--save out.png] [--seed 3]

Problem: John's EOQ with a volume discount (Days 9-12): D = 1000, S = 50, H = 4.
Unit price: 10 for Q < 250, 9.5 for 250 <= Q < 400, 9.0 for Q >= 400. Q = 1..800.
PSO keeps SEVERAL solutions (particles). Each particle has a position x and a velocity v:
    v <- w*v + c1*r1*(pbest - x) + c2*r2*(gbest - x)        x <- x + v
Every method below gets the same budget: 100 evaluations of the cost function.
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt

CREDIT = "(c) 2026 Galih Prakoso - MIT License - https://galih-prakoso.github.io/"
D, S, H = 1000.0, 50.0, 4.0
Q_MIN, Q_MAX, Q_START = 1, 800, 100
BUDGET = 100                # cost-function evaluations per run, for every method


def price(q):
    q = np.asarray(q, dtype=float)
    return np.where(q >= 400, 9.0, np.where(q >= 250, 9.5, 10.0))


def total_cost(q):
    q = np.asarray(q, dtype=float)
    return D / q * S + q / 2 * H + D * price(q)


def cost_of(x):
    """Cost of continuous positions: round to a whole Q and keep it inside 1..800."""
    return total_cost(np.rint(np.clip(x, Q_MIN, Q_MAX)))


def random_search_runs(n_runs, seed):
    """Day 10: BUDGET uniform random draws, keep the best."""
    rng = np.random.default_rng(seed)
    q = rng.integers(Q_MIN, Q_MAX + 1, size=(n_runs, BUDGET))
    f = total_cost(q)
    k = f.argmin(axis=1)
    return q[np.arange(n_runs), k], f.min(axis=1)


def anneal_runs(sigma0, temp0, n_runs, seed, t_end=1.0):
    """Days 11-12: one particle, BUDGET iterations. temp0=None -> adaptive random search."""
    rng = np.random.default_rng(seed)
    q = np.full(n_runs, Q_START, dtype=int)
    f = total_cost(q)
    bq, bf = q.copy(), f.copy()
    temp = temp0
    alpha = (t_end / temp0) ** (1 / BUDGET) if temp0 else None
    for i in range(1, BUDGET + 1):
        sigma = sigma0 * (1 - (i - 1) / BUDGET)
        qn = np.rint(q + rng.standard_normal(n_runs) * sigma).astype(int)
        inside = (qn >= Q_MIN) & (qn <= Q_MAX)
        fn = np.where(inside, total_cost(np.clip(qn, Q_MIN, Q_MAX)), np.inf)
        better = fn < f
        if temp0 is None:
            accept = better
        else:
            accept = better | (inside & (np.exp(-(fn - f) / temp) > rng.random(n_runs)))
            temp *= alpha
        q = np.where(accept, qn, q)
        f = np.where(accept, fn, f)
        newbest = f < bf
        bq, bf = np.where(newbest, q, bq), np.where(newbest, f, bf)
    return bq, bf


def pso_runs(n_part, w, c1, c2, n_runs, seed, keep=False):
    """Day 13: n_part particles, BUDGET // n_part iterations (iteration 1 = the start swarm).
    Returns best Q, best cost, and (if keep) the positions of run 0 at every iteration."""
    n_iter = BUDGET // n_part
    rng = np.random.default_rng(seed)
    x = rng.uniform(Q_MIN, Q_MAX, size=(n_runs, n_part))     # random start over the whole range
    v = np.zeros_like(x)                                      # first iteration: velocity zero
    rows = np.arange(n_runs)
    pbest, pf = x.copy(), cost_of(x)
    k = pf.argmin(axis=1)
    gbest, gf = pbest[rows, k].copy(), pf[rows, k].copy()
    hist = [x[0].copy()]
    for _ in range(n_iter - 1):
        r1, r2 = rng.random(x.shape), rng.random(x.shape)
        v = w * v + c1 * r1 * (pbest - x) + c2 * r2 * (gbest[:, None] - x)
        x = np.clip(x + v, Q_MIN, Q_MAX)
        f = cost_of(x)
        up = f < pf
        pbest, pf = np.where(up, x, pbest), np.where(up, f, pf)
        k = pf.argmin(axis=1)
        better = pf[rows, k] < gf
        gbest = np.where(better, pbest[rows, k], gbest)
        gf = np.where(better, pf[rows, k], gf)
        hist.append(x[0].copy())
    return np.rint(gbest).astype(int), gf, hist


def summarize(q, f, opt_q, opt_c):
    return float(f.mean()), float((f <= opt_c * 1.01).mean() * 100), float((q == opt_q).mean() * 100)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--save", default=None)
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--runs", type=int, default=100000)
    a = ap.parse_args()
    print(CREDIT, "\n")

    allq = np.arange(Q_MIN, Q_MAX + 1)
    allc = total_cost(allq)
    opt_q, opt_c = int(allq[allc.argmin()]), float(allc.min())
    print(f"Check of all Q (1..800): best Q = {opt_q}, cost = {opt_c:,.2f}")

    # 1) one velocity update by hand (r1 = r2 = 0.5)
    w, c1, c2 = 0.5, 1.5, 1.5
    x, v, pb, gb = 300.0, 20.0, 250.0, 400.0
    vn = w * v + c1 * 0.5 * (pb - x) + c2 * 0.5 * (gb - x)
    print(f"\nOne update: x = {x:.0f}, v = {v:.0f}, pbest = {pb:.0f}, gbest = {gb:.0f}, "
          f"w = {w}, c1 = c2 = {c1}, r1 = r2 = 0.5")
    print(f"  inertia {w * v:+.1f}, personal {c1 * 0.5 * (pb - x):+.1f}, social {c2 * 0.5 * (gb - x):+.1f}"
          f"  ->  v = {vn:.1f},  new x = {x + vn:.1f}  (Q = {round(x + vn)})")

    # 2) one swarm, 10 particles, 10 iterations (positions of every particle)
    qs, fs, hist = pso_runs(10, w, c1, c2, 1, a.seed, keep=True)
    print(f"\nOne swarm (10 particles, 10 iterations, seed {a.seed}): positions Q of the 10 particles")
    for it in (1, 2, 4, 7, 10):
        pos = np.rint(np.clip(hist[it - 1], Q_MIN, Q_MAX)).astype(int)
        print(f" iter {it:>2}: " + " ".join(f"{p:>3}" for p in sorted(pos)))
    print(f"Best found: Q = {int(qs[0])}, cost = {float(fs[0]):,.2f}")

    # 3) same budget (100 evaluations), many runs
    print(f"\n{a.runs:,} runs, {BUDGET} cost evaluations each")
    print(f"{'method':<34} {'mean best cost':>15} {'within 1%':>10} {'exact Q=400':>12}")
    rows = []
    q, f = random_search_runs(a.runs, a.seed + 1)
    rows.append(("Random search (Day 10)", *summarize(q, f, opt_q, opt_c)))
    q, f = anneal_runs(200, None, a.runs, a.seed + 2)
    rows.append(("Adaptive random search (Day 11)", *summarize(q, f, opt_q, opt_c)))
    q, f = anneal_runs(100, 300.0, a.runs, a.seed + 3)
    rows.append(("Simulated annealing (Day 12)", *summarize(q, f, opt_q, opt_c)))
    q, f, _ = pso_runs(10, w, c1, c2, a.runs, a.seed + 4)
    rows.append(("PSO, 10 particles (Day 13)", *summarize(q, f, opt_q, opt_c)))
    for name, m, near, ex in rows:
        print(f"{name:<34} {m:>15,.2f} {near:>9.1f}% {ex:>11.1f}%")

    # 4) the inertia factor w and the swarm size (budget fixed at 100 evaluations)
    print(f"\nInertia factor w (10 particles, c1 = c2 = 1.5)")
    print(f"{'w':>5} {'mean best cost':>15} {'within 1%':>10} {'exact Q=400':>12}")
    for ww in (0.3, 0.5, 0.7, 0.9):
        q, f, _ = pso_runs(10, ww, 1.5, 1.5, a.runs, a.seed + 10)
        m, near, ex = summarize(q, f, opt_q, opt_c)
        print(f"{ww:>5} {m:>15,.2f} {near:>9.1f}% {ex:>11.1f}%")
    print(f"\nSwarm size (w = 0.5, c1 = c2 = 1.5; particles x iterations = {BUDGET})")
    print(f"{'particles':>9} {'iterations':>10} {'mean best cost':>15} {'within 1%':>10} {'exact Q=400':>12}")
    for n in (5, 10, 20):
        q, f, _ = pso_runs(n, w, c1, c2, a.runs, a.seed + 20)
        m, near, ex = summarize(q, f, opt_q, opt_c)
        print(f"{n:>9} {BUDGET // n:>10} {m:>15,.2f} {near:>9.1f}% {ex:>11.1f}%")

    if a.no_plot and not a.save:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].plot(allq, allc, ".", ms=2.5, color="#93C5FD", label="total cost")
    for it, col in ((1, "#94A3B8"), (4, "#F59E0B"), (10, "#10B981")):
        pos = np.rint(np.clip(hist[it - 1], Q_MIN, Q_MAX))
        ax[0].plot(pos, total_cost(pos), "o", color=col, ms=6, label=f"iteration {it}")
    ax[0].set_ylim(9700, 11000); ax[0].set_xlabel("Q"); ax[0].set_ylabel("Total cost (USD)")
    ax[0].set_title("One swarm of 10 particles"); ax[0].legend(fontsize=8)
    ax[1].barh([r[0] for r in rows], [r[3] for r in rows], color=["#94A3B8", "#94A3B8", "#F59E0B", "#10B981"])
    ax[1].invert_yaxis(); ax[1].set_xlabel("% of runs ending exactly at Q = 400")
    ax[1].set_title(f"{a.runs:,} runs, {BUDGET} evaluations")
    fig.text(0.5, 0.005, CREDIT, ha="center", fontsize=8, color="gray")
    plt.tight_layout()
    if a.save:
        plt.savefig(a.save, dpi=150)
    else:
        plt.show()


if __name__ == "__main__":
    main()
