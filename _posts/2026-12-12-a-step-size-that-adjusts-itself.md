---
layout: post
lang: en
title: "Evolution Strategies: A Step Size That Adjusts Itself"
date: 2026-12-12 12:00:00 +0300
description: "Optimization in Industrial Engineering, Day #14: evolution strategies and Rechenberg's 1/5 rule, a random search that adjusts its own step size."
og_image: /assets/img/blog/optimization-day-14-en.png
permalink: /blog/2026/evolution-strategies/
tags: optimization evolution-strategies metaheuristics volume-discount industrial-engineering
categories: optimization-series
giscus_comments: false
related_posts: false
---

<link rel="stylesheet" href="{{ '/assets/css/justify.css' | relative_url }}?v=19">

<script src="{{ '/assets/js/lang-switch.js' | relative_url }}?v=1" data-lang="en" defer></script>

<script src="{{ '/assets/js/img-zoom.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/post-edit.js' | relative_url }}?v=1" data-src="{{ page.path }}" defer></script>
<script src="{{ '/assets/js/series-nav.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/share-buttons.js' | relative_url }}?v=4" defer></script>
<script src="{{ '/assets/js/code-view.js' | relative_url }}?v=1" defer></script>



*Series: Optimization in Industrial Engineering, Day #14. Topic: Evolution Strategies* · [Baca dalam Bahasa Indonesia]({{ '/id/tulisan/2026/evolution-strategies/' | relative_url }})

