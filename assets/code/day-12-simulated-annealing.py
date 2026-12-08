"""
Optimization in Industrial Engineering | Day 12: Simulated annealing
====================================================================
Companion script for the blog post series at https://galih-prakoso.github.io/

Copyright (c) 2026 Galih Prakoso <galih.prakoso3003@gmail.com>

MIT License. Permission is granted, free of charge, to use, copy, modify, merge,
publish and distribute this script, PROVIDED THAT the copyright notice above and
this permission notice are included in all copies or substantial portions of it.
THE SCRIPT IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

Requires: Python 3.9+, numpy, matplotlib
Run:  python day-12-simulated-annealing.py   [--no-plot] [--save out.png] [--seed 25]

Problem: John's EOQ with a volume discount (Days 9-11): D = 1000, S = 50, H = 4.
Unit price: 10 for Q < 250, 9.5 for 250 <= Q < 400, 9.0 for Q >= 400. Q = 1..800.
Simulated annealing = adaptive random search (Day 11) + one extra rule: a WORSE draw is
still accepted with probability exp(-increase / T), where the temperature T cools down.
The step-size schedule is the same as on Day 11, so the only difference is that rule.
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt

CREDIT = "(c) 2026 Galih Prakoso - MIT License - https://galih-prakoso.github.io/"
D, S, H = 1000.0, 50.0, 4.0
Q_MIN, Q_MAX, Q_START = 1, 800, 100
T_END = 1.0                 # final temperature (USD)


def price(q):
    q = np.asarray(q, dtype=float)
    return np.where(q >= 400, 9.0, np.where(q >= 250, 9.5, 10.0))


def total_cost(q):
    q = np.asarray(q, dtype=float)
    return D / q * S + q / 2 * H + D * price(q)


def accept_prob(increase, temp):
    """Probability of accepting a draw that is `increase` USD more expensive."""
    return float(np.exp(-increase / temp))


def anneal_runs(n_iter, n_runs, sigma0, temp0, seed, q0=Q_START, trace=False):
    """Run n_runs searches in parallel. temp0=None -> greedy (adaptive random search, Day 11).
    Returns best_q, best_cost, and (if trace) a list of (iteration, Q, worse_accepted)."""
    rng = np.random.default_rng(seed)
    q = np.full(n_runs, q0, dtype=int)
    f = total_cost(q)
    bq, bf = q.copy(), f.copy()
    temp = temp0
    alpha = (T_END / temp0) ** (1 / n_iter) if temp0 else None      # geometric cooling
    log = []
    for i in range(1, n_iter + 1):
        sigma = sigma0 * (1 - (i - 1) / n_iter)                       # same schedule as Day 11
        qn = np.rint(q + rng.standard_normal(n_runs) * sigma).astype(int)
        inside = (qn >= Q_MIN) & (qn <= Q_MAX)
        fn = np.where(inside, total_cost(np.clip(qn, Q_MIN, Q_MAX)), np.inf)
        better = fn < f
        if temp0 is None:
            accept = better
            worse = np.zeros(n_runs, dtype=bool)
        else:
            worse = inside & ~better & (np.exp(-(fn - f) / temp) > rng.random(n_runs))
            accept = better | worse
            temp *= alpha
        q = np.where(accept, qn, q)
        f = np.where(accept, fn, f)
        if trace and accept[0]:
            log.append((i, int(q[0]), bool(worse[0])))
        newbest = f < bf
        bq = np.where(newbest, q, bq)
        bf = np.where(newbest, f, bf)
    return bq, bf, log


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--save", default=None)
    ap.add_argument("--seed", type=int, default=25)
    ap.add_argument("--runs", type=int, default=100000)
    a = ap.parse_args()
    print(CREDIT, "\n")

    allq = np.arange(Q_MIN, Q_MAX + 1)
    allc = total_cost(allq)
    opt_q, opt_c = int(allq[allc.argmin()]), float(allc.min())
    print(f"Check of all Q (1..800): best Q = {opt_q}, cost = {opt_c:,.2f}")

    # 1) acceptance probability of a worse draw
    c158, c249 = float(total_cost(158)), float(total_cost(249))
    inc = c249 - c158
    print(f"\nWorse move Q = 158 -> Q = 249: cost +{inc:,.2f} USD")
    print(f"{'temperature T':>14} {'accept probability':>20}")
    for t in (300, 100, 30, 10, 3, 1):
        print(f"{t:>14} {accept_prob(inc, t) * 100:>19.1f}%")

    # 2) one run, step by step (sigma0 = 50, T0 = 300)
    n_iter, sigma0, temp0 = 100, 50, 300.0
    bq1, bf1, log = anneal_runs(n_iter, 1, sigma0, temp0, a.seed, trace=True)
    n_worse = sum(1 for _, _, w in log if w)
    print(f"\nOne run (sigma0 = {sigma0}, T0 = {temp0:.0f}, {n_iter} iterations, seed {a.seed}):"
          f" {len(log)} moves accepted, {n_worse} of them worse")
    print(f"{'iter':>5} {'Q':>5} {'cost':>12}  note")
    for i, q, w in log:
        print(f"{i:>5} {q:>5} {float(total_cost(q)):>12,.2f}  {'worse, accepted' if w else ''}")
    print(f"Best found: Q = {int(bq1[0])}, cost = {float(bf1[0]):,.2f}")

    # 3) many runs: greedy (Day 11) versus simulated annealing
    print(f"\n{a.runs:,} runs, {n_iter} iterations each, start at Q = {Q_START}, T0 = {temp0:.0f}")
    print(f"{'method':<22} {'mean best cost':>15} {'within 1%':>10} {'exact Q=400':>12}")
    stats = []
    for k, sig in enumerate((50, 100, 200)):
        for label, t0 in (("Greedy", None), ("Annealing", temp0)):
            q, f, _ = anneal_runs(n_iter, a.runs, sig, t0, a.seed + 100 + k)
            near = float((f <= opt_c * 1.01).mean() * 100)
            exact = float((q == opt_q).mean() * 100)
            name = f"{label}, sigma0 = {sig}"
            stats.append((name, float(f.mean()), near, exact))
            print(f"{name:<22} {f.mean():>15,.2f} {near:>9.1f}% {exact:>11.1f}%")

    if a.no_plot and not a.save:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].plot(allq, allc, ".", ms=2.5, color="#93C5FD", label="total cost")
    path = [Q_START] + [q for _, q, _ in log]
    ax[0].plot(path, total_cost(path), "o-", color="#F59E0B", lw=1.5, label="accepted moves")
    ax[0].plot([int(bq1[0])], [float(bf1[0])], "o", color="#10B981", ms=11, label=f"best: Q={int(bq1[0])}")
    ax[0].set_ylim(9700, 11000); ax[0].set_xlabel("Q"); ax[0].set_ylabel("Total cost (USD)")
    ax[0].set_title("One annealing run"); ax[0].legend(fontsize=8)
    names = [s[0].replace("Annealing", "Anneal.") for s in stats]
    cols = ["#94A3B8", "#10B981"] * 3
    ax[1].barh(names, [s[2] for s in stats], color=cols)
    ax[1].invert_yaxis(); ax[1].set_xlabel("% of runs ending within 1% of the best cost")
    ax[1].set_title(f"{a.runs:,} runs, {n_iter} iterations")
    fig.text(0.5, 0.005, CREDIT, ha="center", fontsize=8, color="gray")
    plt.tight_layout()
    if a.save:
        plt.savefig(a.save, dpi=150)
    else:
        plt.show()


if __name__ == "__main__":
    main()
