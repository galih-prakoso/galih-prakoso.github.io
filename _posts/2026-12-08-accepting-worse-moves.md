---
layout: post
lang: en
title: "Accepting Worse Moves: Simulated Annealing"
date: 2026-12-08 12:00:00 +0300
description: "Optimization in Industrial Engineering, Day #12: simulated annealing, a random search that sometimes accepts worse moves to escape traps."
og_image: /assets/img/blog/optimization-day-12-en.png
permalink: /blog/2026/accepting-worse-moves/
tags: optimization simulated-annealing metaheuristics volume-discount industrial-engineering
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


*Series: Optimization in Industrial Engineering, Day #12. Topic: Simulated Annealing* · [Baca dalam Bahasa Indonesia]({{ '/id/tulisan/2026/simulated-annealing/' | relative_url }})

[Day #11]({{ '/blog/2026/searching-near-the-best/' | relative_url }}) showed that a random search that only accepts improvements can get trapped when its step size is too small. This post covers simulated annealing, which adds one rule: a worse move is sometimes accepted anyway.

### The Idea

Consider a marble on a bumpy tray. If the tray is still, the marble stays in the nearest valley, even when a deeper one exists. If the tray is shaken hard at first, the marble can hop over the hills between valleys. The shaking is then reduced gradually until the marble settles, and it is likely to end in a deep valley.

The method is inspired by annealing in metallurgy, where metal is heated and then cooled slowly. The quantity that plays the role of heat is called the temperature ($$T$$). The rule is as follows. A new value is drawn near the current one. If its cost is lower, it is accepted. If its cost is higher by $$\Delta$$, it is still accepted with probability:

$$P = e^{-\Delta / T}$$

At high temperature this probability is large, so the search freely crosses more expensive areas. As the temperature drops, the probability shrinks and the search behaves more like one that only accepts improvements. The temperature is lowered by multiplying it by a factor $$\alpha$$ smaller than 1 at every iteration, and the best value ever found is stored separately. Cuevas et al. note that the method resembles adaptive random search, but uses an equation taken from a physical process.

For the John's store example below, moving from $$Q = 158$$ to $$Q = 249$$ raises the cost by 66.35 USD:

| Temperature T | Probability of accepting that move |
| :--- | :--- |
| 300 | 80.2% |
| 100 | 51.5% |
| 30 | 11.0% |
| 10 | 0.1% |
| 3 | 0.0% |

### Example: Back to John's Store

The problem is the same as in [Day #11]({{ '/blog/2026/searching-near-the-best/' | relative_url }}), with a starting point of $$Q = 100$$ and 100 iterations. The initial step size is deliberately small ($$\sigma = 50$$), the setting that makes the method without temperature almost always get trapped. The initial temperature of 300 USD is lowered geometrically to 1 USD. The step size follows the same schedule as adaptive random search, so the only difference is the acceptance rule. The reference book uses temperature as the step size as well, while here the two are kept separate.

In one run, iteration 5 jumped to $$Q = 251$$ (10,201.20 USD), past the first price break. The current value then climbed through the middle segment by accepting more expensive moves: $$Q = 261$$, 268, 311, 332, 335, up to $$Q = 397$$ at a cost of 10,419.94 USD. Iteration 29 crossed to $$Q = 412$$ (9,945.36 USD), and $$Q = 400$$ was reached at iteration 70 with a cost of 9,925.00 USD. Of the 39 accepted moves, 22 were more expensive than the value at that time.

This run is one of the successful ones. As the table below shows, only about 23% of runs with this setting end exactly at $$Q = 400$$.

<img src="{{ '/assets/img/blog/optimization-day-12-en.svg' | relative_url }}" alt="Path of one simulated annealing run on the jagged cost curve, and a comparison with the method that only accepts improvements" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Figure 1. Left: path of one successful run. Right: percentage of runs ending within 1% of the best cost.</em></p>

### When Does Simulated Annealing Help?

Each setting was run 100,000 times with 100 iterations, starting at $$Q = 100$$. "Accept improvements only" is the adaptive random search from [Day #11]({{ '/blog/2026/searching-near-the-best/' | relative_url }}), and simulated annealing uses an initial temperature of 300.

| Initial step size | Method | Mean best cost (USD) | Within 1% of best | Exactly Q = 400 |
| :--- | :--- | :--- | :--- | :--- |
| 50 | Accept improvements only | 10,456.38 | 0.6% | 0.6% |
| 50 | Simulated annealing | 10,197.65 | 25.4% | 23.1% |
| 100 | Accept improvements only | 9,988.24 | 77.5% | 64.7% |
| 100 | Simulated annealing | 9,944.85 | 93.1% | 73.3% |
| 200 | Accept improvements only | 9,926.14 | 100.0% | 61.5% |
| 200 | Simulated annealing | 9,926.28 | 100.0% | 59.6% |

The benefit of simulated annealing depends on the step size. When the step is too small ($$\sigma = 50$$), the method that accepts improvements only is almost always trapped, while simulated annealing escapes in 25.4% of runs. At $$\sigma = 100$$, the share of runs ending within 1% of the best cost rises from 77.5% to 93.1%.

When the step is already large enough ($$\sigma = 200$$), the two are nearly equal, and simulated annealing is even slightly lower on the exact result (59.6% versus 61.5%) because some iterations are spent accepting more expensive moves. Simulated annealing does not replace a good step size, but it reduces the damage of a poorly chosen one.

### Limitations of Simulated Annealing

The method adds parameters: initial temperature, cooling rate, and final temperature. The temperature must match the scale of the cost. In this example the cost differences between moves range from tens to hundreds of USD, so an initial temperature of 300 is reasonable, while an initial temperature of 1 would reject almost every more expensive move. A temperature that is too high makes the search wander without direction. Also, for a single-variable problem like this one, checking all 800 values of $$Q$$ is still cheaper than running 100 iterations many times.

### So What Is It Good For?

There are three practical lessons. First, accepting worse moves in a controlled way lets a search escape traps that a downhill-only method cannot. Second, a slowly decreasing temperature moves the search from exploring to refining, as in adaptive random search. Third, the method still needs no slope, so it suits jagged cost functions, but its parameters need to be tested on the problem at hand.

---

### Python Script

The John's store example in this post can be reproduced with the Python script below. It computes the acceptance probabilities, prints one run step by step, compares the accept-improvements-only method with simulated annealing over 100,000 runs, and draws the chart. It requires Python 3.9+ with `numpy` and `matplotlib`. The script contains the author's copyright notice (© 2026 Galih Prakoso, MIT License), which must be kept in every copy or modification.

<div class="code-view" data-src="{{ '/assets/code/day-12-simulated-annealing.py' | relative_url }}"><a href="{{ '/assets/code/day-12-simulated-annealing.py' | relative_url }}">day-12-simulated-annealing.py</a></div>

---

### References

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 8, Sections 8.1–8.2: Introduction and Description of the Simulated Annealing Method, pp. 153–155). Springer Nature.
