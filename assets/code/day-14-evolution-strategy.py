"""
Optimization in Industrial Engineering | Day 14: Evolution strategies and the 1/5 rule
========================================================================================
Companion script for the blog post series at https://galih-prakoso.github.io/

Copyright (c) 2026 Galih Prakoso <galih.prakoso3003@gmail.com>

MIT License. Permission is granted, free of charge, to use, copy, modify, merge,
publish and distribute this script, PROVIDED THAT the copyright notice above and
this permission notice are included in all copies or substantial portions of it.
THE SCRIPT IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

Requires: Python 3.9+, numpy, matplotlib
Run:  python day-14-evolution-strategy.py   [--no-plot] [--save out.png] [--seed 5]

Problem: John's EOQ with a volume discount (Days 9-13): D = 1000, S = 50, H = 4.
Unit price: 10 for Q < 250, 9.5 for 250 <= Q < 400, 9.0 for Q >= 400. Q = 1..800.
(1+1) ES = one parent, one mutated child per iteration, the better one survives.
Adaptive (1+1) ES = Rechenberg's 1/5 rule: after every window of w iterations, count the share
phi of successful mutations; if phi < 1/5 the step size shrinks (sigma = c*sigma), if phi > 1/5 it
grows (sigma = sigma/c), with c = 0.817 (Schwefel). Every method gets 100 cost evaluations.
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt

CREDIT = "(c) 2026 Galih Prakoso - MIT License - https://galih-prakoso.github.io/"
D, S, H = 1000.0, 50.0, 4.0
Q_MIN, Q_MAX, Q_START = 1, 800, 100
BUDGET = 100                # cost-function evaluations per run, for every method
C_FACTOR = 0.817            # Schwefel's factor for the 1/5 rule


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


def es_runs(sigma0, window, n_runs, seed, trace=False):
    """Adaptive (1+1) ES with the 1/5 rule. Returns best Q, best cost and, for run 0, a log of
    (iteration, Q, sigma used, success)."""
    rng = np.random.default_rng(seed)
    q = np.full(n_runs, Q_START, dtype=int)
    f = total_cost(q)
    sigma = np.full(n_runs, float(sigma0))
    wins = np.zeros(n_runs)
    log = []
    for i in range(1, BUDGET + 1):
        qn = np.rint(q + rng.standard_normal(n_runs) * sigma).astype(int)
        inside = (qn >= Q_MIN) & (qn <= Q_MAX)
        fn = np.where(inside, total_cost(np.clip(qn, Q_MIN, Q_MAX)), np.inf)
        ok = fn < f
        if trace:
            log.append((i, int(qn[0]), float(sigma[0]), bool(ok[0])))
        q, f = np.where(ok, qn, q), np.where(ok, fn, f)
        wins += ok
        if i % window == 0:                                   # end of a window: apply the 1/5 rule
            phi = wins / window
            sigma = np.where(phi < 0.2, sigma * C_FACTOR, np.where(phi > 0.2, sigma / C_FACTOR, sigma))
            wins[:] = 0
    return q, f, log


def summarize(q, f, opt_q, opt_c):
    return float(f.mean()), float((f <= opt_c * 1.01).mean() * 100), float((q == opt_q).mean() * 100)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--save", default=None)
    ap.add_argument("--seed", type=int, default=5)
    ap.add_argument("--runs", type=int, default=100000)
    a = ap.parse_args()
    print(CREDIT, "\n")

    allq = np.arange(Q_MIN, Q_MAX + 1)
    allc = total_cost(allq)
    opt_q, opt_c = int(allq[allc.argmin()]), float(allc.min())
    print(f"Check of all Q (1..800): best Q = {opt_q}, cost = {opt_c:,.2f}")

    # 1) what the 1/5 rule does with a window of 3 iterations
    print(f"\n1/5 rule, window w = 3, c = {C_FACTOR}: successes in the window -> change of sigma")
    for k in range(4):
        phi = k / 3
        act = "shrinks: sigma = c*sigma" if phi < 0.2 else "grows:  sigma = sigma/c"
        print(f"  {k} of 3 (phi = {phi:.2f})  sigma {act}")

    # 2) one run, sigma0 = 200, w = 3
    sigma0, window = 200, 3
    qs, fs, log = es_runs(sigma0, window, 1, a.seed, trace=True)
    n_ok = sum(1 for _, _, _, ok in log if ok)
    print(f"\nOne run (sigma0 = {sigma0}, w = {window}, {BUDGET} iterations, seed {a.seed}): {n_ok} successful mutations")
    print(f"{'iter':>5} {'sigma':>8} {'child Q':>8} {'result':>8}")
    for i, qn, sg, ok in log:
        if ok or i % 15 == 0:
            print(f"{i:>5} {sg:>8.1f} {qn:>8} {'better' if ok else '-':>8}")
    print(f"Best found: Q = {int(qs[0])}, cost = {float(fs[0]):,.2f}, final sigma = {log[-1][2]:.1f}")

    # 3) same budget (100 evaluations), many runs
    print(f"\n{a.runs:,} runs, {BUDGET} cost evaluations each")
    print(f"{'method':<40} {'mean best cost':>15} {'within 1%':>10} {'exact Q=400':>12}")
    rows = []
    q, f = random_search_runs(a.runs, a.seed + 1)
    rows.append(("Random search (Day 10)", *summarize(q, f, opt_q, opt_c)))
    q, f = anneal_runs(200, None, a.runs, a.seed + 2)
    rows.append(("Adaptive random search (Day 11)", *summarize(q, f, opt_q, opt_c)))
    q, f = anneal_runs(100, 300.0, a.runs, a.seed + 3)
    rows.append(("Simulated annealing (Day 12)", *summarize(q, f, opt_q, opt_c)))
    q, f, _ = pso_runs(10, 0.5, 1.5, 1.5, a.runs, a.seed + 4)
    rows.append(("PSO, 10 particles (Day 13)", *summarize(q, f, opt_q, opt_c)))
    q, f, _ = es_runs(200, 1, a.runs, a.seed + 5)
    rows.append(("(1+1) ES, 1/5 rule, w = 1 (book guide)", *summarize(q, f, opt_q, opt_c)))
    q, f, _ = es_runs(200, 3, a.runs, a.seed + 6)
    rows.append(("(1+1) ES, 1/5 rule, w = 3", *summarize(q, f, opt_q, opt_c)))
    for name, m, near, ex in rows:
        print(f"{name:<40} {m:>15,.2f} {near:>9.1f}% {ex:>11.1f}%")

    # 4) sensitivity: window w (sigma0 = 200) and initial sigma (w = 3)
    print("\nWindow w (sigma0 = 200)")
    print(f"{'w':>5} {'mean best cost':>15} {'within 1%':>10} {'exact Q=400':>12}")
    for w in (1, 2, 3, 5, 10):
        q, f, _ = es_runs(200, w, a.runs, a.seed + 10)
        m, near, ex = summarize(q, f, opt_q, opt_c)
        print(f"{w:>5} {m:>15,.2f} {near:>9.1f}% {ex:>11.1f}%")
    print("\nInitial sigma (w = 3)")
    print(f"{'sigma0':>6} {'mean best cost':>15} {'within 1%':>10} {'exact Q=400':>12}")
    for s0 in (10, 50, 100, 200):
        q, f, _ = es_runs(s0, 3, a.runs, a.seed + 20)
        m, near, ex = summarize(q, f, opt_q, opt_c)
        print(f"{s0:>6} {m:>15,.2f} {near:>9.1f}% {ex:>11.1f}%")

    if a.no_plot and not a.save:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    its = [l[0] for l in log]
    ax[0].plot(its, [l[2] for l in log], color="#2563EB", lw=1.8, label="step size sigma")
    okx = [l[0] for l in log if l[3]]
    ax[0].plot(okx, [l[2] for l in log if l[3]], "o", color="#10B981", ms=5, label="successful mutation")
    ax[0].set_xlabel("iteration"); ax[0].set_ylabel("sigma")
    ax[0].set_title("One run: sigma adjusts itself (1/5 rule)"); ax[0].legend(fontsize=8)
    cols = ["#94A3B8", "#94A3B8", "#F59E0B", "#F59E0B", "#10B981", "#10B981"]
    ax[1].barh([r[0] for r in rows], [r[3] for r in rows], color=cols)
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
