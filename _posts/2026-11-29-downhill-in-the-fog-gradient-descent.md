---
layout: post
lang: en
title: "Downhill in the Fog: Understanding Gradient Descent"
date: 2026-11-29 12:00:00 +0300
description: "Optimization in Industrial Engineering, Day #8: how gradient descent works, its formula, and why the step size decides the outcome."
og_image: /assets/img/blog/optimization-day-8-en.png
permalink: /blog/2026/gradient-descent/
tags: optimization gradient-descent step-size eoq industrial-engineering
categories: optimization-series
giscus_comments: false
related_posts: false
---

<link rel="stylesheet" href="{{ '/assets/css/justify.css' | relative_url }}?v=16">

<script src="{{ '/assets/js/lang-switch.js' | relative_url }}?v=1" data-lang="en" defer></script>

<script src="{{ '/assets/js/img-zoom.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/post-edit.js' | relative_url }}?v=1" data-src="{{ page.path }}" defer></script>
<script src="{{ '/assets/js/series-nav.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/share-buttons.js' | relative_url }}?v=4" defer></script>
<script src="{{ '/assets/js/code-view.js' | relative_url }}?v=1" defer></script>

*Series: Optimization in Industrial Engineering, Day #8. Topic: Gradient Descent* · [Baca dalam Bahasa Indonesia]({{ '/id/tulisan/2026/gradient-descent/' | relative_url }})

In [Day #5]({{ '/blog/2026/unimodal-vs-multimodal/' | relative_url }}) and [Day #6]({{ '/blog/2026/convex-vs-non-convex/' | relative_url }}), we mentioned several times that gradient methods can get trapped in a local optimum. This time we look at how that method, **gradient descent**, works, from the analogy to the formula and a numerical example.

### Downhill in the Fog

Suppose we stand on a large hill, and thick fog covers our surroundings so that we can only see a few meters ahead. Our goal is to get down to the base. The rule is simple: feel which direction descends most steeply, take a step that way, then repeat. Cuevas et al. introduce gradient descent with this analogy. The method does not need to see the whole hill, only the slope where we stand.

### A One-Line Formula

Starting from an initial point $$x_0$$, each step computes the next point with the formula:

$$x_{n+1} = x_n - \alpha \times \nabla f(x_n)$$

Here $$\nabla f(x_n)$$ is the **gradient**, the slope of the function at the current point (for one variable, it equals the derivative). The minus sign makes us move against the direction in which the curve rises. If the curve rises to the right, $$x$$ decreases. If the curve falls to the right, $$x$$ increases. The quantity $$\alpha$$ is the **step size**, and each step is called an **iteration**.

### Example: John's Order Quantity

We use John's inventory cost from [Day #2]({{ '/blog/2026/johns-problem-eoq-inventory/' | relative_url }}): $$TC(Q) = \frac{D}{Q}S + \frac{Q}{2}H$$ with $$D = 1{,}000$$, $$S = 50$$, and $$H = 4$$. The slope is $$TC'(Q) = -\frac{DS}{Q^2} + \frac{H}{2}$$. We start from $$Q = 300$$ with $$\alpha = 40$$:

| Step | Q | Slope | Total cost |
| ---: | ---: | ---: | ---: |
| 0 | 300.00 | +1.4444 | 766.67 |
| 1 | 242.22 | +1.1478 | 690.87 |
| 2 | 196.31 | +0.7026 | 647.32 |
| 3 | 168.21 | +0.2328 | 633.67 |
| 4 | 158.89 | +0.0196 | 632.46 |
| 5 | 158.11 | −0.0001 | 632.46 |

<img src="{{ '/assets/img/blog/optimization-day-8-en.svg' | relative_url }}" alt="Gradient descent steps down the EOQ cost curve and the effect of step size" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Figure 1. Left: steps down the cost curve. Right: the effect of the step size (α).</em></p>

The steps get shorter because the slope gets gentler near the bottom. The result approaches $$Q^* = \sqrt{2DS/H} = 158.11$$, the exact answer from the EOQ formula.

### The Step Size (α) Decides the Outcome

If the steps are too small, the method becomes very slow. If they are too large, we may jump over the bottom and land on the opposite side. The same thing happens in this example:

| α | Result | Note |
| ---: | :--- | :--- |
| 5 | 124 steps | Reaches the bottom, but slowly |
| 40 | 7 steps | Just right |
| 90 | Never stops | Bounces between Q ≈ 132 and Q ≈ 210 |

For this reason the step size is often adjusted while the process runs.

### When to Stop?

There are two common criteria. First, stop when the slope is very small (practically zero), or when the change in the solution is very small. Second, set a maximum number of iterations as a safeguard. If the slope formula is hard to obtain, the slope can be computed from two nearby points. In this example the result is Q = 158.110 after 5 steps, almost the same as with the formula (158.114).

### Limitations of Gradient Descent

Gradient descent only knows the slope around it. On a convex problem ([Day #6]({{ '/blog/2026/convex-vs-non-convex/' | relative_url }})), it always reaches the same bottom from any starting point. On a multimodal problem ([Day #5]({{ '/blog/2026/unimodal-vs-multimodal/' | relative_url }})), it stops in the dent closest to its starting point. It also needs a smooth curve. For EOQ with volume discounts, whose curve is sawtooth-shaped, the slope is undefined at the jump points. Day #9 will discuss situations where classical methods like this fail.

### So What Is It Good For?

There are three practical lessons. First, gradient descent only needs a starting point and a slope, so it is easy to apply. Second, the step size must be tested so that it is neither too slow nor bouncing. Third, check the type of problem first: for convex problems the result can be trusted, while for others it is better to run it from several starting points.

---

### Python Script

John's example in this post can be reproduced with the following Python script. It prints the step table, compares several step sizes, computes the slope numerically, and then draws the plots. It requires Python 3.9+ with `numpy` and `matplotlib`. The script carries the author's copyright notice (© 2026 Galih Prakoso, MIT License), which must be kept in every copy or modification.

<div class="code-view" data-src="{{ '/assets/code/day-8-gradient-descent.py' | relative_url }}"><a href="{{ '/assets/code/day-8-gradient-descent.py' | relative_url }}">day-8-gradient-descent.py</a></div>

---

### Referensi

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 1, Section 1.3: Introduction to Solution Methods "the Gradient Descent", pp. 7–9; Chapter 2, Section 2.3: The Stopping Criterion, p. 24). Springer Nature.
