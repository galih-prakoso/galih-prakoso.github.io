---
layout: post
lang: id
title: "Particle Swarm Optimization: Pencarian dengan Banyak Solusi Sekaligus"
date: 2026-12-10 12:00:00 +0300
description: "Optimasi di Teknik Industri, Hari #13: particle swarm optimization, pencarian yang menjaga banyak solusi dan saling berbagi informasi."
og_image: /assets/img/blog/optimization-day-13-id.png
permalink: /id/tulisan/2026/particle-swarm-optimization/
tags: optimasi particle-swarm metaheuristik diskon-volume teknik-industri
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


*Seri: Optimasi di Teknik Industri, Hari #13. Topik: Particle Swarm Optimization* · [Read in English]({{ '/blog/2026/particle-swarm-optimization/' | relative_url }})

Metode pada [Hari #10]({{ '/id/tulisan/2026/pencarian-acak/' | relative_url }}) sampai [Hari #12]({{ '/id/tulisan/2026/simulated-annealing/' | relative_url }}) selalu menyimpan satu solusi saja. Solusi lama dibuang begitu ada yang lebih baik. Tulisan ini membahas particle swarm optimization (PSO), yang menyimpan banyak solusi sekaligus dan membiarkan solusi-solusi tersebut saling berbagi informasi.

### Ide Pemikiran

Metode ini terinspirasi dari sekawanan burung yang mencari makanan di area yang luas, tanpa pemimpin. Setiap burung mengingat tempat terbaik yang pernah dikunjungi sendiri, dan mengetahui tempat terbaik yang ditemukan seluruh kawanan. Arah terbang setiap burung dipengaruhi tiga hal: arah terbang sebelumnya, ingatan pribadi, dan informasi dari kawanan.

Dalam PSO, setiap burung disebut partikel, yaitu satu solusi (di sini, satu nilai $$Q$$). Partikel memiliki posisi $$x$$ dan kecepatan $$v$$, serta mengingat posisi terbaik yang pernah dicapai partikel tersebut ($$p_{best}$$). Posisi terbaik seluruh kawanan disebut $$g_{best}$$. Pada setiap iterasi, semua partikel bergerak dengan aturan:

$$v \leftarrow \omega\, v + c_1 r_1 (p_{best} - x) + c_2 r_2 (g_{best} - x)$$

$$x \leftarrow x + v$$

Rumus kecepatan terdiri dari tiga suku. Suku pertama adalah inersia: $$\omega$$ menentukan seberapa banyak kecepatan sebelumnya dipertahankan. Suku kedua menarik partikel ke $$p_{best}$$ (personal cognition), dan suku ketiga menarik partikel ke $$g_{best}$$ (social cognition). Nilai $$c_1$$ dan $$c_2$$ adalah konstanta pengatur kekuatan tarikan, sedangkan $$r_1$$ dan $$r_2$$ adalah bilangan acak antara 0 dan 1. Pada iterasi pertama kecepatan bernilai nol. Partikel selalu bergerak, tetapi $$p_{best}$$ dan $$g_{best}$$ menyimpan solusi terbaik yang pernah ditemukan, sehingga tidak ada yang hilang.

Sebagai contoh hitungan, misalkan sebuah partikel berada di $$Q = 300$$ dengan $$v = 20$$, $$p_{best} = 250$$, $$g_{best} = 400$$, $$\omega = 0{,}5$$, $$c_1 = c_2 = 1{,}5$$, dan $$r_1 = r_2 = 0{,}5$$:

| Suku | Hitungan | Nilai |
| :--- | :--- | :--- |
| Inersia | 0,5 × 20 | +10,0 |
| Personal cognition | 1,5 × 0,5 × (250 − 300) | −37,5 |
| Social cognition | 1,5 × 0,5 × (400 − 300) | +75,0 |
| Kecepatan baru | | 47,5 |

Posisi baru adalah 300 + 47,5 = 347,5, dibulatkan menjadi $$Q = 348$$. Tarikan ke $$g_{best}$$ lebih kuat daripada tarikan ke $$p_{best}$$ sehingga partikel bergerak ke kanan, meskipun $$p_{best}$$ berada di kiri.

### Contoh: Kembali ke Permasalahan Toko John

Masalahnya sama dengan [Hari #12]({{ '/id/tulisan/2026/simulated-annealing/' | relative_url }}). Swarm terdiri dari 10 partikel dengan posisi awal yang diundi seragam pada $$Q = 1$$ sampai 800, sehingga titik awal tidak perlu ditentukan. Parameternya $$\omega = 0{,}5$$ dan $$c_1 = c_2 = 1{,}5$$. Swarm bergerak selama 10 iterasi, atau 100 evaluasi biaya, sama dengan budget metode sebelumnya.

Pada satu percobaan, 10 partikel awalnya tersebar dari $$Q = 69$$ sampai 641. Pada iterasi ke-2, sembilan partikel sudah berada di $$Q = 442$$ sampai 598 karena tertarik ke $$g_{best}$$. Pada iterasi ke-4 swarm sempat menyebar lagi ($$Q = 133$$ sampai 729) karena kecepatan sebelumnya masih terbawa, pada iterasi ke-7 swarm berkumpul di $$Q = 347$$ sampai 612, dan pada iterasi ke-10 enam partikel berada di $$Q = 401$$ sampai 416. Solusi terbaik yang ditemukan adalah $$Q = 400$$ dengan biaya 9.925,00 USD.

<img src="{{ '/assets/img/blog/optimization-day-13-id.svg' | relative_url }}" alt="Posisi 10 partikel pada kurva biaya bergerigi di iterasi ke-1, ke-4, dan ke-10, serta perbandingan empat metode pada budget 100 evaluasi" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Gambar 1. Kiri: posisi 10 partikel pada tiga iterasi. Kanan: persentase percobaan yang berakhir tepat di Q = 400.</em></p>

Seluruh metode dijalankan 100.000 kali dengan budget 100 evaluasi biaya. Metode pada Hari #11 dan #12 dimulai dari $$Q = 100$$, sedangkan PSO dimulai dari 10 posisi acak.

| Metode | Rata-rata biaya terbaik (USD) | Dalam 1% dari terbaik | Tepat Q = 400 |
| :--- | :--- | :--- | :--- |
| Random search (Hari #10) | 9.937,63 | 99,9% | 11,7% |
| Adaptive random search (Hari #11) | 9.926,19 | 100,0% | 61,6% |
| Simulated annealing (Hari #12) | 9.944,13 | 93,4% | 73,6% |
| PSO, 10 partikel (Hari #13) | 9.926,28 | 99,8% | 70,9% |

Dengan budget yang sama, hasil PSO setara dengan simulated annealing. Perbedaan 70,9% dan 73,6% tidak menunjukkan bahwa salah satu metode lebih baik, karena pengaturan parameter keduanya tidak dioptimalkan. Yang menonjol adalah PSO tidak memerlukan titik awal.

### Pengaruh Inertia dan Ukuran Swarm

Dua pengaturan menentukan hasil PSO. Tabel berikut memperlihatkan faktor inertia $$\omega$$ (10 partikel, $$c_1 = c_2 = 1{,}5$$) dan ukuran swarm (dengan $$\omega = 0{,}5$$, jumlah partikel × iterasi tetap 100):

| Pengaturan | Rata-rata biaya terbaik (USD) | Dalam 1% dari terbaik | Tepat Q = 400 |
| :--- | :--- | :--- | :--- |
| ω = 0,3 | 9.926,22 | 99,6% | 92,4% |
| ω = 0,5 | 9.926,31 | 99,8% | 70,9% |
| ω = 0,7 | 9.927,32 | 100,0% | 49,0% |
| ω = 0,9 | 9.929,25 | 100,0% | 35,0% |
| 5 partikel × 20 iterasi | 9.933,07 | 97,4% | 95,6% |
| 10 partikel × 10 iterasi | 9.926,25 | 99,9% | 71,0% |
| 20 partikel × 5 iterasi | 9.927,51 | 100,0% | 43,9% |

Dengan jumlah iterasi yang terbatas, $$\omega$$ yang kecil membuat swarm cepat berkumpul sehingga hasilnya lebih tepat, sedangkan $$\omega$$ yang besar membuat partikel melaju lebih lama dan belum sempat menyisir. Pada ukuran swarm terlihat trade-off antara exploration dan exploitation. Swarm kecil memiliki lebih banyak iterasi untuk menyisir (95,6% tepat), tetapi 2,6% percobaan berhenti jauh dari optimum karena partikel yang sedikit mudah berkumpul di area yang salah. Swarm besar lebih aman menjelajah (100,0% dalam 1% dari terbaik), tetapi hanya mendapat 5 iterasi sehingga jarang menyisir sampai tepat.

### Batasan PSO

PSO memiliki beberapa parameter, yaitu $$\omega$$, $$c_1$$, $$c_2$$, jumlah partikel, dan jumlah iterasi, dan hasil di atas menunjukkan bahwa semuanya berpengaruh. Seluruh partikel juga bisa berkumpul di satu area sebelum area terbaik ditemukan, dan setelah berkumpul, swarm sulit kembali menjelajah. Selain itu, contoh toko John hanya memiliki satu variabel, sehingga memeriksa seluruh 800 nilai $$Q$$ tetap lebih murah. PSO lebih relevan untuk masalah dengan banyak variabel, karena jumlah kombinasi nilai yang harus diperiksa naik sangat cepat.

### Lalu Apa Gunanya?

Ada tiga pelajaran praktis. Pertama, menjaga banyak solusi memungkinkan pencarian dimulai tanpa titik awal yang ditentukan dan menjelajah beberapa area sekaligus. Kedua, berbagi informasi lewat $$g_{best}$$ mempercepat pencarian menuju area yang menjanjikan. Ketiga, seperti pada metode sebelumnya, keseimbangan antara menjelajah dan menyisir diatur oleh parameter, sehingga pengaturannya perlu diuji pada masalah yang dihadapi.

---

### Script Python

Contoh toko John pada tulisan ini dapat direproduksi dengan script Python berikut. Script menghitung satu pembaruan kecepatan, menampilkan posisi swarm pada beberapa iterasi, membandingkan empat metode pada budget 100 evaluasi (100.000 percobaan), menguji pengaruh $$\omega$$ dan ukuran swarm, lalu menggambar grafiknya. Dibutuhkan Python 3.9+ dengan `numpy` dan `matplotlib`. Script memuat pernyataan hak cipta penulis (© 2026 Galih Prakoso, MIT License) yang harus tetap disertakan pada setiap salinan atau modifikasi.

<div class="code-view" data-src="{{ '/assets/code/day-13-particle-swarm.py' | relative_url }}"><a href="{{ '/assets/code/day-13-particle-swarm.py' | relative_url }}">day-13-particle-swarm.py</a></div>

---

### Referensi

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 9, Sections 9.1–9.2: Introduction and Description of the PSO Method, pp. 159–164). Springer Nature.
