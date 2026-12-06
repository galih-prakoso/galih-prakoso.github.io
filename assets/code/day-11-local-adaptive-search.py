"""
Optimization in Industrial Engineering | Day 11: Local and adaptive random search
=================================================================================
Companion script for the blog post series at https://galih-prakoso.github.io/

Copyright (c) 2026 Galih Prakoso <galih.prakoso3003@gmail.com>

MIT License. Permission is granted, free of charge, to use, copy, modify, merge,
publish and distribute this script, PROVIDED THAT the copyright notice above and
this permission notice are included in all copies or substantial portions of it.
THE SCRIPT IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

Requires: Python 3.9+, numpy, matplotlib
Run:  python day-11-local-adaptive-search.py   [--no-plot] [--save out.png] [--seed 23]

Problem: John's EOQ with a volume discount (Days 9-10): D = 1000, S = 50, H = 4.
Unit price: 10 for Q < 250, 9.5 for 250 <= Q < 400, 9.0 for Q >= 400. Q = 1..800.
Local random search draws the next Q from a normal distribution centred on the best Q
found so far (step size sigma). Adaptive random search shrinks sigma as iterations pass.
Every search starts at Q = 100, the same start used for gradient descent on Day 9.
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt

CREDIT = "(c) 2026 Galih Prakoso - MIT License - https://galih-prakoso.github.io/"
D, S, H = 1000.0, 50.0, 4.0
Q_MIN, Q_MAX, Q_START = 1, 800, 100


def price(q):
    q = np.asarray(q, dtype=float)
    return np.where(q >= 400, 9.0, np.where(q >= 250, 9.5, 10.0))


def total_cost(q):
    q = np.asarray(q, dtype=float)
    return D / q * S + q / 2 * H + D * price(q)


def sigma_at(i, n_iter, sigma0, adaptive):
    """Step size at iteration i (1-based). Adaptive: shrinks linearly towards zero."""
    return sigma0 * (1 - (i - 1) / n_iter) if adaptive else sigma0


def search_runs(n_iter, n_runs, sigma0, adaptive, seed, q0=Q_START):
    """Run n_runs searches in parallel. Returns (best_q, best_cost, history of best q)."""
    rng = np.random.default_rng(seed)
    q = np.full(n_runs, q0, dtype=int)
    f = total_cost(q)
    hist = [q.copy()]
    for i in range(1, n_iter + 1):
        step = rng.standard_normal(n_runs) * sigma_at(i, n_iter, sigma0, adaptive)
        qn = np.rint(q + step).astype(int)
        inside = (qn >= Q_MIN) & (qn <= Q_MAX)          # draws outside the range are discarded
        fn = np.where(inside, total_cost(np.clip(qn, Q_MIN, Q_MAX)), np.inf)
        better = fn < f
        q = np.where(better, qn, q)
        f = np.where(better, fn, f)
        hist.append(q.copy())
    return q, f, np.array(hist)


def improvements(hist_col):
    """List (iteration, Q) at every iteration where the best Q changed."""
    out = []
    for i in range(1, len(hist_col)):
        if hist_col[i] != hist_col[i - 1]:
            out.append((i, int(hist_col[i])))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--save", default=None)
    ap.add_argument("--seed", type=int, default=23)
    ap.add_argument("--runs", type=int, default=100000)
    a = ap.parse_args()
    print(CREDIT, "\n")

    allq = np.arange(Q_MIN, Q_MAX + 1)
    allc = total_cost(allq)
    opt_q, opt_c = int(allq[allc.argmin()]), float(allc.min())
    print(f"Check of all Q (1..800): best Q = {opt_q}, cost = {opt_c:,.2f}")
    print(f"Q = 158 (classical answer, Day 9): cost = {float(total_cost(158)):,.2f}\n")

    # 1) one adaptive run, step by step
    n_iter = 100
    q1, f1, h1 = search_runs(n_iter, 1, 200, True, a.seed)
    print(f"One adaptive run (sigma0 = 200, {n_iter} iterations, seed {a.seed}): every improvement")
    print(f"{'iter':>5} {'Q':>5} {'cost':>12}")
    for i, q in improvements(h1[:, 0]):
        print(f"{i:>5} {q:>5} {float(total_cost(q)):>12,.2f}")
    print(f"Result: Q = {int(q1[0])}, cost = {float(f1[0]):,.2f}\n")

    # 2) many runs, several settings
    print(f"{a.runs:,} runs, {n_iter} iterations each, start at Q = {Q_START}")
    print(f"{'method':<28} {'mean best cost':>15} {'within 1%':>10} {'exact Q=400':>12}")
    settings = [("Local, sigma = 10", 10, False), ("Local, sigma = 50", 50, False),
                ("Local, sigma = 100", 100, False), ("Local, sigma = 200", 200, False),
                ("Adaptive, sigma0 = 200", 200, True), ("Adaptive, sigma0 = 400", 400, True)]
    stats = []
    for k, (name, sig, ad) in enumerate(settings):
        q, f, _ = search_runs(n_iter, a.runs, sig, ad, a.seed + 100 + k)
        near = float((f <= opt_c * 1.01).mean() * 100)
        exact = float((q == opt_q).mean() * 100)
        stats.append((name, float(f.mean()), near, exact))
        print(f"{name:<28} {f.mean():>15,.2f} {near:>9.1f}% {exact:>11.1f}%")

    if a.no_plot and not a.save:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].plot(allq, allc, ".", ms=2.5, color="#93C5FD", label="total cost")
    path = [Q_START] + [q for _, q in improvements(h1[:, 0])]
    ax[0].plot(path, total_cost(path), "o-", color="#F59E0B", lw=1.5, label="best Q after each improvement")
    ax[0].plot([path[0]], [float(total_cost(path[0]))], "s", color="#2563EB", ms=9, label=f"start Q = {Q_START}")
    ax[0].plot([path[-1]], [float(total_cost(path[-1]))], "o", color="#10B981", ms=11, label=f"result Q = {path[-1]}")
    ax[0].set_ylim(9700, 11000); ax[0].set_xlabel("Q"); ax[0].set_ylabel("Total cost (USD)")
    ax[0].set_title("One adaptive run"); ax[0].legend(fontsize=8)
    names = [s[0].replace("Adaptive", "Adapt.") for s in stats]
    ax[1].barh(names, [s[3] for s in stats], color="#2563EB")
    ax[1].invert_yaxis(); ax[1].set_xlabel("% of runs that end exactly at Q = 400")
    ax[1].set_title(f"{a.runs:,} runs, {n_iter} iterations")
    fig.text(0.5, 0.005, CREDIT, ha="center", fontsize=8, color="gray")
    plt.tight_layout()
    if a.save:
        plt.savefig(a.save, dpi=150)
    else:
        plt.show()


if __name__ == "__main__":
    main()
