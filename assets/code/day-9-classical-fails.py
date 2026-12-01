"""
Optimization in Industrial Engineering | Day 9: When classical methods fail
=====================================================================
Companion script for the blog post series at https://galih-prakoso.github.io/

Copyright (c) 2026 Galih Prakoso <galih.prakoso3003@gmail.com>

MIT License. Permission is granted, free of charge, to use, copy, modify, merge,
publish and distribute this script, PROVIDED THAT the copyright notice above and
this permission notice are included in all copies or substantial portions of it.
THE SCRIPT IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.

Requires: Python 3.9+, numpy, matplotlib
Run:  python day-9-classical-fails.py   [--no-plot] [--save out.png]

Problem: the EOQ of Day 8 (D = 1000, S = 50, H = 4) plus a volume discount.
Unit price: 10 for Q < 250, 9.5 for 250 <= Q < 400, 9.0 for Q >= 400.
Total cost  TC(Q) = D/Q*S + Q/2*H + D*price(Q)  is discontinuous at Q = 250 and 400.
"""

import argparse
import numpy as np
import matplotlib.pyplot as plt

CREDIT = "(c) 2026 Galih Prakoso - MIT License - https://galih-prakoso.github.io/"
D, S, H = 1000.0, 50.0, 4.0


def price(q):
    return 9.0 if q >= 400 else (9.5 if q >= 250 else 10.0)


def total_cost(q):
    return D / q * S + q / 2 * H + D * price(q)


def grad_numeric(q, h=1e-4):
    """Slope estimated from two nearby points (the formula is not available)."""
    return (total_cost(q + h) - total_cost(q)) / h


def gradient_descent(q0, alpha=40.0, tol=1e-6, max_iter=200, lo=1.0, hi=800.0):
    """Gradient descent with a numerical slope. Returns (path, status)."""
    q, path = q0, [q0]
    for _ in range(max_iter):
        step = alpha * grad_numeric(q)
        q_new = q - step
        if not (lo <= q_new <= hi):
            path.append(q_new)
            return path, f"left the allowed range [{lo:.0f}, {hi:.0f}]"
        path.append(q_new)
        if abs(q_new - q) < tol:
            return path, "converged"
        q = q_new
    return path, "not converged within max_iter"


def main():
    ap = argparse.ArgumentParser(description=CREDIT)
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--save", default=None)
    args = ap.parse_args()
    print(CREDIT)

    # 1) The slope is meaningless at a jump
    print("\n[1] Numerical slope near the jump at Q = 250")
    for q in (249.0, 249.99995, 250.0, 251.0):
        print(f"  Q = {q:>10.5f}   slope = {grad_numeric(q):>14.2f}   TC = {total_cost(q):,.2f}")

    # 2) Gradient descent from different starting points
    print("\n[2] Gradient descent (alpha = 40) from several starting points")
    print(f"  {'start':>6} {'end':>9} {'TC at end':>11}  status")
    for q0 in (100, 200, 300, 500, 700):
        path, status = gradient_descent(q0)
        end = path[-1]
        tc = f"{total_cost(end):,.2f}" if 1 <= end <= 800 else "-"
        print(f"  {q0:>6} {end:>9.2f} {tc:>11}  {status}")

    # 3) Checking all whole-number candidates needs no slope at all
    qs = np.arange(1, 801)
    costs = np.array([total_cost(q) for q in qs])
    best = int(qs[np.argmin(costs)])
    print(f"\n[3] Check of every Q from 1 to 800: best Q = {best}, TC = {costs.min():,.2f}")
    q_nodisc = (2 * D * S / H) ** 0.5
    print(f"    Without discount, Q* = {q_nodisc:.2f} gives TC = {total_cost(q_nodisc):,.2f} under the discounts")
    print(f"    Extra cost of trusting the classical answer: {total_cost(q_nodisc) - costs.min():,.2f} "
          f"({(total_cost(q_nodisc) / costs.min() - 1) * 100:.1f}%)")

    # 4) A flat spot that is not a minimum (saddle idea in one variable)
    print("\n[4] f(x) = x^3: slope at x = 0 is 0, but x = 0 is neither a minimum nor a maximum")
    for x in (-0.1, 0.0, 0.1):
        print(f"  x = {x:>5}   f(x) = {x**3:>9.4f}")

    if args.no_plot and not args.save:
        return
    fig, ax = plt.subplots(figsize=(8, 4.5))
    xs = np.linspace(20, 700, 3000)
    ax.plot(xs, [total_cost(x) for x in xs], lw=2, label="Total cost (with discount)")
    ax.plot(best, costs.min(), "o", ms=9, label=f"Best Q = {best}")
    ax.plot(q_nodisc, total_cost(q_nodisc), "s", ms=8, label=f"Classical Q* = {q_nodisc:.0f}")
    ax.set_xlabel("Order quantity Q"); ax.set_ylabel("Total cost"); ax.legend()
    fig.text(0.99, 0.01, CREDIT, ha="right", va="bottom", fontsize=7, alpha=0.6)
    fig.tight_layout()
    if args.save:
        fig.savefig(args.save, dpi=150)
    else:
        plt.show()


if __name__ == "__main__":
    main()
