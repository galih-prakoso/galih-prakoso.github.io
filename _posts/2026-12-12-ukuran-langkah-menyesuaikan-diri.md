---
layout: post
lang: id
title: "Evolution Strategies: Ukuran Langkah yang Diatur Otomatis"
date: 2026-12-12 12:00:00 +0300
description: "Optimasi di Teknik Industri, Hari #14: evolution strategies dan aturan 1/5 Rechenberg, pencarian acak dengan ukuran langkah yang diatur otomatis."
og_image: /assets/img/blog/optimization-day-14-id.png
permalink: /id/tulisan/2026/evolution-strategies/
tags: optimasi evolution-strategies metaheuristik diskon-volume teknik-industri
categories: seri-optimasi
giscus_comments: false
related_posts: false
---

<link rel="stylesheet" href="{{ '/assets/css/justify.css' | relative_url }}?v=19">

<script src="{{ '/assets/js/lang-switch.js' | relative_url }}?v=1" data-lang="id" defer></script>

<script src="{{ '/assets/js/img-zoom.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/post-edit.js' | relative_url }}?v=1" data-src="{{ page.path }}" defer></script>
<script src="{{ '/assets/js/series-nav.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/share-buttons.js' | relative_url }}?v=4" defer></script>
<script src="{{ '/assets/js/code-view.js' | relative_url }}?v=1" defer></script>

<script src="{{ '/assets/js/lang-nav-id.js' | relative_url }}" defer></script>
<script src="{{ '/assets/js/tag-links.js' | relative_url }}?v=1" defer></script>


*Seri: Optimasi di Teknik Industri, Hari #14. Topik: Evolution Strategies* · [Read in English]({{ '/blog/2026/evolution-strategies/' | relative_url }})