[Day #13]({{ '/blog/2026/particle-swarm-optimization/' | relative_url }}) covered a search with many solutions. This post returns to a single solution, but improves something that has been present since [Day #11]({{ '/blog/2026/searching-near-the-best/' | relative_url }}): the step size. Evolution strategies (ES) set the step size from the results of the search itself, not from a schedule fixed in advance.

### The Idea

ES dates from the 1960s. Three students at the Technical University of Berlin, Ingo Rechenberg, Hans-Paul Schwefel, and Peter Bienert, were looking for an aircraft wing shape with the least air drag. The problem could not be solved analytically, so the wing shape was changed slightly (mutation), tested, and only the better shape was kept.

The first version, (1 + 1) ES, has one parent. At every iteration, the parent is mutated into one offspring by adding a normally distributed random number:

$$x_o = x_p + \rho, \qquad \rho \sim N(0, \sigma^2)$$

If the offspring is better, it replaces the parent. Otherwise, it is discarded. This rule is the same as local random search on Day #11, and its result depends strongly on $$\sigma$$. A large $$\sigma$$ makes the search explore too much and lose precision, while a small one makes the search get trapped and slow.

Rechenberg proposed the 1/5 rule to set $$\sigma$$ automatically. A mutation is successful if the offspring is better than the parent. Within a window of $$w$$ iterations, the success rate $$\varphi = n_m / w$$ is computed, where $$n_m$$ is the number of successful mutations. If $$\varphi$$ is below 1/5, the steps are too large and $$\sigma$$ is reduced. If $$\varphi$$ is above 1/5, the steps are too small and $$\sigma$$ is increased:

$$\sigma \leftarrow c\,\sigma \ (\varphi < 1/5), \qquad \sigma \leftarrow \sigma / c \ (\varphi > 1/5)$$

Schwefel suggested $$c = 0.817$$. The reference book suggests $$w = \min(d, 30)$$, where $$d$$ is the number of variables. For John's store example, which has a single variable, this guideline gives $$w = 1$$.

As an illustration, with $$w = 3$$ a window has only four possible outcomes:

| Successful mutations in the window | φ | Change of σ |
| :--- | :--- | :--- |
| 0 of 3 | 0.00 | σ × 0.817 (shrinks) |
| 1 of 3 | 0.33 | σ ÷ 0.817 (grows) |
| 2 of 3 | 0.67 | σ ÷ 0.817 (grows) |
| 3 of 3 | 1.00 | σ ÷ 0.817 (grows) |

### Example: Back to John's Store

The problem is the same as in [Day #13]({{ '/blog/2026/particle-swarm-optimization/' | relative_url }}), with a starting point of $$Q = 100$$ and a budget of 100 cost evaluations. The initial step size is $$\sigma = 200$$ and the window is $$w = 3$$.

In one run, the first window failed, so $$\sigma$$ dropped to 163.4. Iteration 4 succeeded at $$Q = 169$$, iteration 5 at $$Q = 355$$ (10,350.85 USD), and iteration 9 at $$Q = 505$$ (10,109.01 USD). From iteration 4 to 33, $$\sigma$$ moved up and down between 163 and 245 while $$Q$$ came down gradually through 491, 481, 439, 411, and then 403 (9,930.07 USD). From iteration 34 no mutation succeeded until iteration 63, and $$\sigma$$ shrank from 244.8 to 39.7. Iteration 64 found $$Q = 401$$ and iteration 68 found $$Q = 400$$ with a cost of 9,925.00 USD. After that every mutation failed and $$\sigma$$ fell to 6.4. Of 100 mutations, 10 succeeded.

<img src="{{ '/assets/img/blog/optimization-day-14-en.svg' | relative_url }}" alt="Change of the step size sigma in one evolution strategies run with the 1/5 rule, and a comparison of six methods on a budget of 100 evaluations" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Figure 1. Left: step size σ in one run and the successful mutations. Right: percentage of runs ending exactly at Q = 400.</em></p>

All methods were run 100,000 times with a budget of 100 cost evaluations. The figures for Day #10 to #13 differ slightly from the earlier posts because different random seeds were used.

| Method | Mean best cost (USD) | Within 1% of best | Exactly Q = 400 |
| :--- | :--- | :--- | :--- |
| Random search (Day #10) | 9,937.58 | 99.9% | 11.7% |
| Adaptive random search (Day #11) | 9,926.16 | 100.0% | 61.5% |
| Simulated annealing (Day #12) | 9,944.98 | 93.1% | 73.2% |
| PSO, 10 particles (Day #13) | 9,926.22 | 99.9% | 71.1% |
| (1 + 1) ES, 1/5 rule, w = 1 (book guideline) | 10,039.56 | 72.2% | 67.2% |
| (1 + 1) ES, 1/5 rule, w = 3 | 9,928.02 | 99.1% | 84.4% |

The highest result (84.4%) comes from $$w = 3$$, a value chosen after several window sizes were tried. The other methods were not tuned in the same way, so the gap does not mean that ES is better. With the book guideline ($$w = 1$$), the exact result is on par with the other methods, but only 72.2% of runs end within 1% of the best cost.

### The Effect of the Window and the Initial σ

The table shows the effect of the window size (with $$\sigma = 200$$) and of the initial $$\sigma$$ (with $$w = 3$$):

| Setting | Mean best cost (USD) | Within 1% of best | Exactly Q = 400 |
| :--- | :--- | :--- | :--- |
| w = 1 | 10,038.98 | 72.1% | 67.1% |
| w = 2 | 9,938.83 | 95.6% | 95.2% |
| w = 3 | 9,928.10 | 99.0% | 84.7% |
| w = 5 | 9,927.05 | 99.8% | 56.2% |
| w = 10 | 9,928.67 | 100.0% | 32.4% |
| initial σ = 10 | 10,631.30 | 0.0% | 0.0% |
| initial σ = 50 | 10,301.82 | 23.2% | 21.7% |
| initial σ = 100 | 9,979.95 | 83.7% | 77.2% |
| initial σ = 200 | 9,928.12 | 99.0% | 84.5% |

A large window lets $$\sigma$$ adjust only ten times in 100 iterations (at $$w = 10$$), so the steps have no time to shrink and refine. A very small window ($$w = 1$$) makes $$\sigma$$ follow a single random outcome, which makes the steps unstable. In this example $$w = 2$$ gives the most exact results, but that value is not necessarily right for another problem. In addition, an initial $$\sigma$$ that is too small still leaves the search trapped around $$Q = 158$$, as on Day #11, because the 1/5 rule sets the step size but does not make the steps jump over a valley.

### Limitations of the 1/5 Rule

The 1/5 rule replaces the $$\sigma$$ schedule with other parameters, namely $$c$$, $$w$$, and the initial $$\sigma$$, and the table above shows that the result is sensitive to all three. The reference book also notes that the adaptive (1 + 1) ES can stall in a local optimum because $$\sigma$$ keeps shrinking, and on the 30-dimensional Salomon function the standard version actually gets closer to the optimum. In addition, John's store example has a single variable, so checking all 800 values of $$Q$$ is still cheaper. ES variants with several parents, such as (μ + λ) ES, are not covered here.

### So What Is It Good For?

There are three practical lessons. First, the step size can be set from the results of the search, without a schedule fixed in advance. Second, automatic adjustment still has parameters, so the window and the initial $$\sigma$$ need to be tested on the problem at hand. Third, on a jagged cost curve, what matters most is whether the initial step is large enough to leave the first valley.

---

### Python Script

The John's store example in this post can be reproduced with the Python script below. It shows how the 1/5 rule behaves, prints one run step by step, compares six methods on a budget of 100 evaluations (100,000 runs), tests the effect of the window and the initial $$\sigma$$, and draws the chart. It requires Python 3.9+ with `numpy` and `matplotlib`. The script contains the author's copyright notice (© 2026 Galih Prakoso, MIT License), which must be kept in every copy or modification.

<div class="code-view" data-src="{{ '/assets/code/day-14-evolution-strategy.py' | relative_url }}"><a href="{{ '/assets/code/day-14-evolution-strategy.py' | relative_url }}">day-14-evolution-strategy.py</a></div>

---

### References

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 10, Sections 10.1–10.2 and 10.5.1: Evolutionary Strategies, the (1 + 1) ES, and the Adaptive (1 + 1) ES, pp. 173–177 and 181–187). Springer Nature.
