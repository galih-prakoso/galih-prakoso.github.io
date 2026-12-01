---
layout: post
lang: en
title: "When the Slope Misleads: Where Classical Methods Fail"
date: 2026-12-01 12:00:00 +0300
description: "Optimization in Industrial Engineering, Day #9: why slope-based methods fail with volume discounts, and what to do instead."
og_image: /assets/img/blog/optimization-day-9-en.png
permalink: /blog/2026/classical-methods-fail/
tags: optimization classical-methods volume-discount discontinuity eoq industrial-engineering
categories: optimization-series
giscus_comments: false
related_posts: false
---

<link rel="stylesheet" href="{{ '/assets/css/justify.css' | relative_url }}?v=17">

<script src="{{ '/assets/js/lang-switch.js' | relative_url }}?v=1" data-lang="en" defer></script>

<script src="{{ '/assets/js/img-zoom.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/post-edit.js' | relative_url }}?v=1" data-src="{{ page.path }}" defer></script>
<script src="{{ '/assets/js/series-nav.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/share-buttons.js' | relative_url }}?v=4" defer></script>
<script src="{{ '/assets/js/code-view.js' | relative_url }}?v=1" defer></script>

*Series: Optimization in Industrial Engineering, Day #9. Topic: When Classical Methods Fail* · [Baca dalam Bahasa Indonesia]({{ '/id/tulisan/2026/metode-klasik-gagal/' | relative_url }})

[Day #8]({{ '/blog/2026/gradient-descent/' | relative_url }}) showed that gradient descent only needs the slope where you stand. This post looks at what happens when that slope can no longer be trusted.

### A Downhill Road That Ends at a Cliff

On a smooth curve, the slope always points the right way. But suppose the downhill road suddenly turns into a cliff or a staircase. The slope at the edge of a stair is undefined, and the slope on a flat stretch says nothing about a much lower floor further away. A method that only looks at the slope will treat the nearest bottom as its destination.

Cuevas et al. show this on John's problem once the supplier offers volume discounts. Both the zero-derivative method and gradient descent depend on the slope, so both struggle when the objective function is not smooth.

### Example: John's Shop with a Volume Discount

The inventory cost from [Day #8]({{ '/blog/2026/gradient-descent/' | relative_url }}) ($$D = 1{,}000$$, $$S = 50$$, $$H = 4$$) now includes the purchase cost. The supplier charges 10 USD per unit for orders below 250, 9.5 USD for orders of 250 to 399, and 9 USD for orders of 400 or more:

$$TC(Q) = \frac{D}{Q}S + \frac{Q}{2}H + D \times price(Q)$$

Each time the price drops, the total cost drops abruptly. The curve becomes jagged, with jumps at $$Q = 250$$ and $$Q = 400$$.

<img src="{{ '/assets/img/blog/optimization-day-9-en.svg' | relative_url }}" alt="Jagged inventory cost curve with a volume discount, the classical answer, and the best answer" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Figure 1. Left: the cost curve with price jumps. Right: comparing the answers.</em></p>

### The Result

Gradient descent was run from five different starting points (100, 200, 300, 500, 700). All of them ended at $$Q = 158.11$$, the EOQ answer without discounts. There is no error message. The method follows the smooth part of the curve and stops at the bottom of the nearest dip, unaware that a much cheaper option lies across the jump.

| Choice of Q | Total cost (USD) |
| :--- | :--- |
| 158 (classical answer) | 10,632.46 |
| 250 | 10,200.00 |
| 400 (best) | 9,925.00 |

Ordering 158 units costs 7.1% more than ordering 400. The best answer also sits exactly at a jump, which is the hardest place for a slope-based method. Cuevas et al. note the same pattern in their example: when the slope is computed right at a jump, the value is huge and can throw the solution far outside the allowed range.

### Another Cause: Zero Slope That Is Not a Bottom

The second problem needs no jump. For $$f(x) = x^3$$, the slope at $$x = 0$$ is zero, yet that point is neither a minimum nor a maximum, because the function falls on the left and rises on the right. With two variables, this shape is called a **saddle point**: it goes down in one direction and up in another. A zero slope alone is not enough to say that a point is a bottom.

### What Can Be Done?

The simplest approach is to evaluate the cost at many candidate values of Q and pick the lowest, without computing any slope. In this example, checking every Q from 1 to 800 finds Q = 400 immediately. This is easy with one variable but becomes very expensive as variables multiply. That is why search methods that do not use the slope were developed, starting with the simplest, random search, and moving on to metaheuristics in the coming days.

### So What Is It For?

There are three practical lessons. First, check whether the objective function is smooth. Volume discounts, tiered rates, and data given as tables almost always make it jagged. Second, an answer that stops calmly is not necessarily the best. Compare it with a few other candidates, especially at the jump points. Third, a zero slope is a condition, not proof that the point is a bottom.

---

### Python Script

John's example in this post can be reproduced with the Python script below. It prints the slope around the jump, runs gradient descent from several starting points, checks all candidate values of Q, and plots the result. It requires Python 3.9+ with `numpy` and `matplotlib`. The script carries the author's copyright notice (© 2026 Galih Prakoso, MIT License), which must remain in every copy or modification.

<div class="code-view" data-src="{{ '/assets/code/day-9-classical-fails.py' | relative_url }}"><a href="{{ '/assets/code/day-9-classical-fails.py' | relative_url }}">day-9-classical-fails.py</a></div>

---

### References

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 2, Section 2.1: The Zero-Derivative Method, pp. 21–22; Section 2.6: When the Gradient Descent Method Does not Work, pp. 30–34). Springer Nature.
