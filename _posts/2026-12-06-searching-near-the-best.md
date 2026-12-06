---
layout: post
lang: en
title: "Searching Near the Best: Local and Adaptive Random Search"
date: 2026-12-06 12:00:00 +0300
description: "Optimization in Industrial Engineering, Day #11: local and adaptive random search, random search that uses earlier results."
og_image: /assets/img/blog/optimization-day-11-en.png
permalink: /blog/2026/searching-near-the-best/
tags: optimization random-search local-random-search adaptive-random-search volume-discount industrial-engineering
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


*Series: Optimization in Industrial Engineering, Day #11. Topic: Local and Adaptive Random Search* · [Baca dalam Bahasa Indonesia]({{ '/id/tulisan/2026/local-adaptive-random-search/' | relative_url }})

[Day #10]({{ '/blog/2026/random-search/' | relative_url }}) showed that random search needs no slope, but every draw ignores the earlier results. This post covers two variants that use those results: local random search and adaptive random search.

### The Idea

After finding a cheap food stall, it makes more sense to look on the streets around that stall than across the whole city with equal chances. If the stall being looked for has not been found yet, the search range can be widened again.

Local random search applies this idea. The next value is no longer drawn uniformly from the whole range, but from a normal distribution centered on the current best value. The parameter $$\sigma$$ (standard deviation) sets the step size: about 68% of draws fall within $$\sigma$$ of the center, and about 95% within $$2\sigma$$. Draws outside the range are discarded, and the best value is replaced only if the draw is cheaper.

Adaptive random search adds one more step: $$\sigma$$ is reduced as iterations pass. Early in the search the steps are wide (exploration), then they narrow to comb the area around the best value (exploitation). Cuevas et al. present both variants as an example of how a method can evolve through small changes in the way values are drawn.

### Example: Back to John's Problem

The problem is the same as in [Day #10]({{ '/blog/2026/random-search/' | relative_url }}), with a starting point of $$Q = 100$$, the same start used for gradient descent in [Day #9]({{ '/blog/2026/classical-methods-fail/' | relative_url }}).

In one adaptive random search (100 iterations, initial $$\sigma$$ of 200), the best value moved on iteration 1 to $$Q = 211$$ (cost 10,658.97 USD), still on the same curve segment as the start. Iteration 2 jumped to $$Q = 254$$ (10,204.85 USD), crossing the first price jump. Iteration 7 reached $$Q = 425$$ (9,967.65 USD). After that the steps got smaller: $$Q = 418$$ (iteration 29), 411 (61), 403 (63), and finally $$Q = 401$$ on iteration 99 with a cost of 9,926.69 USD, only 0.02% above the best answer.

<img src="{{ '/assets/img/blog/optimization-day-11-en.svg' | relative_url }}" alt="Path of one adaptive random search on the jagged cost curve, and a comparison of how often each method ends exactly at Q = 400" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Figure 1. Left: path of the best value. Right: how often each method ends exactly at Q = 400.</em></p>

### The Effect of Step Size

Each method was run 100,000 times with 100 iterations, starting from $$Q = 100$$.

| Method | Mean best cost (USD) | Within 1% of best | Exactly Q = 400 |
| :--- | :--- | :--- | :--- |
| Random search (Day #10), 100 draws | 9,937.67 | 99.9% | 11.8% |
| Local, σ = 10 | 10,632.46 | 0.0% | 0.0% |
| Local, σ = 50 | 10,179.68 | 13.5% | 4.6% |
| Local, σ = 100 | 9,929.39 | 99.9% | 29.5% |
| Local, σ = 200 | 9,932.95 | 100.0% | 17.7% |
| Adaptive, initial σ = 200 | 9,926.14 | 100.0% | 61.5% |
| Adaptive, initial σ = 400 | 9,927.85 | 100.0% | 38.3% |

These results show three things. First, a $$\sigma$$ that is too small traps the search. With $$\sigma = 10$$, every run ends at $$Q = 158$$ (10,632.46 USD), the same answer as gradient descent. From that point, jumping to the next price area ($$Q \geq 250$$) needs a step of 92, which is 9.2 times $$\sigma$$, so it almost never happens. Unlike gradient descent, this trap can be avoided by increasing $$\sigma$$.

Second, a fixed and large $$\sigma$$ can jump over to the cheap area, but is less precise once it is near the optimum. At $$\sigma = 200$$, only 17.7% of runs end exactly at $$Q = 400$$, lower than $$\sigma = 100$$ (29.5%).

Third, adaptive random search combines both. With an initial $$\sigma$$ of 200, 61.5% of runs end exactly at $$Q = 400$$, far above plain random search (11.8%) with the same number of evaluations. The initial $$\sigma$$ still matters, though: at 400, the result drops to 38.3% because some early iterations are wasted on steps that are too wide.

### Its Limits

Both variants add a new parameter to choose: $$\sigma$$ in local random search, and the initial $$\sigma$$ plus how it shrinks in adaptive random search. A poor choice can give a bad answer, like $$\sigma = 10$$ in the example above. In addition, both variants accept only better values, so the search never moves in a more expensive direction to get out of a poor area.

### So What Is It For?

There are three practical lessons. First, using earlier results makes the search far more precise for the same number of evaluations. Second, step size sets the balance between exploring and combing, and in this example a shrinking step size gave the best result. Third, these methods still need no slope, so they suit jagged cost functions such as volume discounts.

---

### Python Script

John's example in this post can be reproduced with the Python script below. It prints one adaptive random search step by step, compares several $$\sigma$$ settings over 100,000 runs, and plots the result. It requires Python 3.9+ with `numpy` and `matplotlib`. The script carries the author's copyright notice (© 2026 Galih Prakoso, MIT License), which must remain in every copy or modification.

<div class="code-view" data-src="{{ '/assets/code/day-11-local-adaptive-search.py' | relative_url }}"><a href="{{ '/assets/code/day-11-local-adaptive-search.py' | relative_url }}">day-11-local-adaptive-search.py</a></div>

---

### References

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 7, Sections 7.3–7.4: The Random Search Algorithm and The Adaptive Random Search Method, pp. 133–141). Springer Nature.
