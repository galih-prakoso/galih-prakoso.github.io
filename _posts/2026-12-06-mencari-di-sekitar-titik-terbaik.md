---
layout: post
lang: id
title: "Pencarian di Sekitar Titik Terbaik: Local dan Adaptive Random Search"
date: 2026-12-06 12:00:00 +0300
description: "Optimasi di Teknik Industri, Hari #11: local dan adaptive random search, pencarian acak yang memanfaatkan hasil sebelumnya."
og_image: /assets/img/blog/optimization-day-11-id.png
permalink: /id/tulisan/2026/local-adaptive-random-search/
tags: optimasi random-search local-random-search adaptive-random-search diskon-volume teknik-industri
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

*Seri: Optimasi di Teknik Industri, Hari #11. Topik: Local dan Adaptive Random Search* · [Read in English]({{ '/blog/2026/searching-near-the-best/' | relative_url }})

[Hari #10]({{ '/id/tulisan/2026/pencarian-acak/' | relative_url }}) menunjukkan bahwa pencarian acak tidak memerlukan kemiringan, tetapi setiap pengundian mengabaikan hasil sebelumnya. Tulisan ini membahas dua varian yang memanfaatkan hasil tersebut: local random search dan adaptive random search.

### Ide Pemikiran

Sebagai contoh, setelah menemukan warung yang murah, pencarian berikutnya lebih masuk akal dilakukan di jalan-jalan sekitar warung tersebut, bukan di seluruh kota dengan peluang yang sama. Jika warung yang dicari belum ditemukan, jangkauan pencarian bisa diperluas lagi.

Local random search menerapkan hal ini. Nilai berikutnya tidak lagi diundi secara seragam dari seluruh rentang, melainkan dari distribusi normal yang berpusat pada nilai terbaik saat ini. Parameter $$\sigma$$ (standar deviasi) mengatur jarak langkah: sekitar 68% undian jatuh dalam jarak $$\sigma$$ dari pusat, dan sekitar 95% dalam jarak $$2\sigma$$. Undian yang keluar dari rentang diabaikan, dan nilai terbaik hanya diganti jika hasil undian lebih murah.

Adaptive random search menambahkan satu langkah lagi: $$\sigma$$ diperkecil seiring bertambahnya iterasi. Pada awal pencarian, langkah yang diambil lebar (exploration), lalu semakin sempit untuk menyisir area di sekitar nilai terbaik (exploitation). Cuevas dkk. membahas kedua varian ini sebagai contoh bagaimana sebuah metode bisa berkembang dengan perubahan kecil pada cara mengundi.

### Contoh: Kembali ke Permasalahan Toko John

Masalahnya sama dengan [Hari #10]({{ '/id/tulisan/2026/pencarian-acak/' | relative_url }}), dengan titik awal $$Q = 100$$, yaitu titik awal yang sama dengan gradient descent pada [Hari #9]({{ '/id/tulisan/2026/metode-klasik-gagal/' | relative_url }}).

Pada satu kali adaptive random search (100 iterasi, $$\sigma$$ awal 200), nilai terbaik pada iterasi pertama berpindah ke $$Q = 211$$ (biaya 10.658,97 USD), masih pada segmen kurva yang sama dengan titik awal. Iterasi ke-2 melompat ke $$Q = 254$$ (10.204,85 USD), melewati lompatan harga pertama. Iterasi ke-7 mencapai $$Q = 425$$ (9.967,65 USD). Setelah itu langkah semakin kecil: $$Q = 418$$ (iterasi 29), 411 (61), 403 (63), dan akhirnya $$Q = 401$$ pada iterasi ke-99 dengan biaya 9.926,69 USD, hanya 0,02% di atas jawaban terbaik.

<img src="{{ '/assets/img/blog/optimization-day-11-id.svg' | relative_url }}" alt="Lintasan satu kali adaptive random search pada kurva biaya bergerigi, dan perbandingan peluang berakhir tepat di Q = 400" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Gambar 1. Kiri: lintasan nilai terbaik. Kanan: seberapa sering setiap metode berakhir tepat di Q = 400.</em></p>

### Pengaruh Ukuran Langkah

Setiap metode dijalankan 100.000 kali dengan 100 iterasi, dimulai dari $$Q = 100$$.

| Metode | Rata-rata biaya terbaik (USD) | Dalam 1% dari terbaik | Tepat Q = 400 |
| :--- | :--- | :--- | :--- |
| Random search (Hari #10), 100 undian | 9.937,67 | 99,9% | 11,8% |
| Local, σ = 10 | 10.632,46 | 0,0% | 0,0% |
| Local, σ = 50 | 10.179,68 | 13,5% | 4,6% |
| Local, σ = 100 | 9.929,39 | 99,9% | 29,5% |
| Local, σ = 200 | 9.932,95 | 100,0% | 17,7% |
| Adaptive, σ awal = 200 | 9.926,14 | 100,0% | 61,5% |
| Adaptive, σ awal = 400 | 9.927,85 | 100,0% | 38,3% |

Hasil ini menunjukkan tiga hal. Pertama, $$\sigma$$ yang terlalu kecil membuat pencarian terjebak. Dengan $$\sigma = 10$$, setiap percobaan berakhir di $$Q = 158$$ (10.632,46 USD), jawaban yang sama dengan gradient descent. Dari titik tersebut, melompat ke area harga berikutnya ($$Q \geq 250$$) membutuhkan langkah sejauh 92, yaitu 9,2 kali $$\sigma$$, sehingga hampir mustahil terjadi. Berbeda dengan gradient descent, jebakan ini bisa dihindari dengan memperbesar $$\sigma$$.

Kedua, $$\sigma$$ yang tetap dan besar bisa melompati area yang murah, tetapi kurang teliti ketika sudah dekat dengan titik optimum. Pada $$\sigma = 200$$, hanya 17,7% percobaan berakhir tepat di $$Q = 400$$, lebih rendah daripada $$\sigma = 100$$ (29,5%).

Ketiga, adaptive random search memadukan keduanya. Dengan $$\sigma$$ awal 200, 61,5% percobaan berakhir tepat di $$Q = 400$$, jauh di atas random search biasa (11,8%) dengan jumlah evaluasi yang sama. Namun $$\sigma$$ awal tetap berpengaruh: pada 400, persentasenya turun menjadi 38,3% karena sebagian iterasi awal terbuang untuk langkah yang terlalu lebar.

### Batasan Local dan Adaptive Random Search

Kedua varian menambah parameter baru yang harus dipilih: $$\sigma$$ pada local random search, dan $$\sigma$$ awal beserta cara pengurangannya pada adaptive random search. Pilihan yang kurang tepat bisa menghasilkan jawaban yang buruk, seperti $$\sigma = 10$$ pada contoh di atas. Selain itu, kedua varian hanya menerima nilai yang lebih baik, sehingga pencarian tidak pernah bergerak ke arah yang lebih mahal untuk keluar dari area yang kurang baik.

### Lalu Apa Gunanya?

Ada tiga pelajaran praktis. Pertama, memanfaatkan hasil sebelumnya membuat pencarian jauh lebih teliti pada jumlah evaluasi yang sama. Kedua, ukuran langkah menentukan keseimbangan antara menjelajah dan menyisir, dan dalam contoh ini ukuran langkah yang mengecil memberi hasil terbaik. Ketiga, metode ini tetap tidak memerlukan kemiringan, sehingga cocok untuk fungsi biaya yang bergerigi seperti diskon volume.

---

### Script Python

Contoh toko John pada tulisan ini dapat direproduksi dengan script Python berikut. Script menampilkan satu kali adaptive random search langkah demi langkah, membandingkan beberapa pengaturan $$\sigma$$ dengan 100.000 percobaan, lalu menggambar grafiknya. Dibutuhkan Python 3.9+ dengan `numpy` dan `matplotlib`. Script memuat pernyataan hak cipta penulis (© 2026 Galih Prakoso, MIT License) yang harus tetap disertakan pada setiap salinan atau modifikasi.

<div class="code-view" data-src="{{ '/assets/code/day-11-local-adaptive-search.py' | relative_url }}"><a href="{{ '/assets/code/day-11-local-adaptive-search.py' | relative_url }}">day-11-local-adaptive-search.py</a></div>

---

### Referensi

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 7, Sections 7.3–7.4: The Random Search Algorithm and The Adaptive Random Search Method, pp. 133–141). Springer Nature.
