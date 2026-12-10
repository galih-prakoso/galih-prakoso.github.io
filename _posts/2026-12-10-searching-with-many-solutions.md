---
layout: post
lang: en
title: "Particle Swarm Optimization: Searching with Many Solutions at Once"
date: 2026-12-10 12:00:00 +0300
description: "Optimization in Industrial Engineering, Day #13: particle swarm optimization, a search that keeps many solutions and shares information between them."
og_image: /assets/img/blog/optimization-day-13-en.png
permalink: /blog/2026/particle-swarm-optimization/
tags: optimization particle-swarm metaheuristics volume-discount industrial-engineering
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



*Series: Optimization in Industrial Engineering, Day #13. Topic: Particle Swarm Optimization* · [Baca dalam Bahasa Indonesia]({{ '/id/tulisan/2026/particle-swarm-optimization/' | relative_url }})

The methods from [Day #10]({{ '/blog/2026/random-search/' | relative_url }}) to [Day #12]({{ '/blog/2026/accepting-worse-moves/' | relative_url }}) always kept a single solution. The old solution was dropped as soon as a better one appeared. This post covers particle swarm optimization (PSO), which keeps many solutions at once and lets them share information.

### The Idea

Consider a flock of birds looking for food over a wide area. There is no leader. Each bird remembers the best place it has visited itself, and knows the best place found by the whole flock. The direction each bird flies is influenced by three things: its previous direction, its own memory, and the information from the flock.

In PSO, each bird is called a particle, which is one solution (here, one value of $$Q$$). A particle has a position $$x$$ and a velocity $$v$$, and remembers the best position it has reached ($$p_{best}$$). The best position of the whole swarm is $$g_{best}$$. At every iteration, all particles move by the rule:

$$v \leftarrow \omega\, v + c_1 r_1 (p_{best} - x) + c_2 r_2 (g_{best} - x)$$

$$x \leftarrow x + v$$

The velocity has three terms. The first is inertia: $$\omega$$ sets how much of the previous velocity is kept. The second pulls the particle toward $$p_{best}$$ (personal cognition), and the third pulls it toward $$g_{best}$$ (social cognition). The constants $$c_1$$ and $$c_2$$ set the strength of the pulls, and $$r_1$$ and $$r_2$$ are random numbers between 0 and 1. At the first iteration the velocity is zero. Particles always keep moving, but $$p_{best}$$ and $$g_{best}$$ store the best solutions found, so nothing is lost.

As a worked example, suppose a particle is at $$Q = 300$$ with $$v = 20$$, $$p_{best} = 250$$, $$g_{best} = 400$$, $$\omega = 0.5$$, $$c_1 = c_2 = 1.5$$, and $$r_1 = r_2 = 0.5$$:

| Term | Calculation | Value |
| :--- | :--- | :--- |
| Inertia | 0.5 × 20 | +10.0 |
| Personal cognition | 1.5 × 0.5 × (250 − 300) | −37.5 |
| Social cognition | 1.5 × 0.5 × (400 − 300) | +75.0 |
| New velocity | | 47.5 |

The new position is 300 + 47.5 = 347.5, rounded to $$Q = 348$$. The pull toward $$g_{best}$$ is stronger than the pull toward $$p_{best}$$, so the particle moves to the right even though $$p_{best}$$ is on the left.

### Example: Back to John's Store

The problem is the same as in [Day #12]({{ '/blog/2026/accepting-worse-moves/' | relative_url }}). The swarm has 10 particles with starting positions drawn uniformly over $$Q = 1$$ to 800, so no starting point needs to be chosen. The parameters are $$\omega = 0.5$$ and $$c_1 = c_2 = 1.5$$. The swarm moves for 10 iterations, or 100 cost evaluations, the same budget as the earlier methods.

In one run, the 10 particles first spread from $$Q = 69$$ to 641. At iteration 2, nine particles were already at $$Q = 442$$ to 598, pulled toward $$g_{best}$$. At iteration 4 the swarm spread out again ($$Q = 133$$ to 729) because the earlier velocities were still carrying the particles, at iteration 7 it gathered at $$Q = 347$$ to 612, and at iteration 10 six particles were at $$Q = 401$$ to 416. The best solution found was $$Q = 400$$ with a cost of 9,925.00 USD.

<img src="{{ '/assets/img/blog/optimization-day-13-en.svg' | relative_url }}" alt="Positions of 10 particles on the jagged cost curve at iterations 1, 4, and 10, and a comparison of four methods on a budget of 100 evaluations" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Figure 1. Left: positions of the 10 particles at three iterations. Right: percentage of runs ending exactly at Q = 400.</em></p>

All methods were run 100,000 times with a budget of 100 cost evaluations. The methods from Day #11 and #12 start at $$Q = 100$$, while PSO starts from 10 random positions.

| Method | Mean best cost (USD) | Within 1% of best | Exactly Q = 400 |
| :--- | :--- | :--- | :--- |
| Random search (Day #10) | 9,937.63 | 99.9% | 11.7% |
| Adaptive random search (Day #11) | 9,926.19 | 100.0% | 61.6% |
| Simulated annealing (Day #12) | 9,944.13 | 93.4% | 73.6% |
| PSO, 10 particles (Day #13) | 9,926.28 | 99.8% | 70.9% |

On the same budget, PSO is on the same level as simulated annealing. The gap between 70.9% and 73.6% does not show that either method is better, because the parameters of neither were tuned. What stands out is that PSO needs no starting point.

### The Effect of Inertia and Swarm Size

Two settings shape the result of PSO. The table shows the inertia factor $$\omega$$ (10 particles, $$c_1 = c_2 = 1.5$$) and the swarm size (with $$\omega = 0.5$$, particles × iterations fixed at 100):

| Setting | Mean best cost (USD) | Within 1% of best | Exactly Q = 400 |
| :--- | :--- | :--- | :--- |
| ω = 0.3 | 9,926.22 | 99.6% | 92.4% |
| ω = 0.5 | 9,926.31 | 99.8% | 70.9% |
| ω = 0.7 | 9,927.32 | 100.0% | 49.0% |
| ω = 0.9 | 9,929.25 | 100.0% | 35.0% |
| 5 particles × 20 iterations | 9,933.07 | 97.4% | 95.6% |
| 10 particles × 10 iterations | 9,926.25 | 99.9% | 71.0% |
| 20 particles × 5 iterations | 9,927.51 | 100.0% | 43.9% |

With a limited number of iterations, a small $$\omega$$ makes the swarm gather quickly and the result more exact, while a large $$\omega$$ keeps the particles running and leaves no time to refine. The swarm size shows a trade-off between exploration and exploitation. A small swarm has more iterations to refine (95.6% exact), but 2.6% of runs stopped far from the optimum because a few particles easily gather in the wrong area. A large swarm explores more safely (100.0% within 1% of best), but with only 5 iterations it rarely refines to the exact value.

### Limitations of PSO

PSO has several parameters, namely $$\omega$$, $$c_1$$, $$c_2$$, the number of particles, and the number of iterations, and the results above show that all of them matter. All particles can also gather in one area before the best area is found, and once gathered, the swarm has difficulty exploring again. In addition, John's store example has a single variable, so checking all 800 values of $$Q$$ is still cheaper. PSO is more relevant for problems with many variables, where the number of value combinations to check grows very quickly.

### So What Is It Good For?

There are three practical lessons. First, keeping many solutions lets the search start without a chosen starting point and explore several areas at once. Second, sharing information through $$g_{best}$$ speeds up the search toward promising areas. Third, as with the earlier methods, the balance between exploring and refining is set by parameters, so they need to be tested on the problem at hand.

---

### Python Script

The John's store example in this post can be reproduced with the Python script below. It computes one velocity update, prints the swarm positions at several iterations, compares four methods on a budget of 100 evaluations (100,000 runs), tests the effect of $$\omega$$ and swarm size, and draws the chart. It requires Python 3.9+ with `numpy` and `matplotlib`. The script contains the author's copyright notice (© 2026 Galih Prakoso, MIT License), which must be kept in every copy or modification.

<div class="code-view" data-src="{{ '/assets/code/day-13-particle-swarm.py' | relative_url }}"><a href="{{ '/assets/code/day-13-particle-swarm.py' | relative_url }}">day-13-particle-swarm.py</a></div>

---

### References

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 9, Sections 9.1–9.2: Introduction and Description of the PSO Method, pp. 159–164). Springer Nature.
