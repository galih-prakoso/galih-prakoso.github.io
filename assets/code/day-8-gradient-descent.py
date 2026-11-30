"""
Optimization in Industrial Engineering | Day 8: Gradient descent, walking downhill in the fog
=====================================================================
Companion script for the blog post series at https://galih-prakoso.github.io/

Copyright (c) 2026 Galih Prakoso <galih.prakoso3003@gmail.com>

MIT License. Permission is granted, free of charge, to use, copy, modify, merge,
publish and distribute this script, PROVIDED THAT the copyright notice above and
this permission notice are included in all copies or substantial portions of it.
THE SCRIPT IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

Requires: Python 3.9+, numpy, matplotlib
Run:  python day-8-gradient-descent.py   [--no-plot] [--save out.png]

Problem (same EOQ numbers as Day 2): annual demand D = 1000, ordering cost S = 50,
holding cost H = 4.  Total cost  TC(Q) = D/Q*S + Q/2*H,  exact optimum Q* = sqrt(2DS/H).
Update rule:  Q_next = Q - alpha * TC'(Q)
"""

import argparse
import math
import numpy as np
import matplotlib.pyplot as plt

CREDIT = "(c) 2026 Galih Prakoso - MIT License - https://galih-prakoso.github.io/"
D, S, H = 1000.0, 50.0, 4.0


def total_cost(q):
    return D / q * S + q / 2 * H


def grad_exact(q):
    return -D * S / q**2 + H / 2


def grad_numeric(q, h=1e-4):
    """Slope estimated from two nearby points (used when the formula is unknown)."""
    return (total_cost(q + h) - total_cost(q)) / h


def gradient_descent(q0, alpha, tol=1e-6, max_iter=500, grad=grad_exact):
    """Return the path of Q values and the reason the loop stopped."""
    path = [q0]
    q = q0
    for _ in range(max_iter):
        g = grad(q)
        if abs(g) < tol:
            return path, "converged (|slope| < tol)"
        q = q - alpha * g
        if q <= 0 or not math.isfinite(q):
            return path, "diverged (Q <= 0)"
        path.append(q)
    return path, "not converged within max_iter"


def print_table(headers, rows):
    """Print a simple aligned text table."""
    cells = [[str(c) for c in r] for r in rows]
    widths = [max(len(h), *(len(r[i]) for r in cells)) for i, h in enumerate(headers)]
    line = "  ".join(h.ljust(w) for h, w in zip(headers, widths))
    print(line)
    print("-" * len(line))
    for r in cells:
        print("  ".join(c.ljust(w) for c, w in zip(r, widths)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--save", default=None)
    args = ap.parse_args()
    print(CREDIT)

    q_star = math.sqrt(2 * D * S / H)
    print(f"\nExact optimum: Q* = {q_star:.4f}, TC(Q*) = {total_cost(q_star):.4f}")

    q0, alpha = 300.0, 40.0
    path, why = gradient_descent(q0, alpha)
    print(f"\nA. Gradient descent from Q0 = {q0:.0f} with alpha = {alpha:.0f}: {why} after {len(path) - 1} steps")
    rows = [(i, f"{q:.3f}", f"{grad_exact(q):+.4f}", f"{total_cost(q):.3f}") for i, q in enumerate(path[:8])]
    print_table(["step", "Q", "slope TC'(Q)", "TC(Q)"], rows)
    print(f"final Q = {path[-1]:.4f}")

    print("\nB. Effect of the step size alpha (start Q0 = 300, max 500 steps):")
    rows, runs = [], {}
    for a in (5, 40, 90, 100):
        p, why = gradient_descent(q0, a)
        runs[a] = p
        rows.append((a, len(p) - 1, f"{p[-1]:.3f}", why))
    print_table(["alpha", "steps", "last Q", "outcome"], rows)

    print("\nC. Slope from two nearby points instead of the formula:")
    p_num, why = gradient_descent(q0, alpha, tol=1e-4, grad=grad_numeric)
    print(f"numeric slope -> Q = {p_num[-1]:.4f} after {len(p_num) - 1} steps ({why}); exact formula -> {path[-1]:.4f}")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6))
    qs = np.linspace(40, 340, 300)
    ax1.plot(qs, total_cost(qs), color="tab:blue", label="TC(Q)")
    pp = np.array(path[:12])
    ax1.plot(pp, total_cost(pp), "o-", color="tab:red", ms=4, label=r"steps ($\alpha$ = 40)")
    ax1.set_xlabel("order quantity Q")
    ax1.set_ylabel("total cost per year")
    ax1.set_title("Walking down the cost curve")
    ax1.legend(fontsize=8)
    for a, c in ((5, "tab:orange"), (40, "tab:green"), (90, "tab:purple")):
        p = runs[a][:40]
        ax2.plot(range(len(p)), p, "o-", ms=3, color=c, label=rf"$\alpha$ = {a}")
    ax2.axhline(q_star, color="gray", ls="--", lw=1, label=f"Q* = {q_star:.1f}")
    ax2.set_xlabel("step")
    ax2.set_ylabel("Q")
    ax2.set_title("Step size matters")
    ax2.legend(fontsize=8)
    fig.text(0.99, 0.005, CREDIT, ha="right", fontsize=6, color="gray")
    fig.tight_layout()
    if args.save:
        fig.savefig(args.save, dpi=150, bbox_inches="tight")
        print("Plot saved to", args.save)
    if not args.no_plot and not args.save:
        plt.show()


if __name__ == "__main__":
    main()
