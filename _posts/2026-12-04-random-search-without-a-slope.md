---
layout: post
lang: en
title: "Searching Without a Slope: Random Search"
date: 2026-12-04 12:00:00 +0300
description: "Optimization in Industrial Engineering, Day #10: random search, the simplest method that needs no slope, with its strengths and limits."
og_image: /assets/img/blog/optimization-day-10-en.png
permalink: /blog/2026/random-search/
tags: optimization random-search volume-discount eoq industrial-engineering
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

*Series: Optimization in Industrial Engineering, Day #10. Topic: Random Search* · [Baca dalam Bahasa Indonesia]({{ '/id/tulisan/2026/pencarian-acak/' | relative_url }})

[Day #9]({{ '/blog/2026/classical-methods-fail/' | relative_url }}) showed that gradient descent stops at the wrong answer when the cost curve is jagged. This post looks at the simplest method that needs no slope at all: random search.

### The Idea

To find the cheapest food stall in a city, someone could try a few stalls picked at random and remember the lowest price seen so far. No map or directions are needed, and the more stalls are tried, the better the chance of finding a cheap one.

Random search works the same way. It has three steps: define the range of values that may be chosen, set the number of trials (iterations), and then repeat three actions: draw a value, compute its cost, and keep the best value found so far. Because it only needs the value of the objective function, it does not care whether the curve is smooth or jagged. Cuevas et al. introduce it as the first method for the volume-discount problem, and as the foundation for more advanced methods.

### Example: John's Shop Again

The problem is the same as in [Day #9]({{ '/blog/2026/classical-methods-fail/' | relative_url }}): $$D = 1{,}000$$, $$S = 50$$, $$H = 4$$, with a price of 10 USD per unit for orders below 250, 9.5 USD for 250 to 399, and 9 USD for 400 or more. The order quantity $$Q$$ is a whole number from 1 to 800.

In one run of 50 draws, the best value changed six times: from $$Q = 671$$ (cost 10,416.52 USD) on the first draw, then $$Q = 332$$, 268, 481, and 447, to $$Q = 409$$ on draw 44 with a cost of 9,940.25 USD. That is only 0.15% above the best answer ($$Q = 400$$, 9,925 USD) and about 6.5% cheaper than the gradient descent answer ($$Q = 158$$, 10,632.46 USD). Not a single step used a slope.

The stored best cost can only go down or stay the same. A worse draw is ignored, and a better draw replaces the stored value. The final result is therefore never worse than the first draw, and the more draws are made, the smaller the chance of missing the cheap area.

<img src="{{ '/assets/img/blog/optimization-day-10-en.svg' | relative_url }}" alt="One run of random search on a jagged cost curve, and the success rate by number of draws" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Figure 1. Left: 50 random draws on the cost curve. Right: how often the result lands close to the best value.</em></p>

### How Reliable Is It?

A single run can be lucky or unlucky, so the search was repeated 100,000 times for each number of draws.

| Number of draws | Mean best cost (USD) | Result within 1% of best | Exactly Q = 400 |
| :--- | :--- | :--- | :--- |
| 10 | 10,044.25 | 53.3% | 1.3% |
| 25 | 9,977.23 | 84.6% | 3.1% |
| 50 | 9,950.96 | 97.6% | 6.1% |
| 100 | 9,937.67 | 99.9% | 11.8% |
| 200 | 9,930.94 | 100.0% | 22.0% |
| 400 | 9,927.59 | 100.0% | 39.7% |

The explanation is simple. Of the 800 values of Q, 58 values (Q = 400 to 457) have a cost within 1% of the best, so one draw has a 7.25% chance of landing in that area. With 50 draws, the chance that at least one lands there is already about 98%. Hitting exactly Q = 400, on the other hand, has only a 1-in-800 chance per draw, so it reaches only about 40% after 400 draws.

Random search quickly gives a good answer, but it does not guarantee the exact one. In this experiment, even 10 draws almost always beat the Q = 158 from gradient descent.

### Its Limits

There are two limits. First, every draw is independent: earlier results are not used to choose later draws. Every value in the range has the same chance of being picked, so the search keeps spreading across the whole range, including areas that are already clearly expensive.

Second, the search space grows very fast as variables are added. One variable with 800 choices has only 800 combinations. Two variables give 640,000 combinations, three give 512 million, and five give about 3.3 × 10<sup>14</sup>. In John's example, checking all 800 values of Q is actually cheaper than making 400 draws. Random search only becomes truly useful when the search space is too large to check completely. Cuevas et al. also mention variants such as local random search and adaptive random search, which use information from earlier iterations and will be covered in the coming posts.

### So What Is It For?

There are three practical lessons. First, random search is a good baseline: if a more complicated method cannot beat random draws, something needs checking. Second, it is not disturbed by cost functions that are jagged, tiered, or given as tables, because it only needs the cost value. Third, the number of draws determines the quality of the result, so it should be set according to the available time and computing resources.

---

### Python Script

John's example in this post can be reproduced with the Python script below. It prints one run step by step, repeats the search 100,000 times for several numbers of draws, computes the size of the search space, and plots the result. It requires Python 3.9+ with `numpy` and `matplotlib`. The script carries the author's copyright notice (© 2026 Galih Prakoso, MIT License), which must remain in every copy or modification.

<div class="code-view" data-src="{{ '/assets/code/day-10-random-search.py' | relative_url }}"><a href="{{ '/assets/code/day-10-random-search.py' | relative_url }}">day-10-random-search.py</a></div>

---

### References

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 2, Section 2.7: The Random Search Algorithm, pp. 35–37). Springer Nature.
