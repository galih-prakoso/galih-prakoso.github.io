"""
Optimization in Industrial Engineering | Day 10: Random search
==============================================================
Companion script for the blog post series at https://galih-prakoso.github.io/

Copyright (c) 2026 Galih Prakoso <galih.prakoso3003@gmail.com>

MIT License. Permission is granted, free of charge, to use, copy, modify, merge,
publish and distribute this script, PROVIDED THAT the copyright notice above and
this permission notice are included in all copies or substantial portions of it.
THE SCRIPT IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

Requires: Python 3.9+, numpy, matplotlib
Run:  python day-10-random-search.py   [--no-plot] [--save out.png] [--seed 2]

Problem: John's EOQ with a volume discount (Day 9): D = 1000, S = 50, H = 4.
Unit price: 10 for Q < 250, 9.5 for 250 <= Q < 400, 9.0 for Q >= 400.
Random search draws Q uniformly from 1..800, keeps the best one, and uses no slope.
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt

CREDIT = "(c) 2026 Galih Prakoso - MIT License - https://galih-prakoso.github.io/"
D, S, H = 1000.0, 50.0, 4.0
Q_MIN, Q_MAX = 1, 800
CLASSICAL_Q = 158          # answer of gradient descent / zero-derivative method (Day 9)


def price(q):
    q = np.asarray(q, dtype=float)
    return np.where(q >= 400, 9.0, np.where(q >= 250, 9.5, 10.0))


def total_cost(q):
    q = np.asarray(q, dtype=float)
    return D / q * S + q / 2 * H + D * price(q)


def random_search(n_iter, rng):
    """Draw n_iter random Q, keep the best. Returns (best_q, best_cost, history).
    history lists (iteration, q, cost) every time the best solution improves."""
    best_q, best_c, hist = None, np.inf, []
    for i in range(1, n_iter + 1):
        q = int(rng.integers(Q_MIN, Q_MAX + 1))
        c = float(total_cost(q))
        if c < best_c:
            best_q, best_c = q, c
            hist.append((i, q, c))
    return best_q, best_c, hist


def repeat_runs(n_iter, n_runs, seed, chunk=5000):
    """Run the search n_runs times; return best_q, best_cost arrays (one value per run)."""
    rng = np.random.default_rng(seed)
    bq, bc = [], []
    for start in range(0, n_runs, chunk):
        m = min(chunk, n_runs - start)
        qs = rng.integers(Q_MIN, Q_MAX + 1, size=(m, n_iter))
        cs = total_cost(qs)
        idx = cs.argmin(axis=1)
        rows = np.arange(m)
        bq.append(qs[rows, idx]); bc.append(cs[rows, idx])
    return np.concatenate(bq), np.concatenate(bc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--save", default=None)
    ap.add_argument("--seed", type=int, default=2)
    ap.add_argument("--runs", type=int, default=100000)
    a = ap.parse_args()
    print(CREDIT, "\n")

    allq = np.arange(Q_MIN, Q_MAX + 1)
    allc = total_cost(allq)
    opt_q, opt_c = int(allq[allc.argmin()]), float(allc.min())
    cls_c = float(total_cost(CLASSICAL_Q))
    print(f"Check of all Q (1..800): best Q = {opt_q}, cost = {opt_c:,.2f}")
    print(f"Classical answer Q = {CLASSICAL_Q}: cost = {cls_c:,.2f}\n")

    # 1) one run, step by step
    best_q, best_c, hist = random_search(50, np.random.default_rng(a.seed))
    print(f"One run, 50 draws (seed {a.seed}): every improvement")
    print(f"{'draw':>5} {'Q':>5} {'cost':>12}")
    for i, q, c in hist:
        print(f"{i:>5} {q:>5} {c:>12,.2f}")
    print(f"Result: Q = {best_q}, cost = {best_c:,.2f}\n")

    # 2) many runs: how reliable is it with n draws?
    print(f"{a.runs:,} runs for each number of draws")
    print(f"{'draws':>6} {'mean best cost':>15} {'beats Q=158':>12} {'within 1%':>10} {'exact Q=400':>12}")
    stats = []
    for n in (10, 25, 50, 100, 200, 400):
        bq, bc = repeat_runs(n, a.runs, a.seed + n)
        beat = float((bc < cls_c).mean() * 100)
        near = float((bc <= opt_c * 1.01).mean() * 100)
        exact = float((bq == opt_q).mean() * 100)
        stats.append((n, float(bc.mean()), beat, near, exact))
        print(f"{n:>6} {bc.mean():>15,.2f} {beat:>11.1f}% {near:>9.1f}% {exact:>11.1f}%")

    # 3) why it gets harder with more variables
    print("\nSize of the search space (800 values per variable)")
    for k in (1, 2, 3, 5):
        print(f"  {k} variable(s): {800 ** k:,} combinations")

    if a.no_plot and not a.save:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].plot(allq, allc, ".", ms=2.5, color="#2563EB", label="total cost")
    rng = np.random.default_rng(a.seed)
    pts = rng.integers(Q_MIN, Q_MAX + 1, size=50)
    ax[0].plot(pts, total_cost(pts), "o", color="#F59E0B", ms=5, label="50 random draws")
    ax[0].plot([best_q], [best_c], "o", color="#10B981", ms=11, label=f"best draw: Q={best_q}")
    ax[0].set_ylim(9700, 11500); ax[0].set_xlabel("Q"); ax[0].set_ylabel("Total cost (USD)")
    ax[0].set_title("One run of random search"); ax[0].legend()
    ns = [s[0] for s in stats]
    ax[1].plot(ns, [s[2] for s in stats], "o-", color="#10B981", label="beats Q = 158")
    ax[1].plot(ns, [s[3] for s in stats], "s-", color="#F59E0B", label="within 1% of best")
    ax[1].plot(ns, [s[4] for s in stats], "^-", color="#DC2626", label="exactly Q = 400")
    ax[1].set_xscale("log"); ax[1].set_xlabel("number of draws"); ax[1].set_ylabel("% of runs")
    ax[1].set_title(f"{a.runs:,} runs per setting"); ax[1].legend()
    fig.text(0.5, 0.005, CREDIT, ha="center", fontsize=8, color="gray")
    plt.tight_layout()
    if a.save:
        plt.savefig(a.save, dpi=150)
    else:
        plt.show()


if __name__ == "__main__":
    main()