[Hari #13]({{ '/id/tulisan/2026/particle-swarm-optimization/' | relative_url }}) membahas pencarian dengan banyak solusi. Tulisan ini kembali ke satu solusi, tetapi dengan perbaikan pada hal yang sudah muncul sejak [Hari #11]({{ '/id/tulisan/2026/local-adaptive-random-search/' | relative_url }}): ukuran langkah. Evolution strategies (ES) mengatur ukuran langkah dari hasil pencarian sendiri, bukan dari jadwal yang ditentukan di awal.

### Ide Pemikiran

ES berasal dari tahun 1960-an. Tiga mahasiswa Technical University of Berlin, Ingo Rechenberg, Hans-Paul Schwefel, dan Peter Bienert, mencari bentuk sayap pesawat dengan hambatan udara paling kecil. Masalah tersebut tidak bisa diselesaikan secara analitik, sehingga bentuk sayap diubah sedikit (mutasi), diuji, dan hanya bentuk yang lebih baik yang dipertahankan.

Versi pertamanya, (1 + 1) ES, memiliki satu induk (parent). Pada setiap iterasi, induk dimutasi menjadi satu anak (offspring) dengan menambahkan bilangan acak berdistribusi normal:

$$x_o = x_p + \rho, \qquad \rho \sim N(0, \sigma^2)$$

Jika anak lebih baik, anak menggantikan induk. Jika tidak, anak dibuang. Aturan ini sama dengan local random search pada Hari #11, dan hasilnya sangat bergantung pada $$\sigma$$. Nilai $$\sigma$$ yang besar membuat pencarian terlalu menjelajah dan kurang tepat, sedangkan nilai yang kecil membuat pencarian terjebak dan lambat.

Rechenberg mengusulkan aturan 1/5 untuk mengatur $$\sigma$$ secara otomatis. Mutasi disebut berhasil jika anak lebih baik daripada induk. Dalam satu window berisi $$w$$ iterasi, dihitung persentase keberhasilan $$\varphi = n_m / w$$, dengan $$n_m$$ jumlah mutasi yang berhasil. Jika $$\varphi$$ di bawah 1/5, langkah terlalu besar dan $$\sigma$$ diperkecil. Jika $$\varphi$$ di atas 1/5, langkah terlalu kecil dan $$\sigma$$ diperbesar:

$$\sigma \leftarrow c\,\sigma \ (\varphi < 1/5), \qquad \sigma \leftarrow \sigma / c \ (\varphi > 1/5)$$

Schwefel menyarankan $$c = 0{,}817$$. Buku rujukan menyarankan $$w = \min(d, 30)$$, dengan $$d$$ jumlah variabel. Untuk contoh toko John yang hanya memiliki satu variabel, panduan tersebut memberi $$w = 1$$.

Sebagai gambaran, pada $$w = 3$$ hanya ada empat kemungkinan hasil window:

| Mutasi berhasil dalam window | φ | Perubahan σ |
| :--- | :--- | :--- |
| 0 dari 3 | 0,00 | σ × 0,817 (mengecil) |
| 1 dari 3 | 0,33 | σ ÷ 0,817 (membesar) |
| 2 dari 3 | 0,67 | σ ÷ 0,817 (membesar) |
| 3 dari 3 | 1,00 | σ ÷ 0,817 (membesar) |

### Contoh: Kembali ke Permasalahan Toko John

Masalahnya sama dengan [Hari #13]({{ '/id/tulisan/2026/particle-swarm-optimization/' | relative_url }}), dengan titik awal $$Q = 100$$ dan budget 100 evaluasi biaya. Ukuran langkah awal $$\sigma = 200$$ dan window $$w = 3$$.

Pada satu percobaan, window pertama gagal sehingga $$\sigma$$ turun menjadi 163,4. Iterasi ke-4 berhasil ke $$Q = 169$$, iterasi ke-5 ke $$Q = 355$$ (10.350,85 USD), dan iterasi ke-9 ke $$Q = 505$$ (10.109,01 USD). Selama iterasi ke-4 sampai ke-33, $$\sigma$$ naik turun di antara 163 dan 245 dan $$Q$$ turun bertahap sampai 491, 481, 439, 411, lalu 403 (9.930,07 USD). Sejak iterasi ke-34 tidak ada mutasi yang berhasil sampai iterasi ke-63, dan $$\sigma$$ menyusut dari 244,8 menjadi 39,7. Iterasi ke-64 menemukan $$Q = 401$$ dan iterasi ke-68 menemukan $$Q = 400$$ dengan biaya 9.925,00 USD. Setelah itu seluruh mutasi gagal dan $$\sigma$$ turun sampai 6,4. Dari 100 mutasi, 10 berhasil.

<img src="{{ '/assets/img/blog/optimization-day-14-id.svg' | relative_url }}" alt="Perubahan ukuran langkah sigma pada satu percobaan evolution strategies dengan aturan 1/5, dan perbandingan enam metode pada budget 100 evaluasi" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Gambar 1. Kiri: ukuran langkah σ pada satu percobaan dan mutasi yang berhasil. Kanan: persentase percobaan yang berakhir tepat di Q = 400.</em></p>

Seluruh metode dijalankan 100.000 kali dengan budget 100 evaluasi biaya. Angka metode Hari #10 sampai #13 sedikit berbeda dari tulisan sebelumnya karena memakai seed acak yang berbeda.

| Metode | Rata-rata biaya terbaik (USD) | Dalam 1% dari terbaik | Tepat Q = 400 |
| :--- | :--- | :--- | :--- |
| Random search (Hari #10) | 9.937,58 | 99,9% | 11,7% |
| Adaptive random search (Hari #11) | 9.926,16 | 100,0% | 61,5% |
| Simulated annealing (Hari #12) | 9.944,98 | 93,1% | 73,2% |
| PSO, 10 partikel (Hari #13) | 9.926,22 | 99,9% | 71,1% |
| (1 + 1) ES, aturan 1/5, w = 1 (panduan buku) | 10.039,56 | 72,2% | 67,2% |
| (1 + 1) ES, aturan 1/5, w = 3 | 9.928,02 | 99,1% | 84,4% |

Hasil tertinggi (84,4%) diperoleh dengan $$w = 3$$, yaitu nilai yang dipilih setelah beberapa ukuran window dicoba. Metode lain tidak disetel dengan cara yang sama, sehingga selisih tersebut tidak berarti bahwa ES lebih baik. Dengan panduan buku ($$w = 1$$), hasilnya setara dengan metode lain pada nilai tepat, tetapi hanya 72,2% percobaan yang berakhir dalam 1% dari biaya terbaik.

### Pengaruh Window dan σ Awal

Tabel berikut menunjukkan pengaruh ukuran window (dengan $$\sigma = 200$$) dan $$\sigma$$ awal (dengan $$w = 3$$):

| Pengaturan | Rata-rata biaya terbaik (USD) | Dalam 1% dari terbaik | Tepat Q = 400 |
| :--- | :--- | :--- | :--- |
| w = 1 | 10.038,98 | 72,1% | 67,1% |
| w = 2 | 9.938,83 | 95,6% | 95,2% |
| w = 3 | 9.928,10 | 99,0% | 84,7% |
| w = 5 | 9.927,05 | 99,8% | 56,2% |
| w = 10 | 9.928,67 | 100,0% | 32,4% |
| σ awal = 10 | 10.631,30 | 0,0% | 0,0% |
| σ awal = 50 | 10.301,82 | 23,2% | 21,7% |
| σ awal = 100 | 9.979,95 | 83,7% | 77,2% |
| σ awal = 200 | 9.928,12 | 99,0% | 84,5% |

Window yang besar membuat $$\sigma$$ hanya disesuaikan sepuluh kali dalam 100 iterasi (pada $$w = 10$$), sehingga langkah belum sempat mengecil untuk menyisir. Window yang sangat kecil ($$w = 1$$) membuat $$\sigma$$ berubah mengikuti satu hasil acak, sehingga langkah menjadi tidak stabil. Pada contoh ini, $$w = 2$$ memberi hasil tepat terbanyak, tetapi nilai tersebut belum tentu cocok untuk masalah lain. Selain itu, $$\sigma$$ awal yang terlalu kecil tetap membuat pencarian terjebak di sekitar $$Q = 158$$, seperti pada Hari #11, karena aturan 1/5 mengatur ukuran langkah tetapi tidak membuat langkah melompati lembah.

### Batasan Aturan 1/5

Aturan 1/5 menggantikan jadwal $$\sigma$$ dengan parameter lain, yaitu $$c$$, $$w$$, dan $$\sigma$$ awal, dan tabel di atas menunjukkan bahwa hasilnya peka terhadap ketiganya. Buku rujukan juga mencatat bahwa adaptive (1 + 1) ES bisa macet di local optimum karena $$\sigma$$ terus mengecil, dan pada fungsi Salomon 30 dimensi, versi standar justru mendekati optimum lebih baik. Selain itu, contoh toko John hanya memiliki satu variabel, sehingga memeriksa seluruh 800 nilai $$Q$$ tetap lebih murah. Varian ES dengan banyak induk, seperti (μ + λ) ES, tidak dibahas di sini.

### Lalu Apa Gunanya?

Ada tiga pelajaran praktis. Pertama, ukuran langkah bisa diatur dari hasil pencarian, tanpa jadwal yang harus ditentukan di awal. Kedua, pengaturan otomatis tetap memiliki parameter, sehingga window dan $$\sigma$$ awal perlu diuji pada masalah yang dihadapi. Ketiga, pada kurva biaya bergerigi, yang paling menentukan adalah apakah langkah awal cukup besar untuk keluar dari lembah pertama.

---

### Script Python

Contoh toko John pada tulisan ini dapat direproduksi dengan script Python berikut. Script menampilkan perilaku aturan 1/5, satu percobaan langkah demi langkah, perbandingan enam metode pada budget 100 evaluasi (100.000 percobaan), pengaruh window dan $$\sigma$$ awal, lalu menggambar grafiknya. Dibutuhkan Python 3.9+ dengan `numpy` dan `matplotlib`. Script memuat pernyataan hak cipta penulis (© 2026 Galih Prakoso, MIT License) yang harus tetap disertakan pada setiap salinan atau modifikasi.

<div class="code-view" data-src="{{ '/assets/code/day-14-evolution-strategy.py' | relative_url }}"><a href="{{ '/assets/code/day-14-evolution-strategy.py' | relative_url }}">day-14-evolution-strategy.py</a></div>

---

### Referensi

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 10, Sections 10.1–10.2 and 10.5.1: Evolutionary Strategies, the (1 + 1) ES, and the Adaptive (1 + 1) ES, pp. 173–177 and 181–187). Springer Nature.
