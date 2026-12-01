---
layout: post
lang: id
title: "Ketika Gradient Descent Tidak Bisa Diandalkan: Saat Metode Klasik Gagal"
date: 2026-12-01 12:00:00 +0300
description: "Optimasi di Teknik Industri, Hari #9: mengapa metode berbasis kemiringan bisa gagal pada diskon volume, dan apa yang bisa dilakukan."
og_image: /assets/img/blog/optimization-day-9-id.png
permalink: /id/tulisan/2026/metode-klasik-gagal/
tags: optimasi metode-klasik diskon-volume diskontinu eoq teknik-industri
categories: seri-optimasi
giscus_comments: false
related_posts: false
---

<link rel="stylesheet" href="{{ '/assets/css/justify.css' | relative_url }}?v=17">

<script src="{{ '/assets/js/lang-switch.js' | relative_url }}?v=1" data-lang="id" defer></script>

<script src="{{ '/assets/js/img-zoom.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/post-edit.js' | relative_url }}?v=1" data-src="{{ page.path }}" defer></script>
<script src="{{ '/assets/js/series-nav.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/share-buttons.js' | relative_url }}?v=4" defer></script>
<script src="{{ '/assets/js/code-view.js' | relative_url }}?v=1" defer></script>

<script src="{{ '/assets/js/lang-nav-id.js' | relative_url }}" defer></script>
<script src="{{ '/assets/js/tag-links.js' | relative_url }}?v=1" defer></script>

*Seri: Optimasi di Teknik Industri, Hari #9. Topik: Ketika Metode Klasik Gagal* · [Read in English]({{ '/blog/2026/classical-methods-fail/' | relative_url }})

[Hari #8]({{ '/id/tulisan/2026/gradient-descent/' | relative_url }}) menunjukkan bahwa gradient descent hanya perlu mengetahui kemiringan di tempat berdiri. Tulisan ini membahas situasi ketika kemiringan tersebut tidak lagi bisa diandalkan.

### Jalan Menurun yang Berakhir di Tebing

Pada kurva yang mulus, kemiringan selalu menunjukkan arah yang benar. Tetapi andaikan jalan menurun itu tiba-tiba berubah menjadi tebing atau tangga. Kemiringan di tepi tangga tidak terdefinisi, dan kemiringan di bagian yang datar tidak memberi tahu bahwa ada lantai yang jauh lebih rendah di ujung sana. Metode yang hanya melihat kemiringan akan menganggap dasar terdekat sebagai tujuan.

Cuevas dkk. menunjukkan kasus ini pada masalah John yang diberi diskon volume dari pemasok. Metode derivatif nol dan gradient descent sama-sama bergantung pada kemiringan, sehingga keduanya bermasalah ketika fungsi tujuan tidak mulus.

### Contoh: Toko John dengan Diskon Volume

Biaya persediaan pada [Hari #8]({{ '/id/tulisan/2026/gradient-descent/' | relative_url }}) ($$D = 1.000$$, $$S = 50$$, $$H = 4$$) sekarang ditambah biaya pembelian barang. Pemasok memberi harga 10 USD per unit untuk pesanan di bawah 250, 9,5 USD untuk pesanan 250 sampai 399, dan 9 USD untuk pesanan 400 atau lebih:

$$TC(Q) = \frac{D}{Q}S + \frac{Q}{2}H + D \times harga(Q)$$

Setiap kali harga turun, biaya total ikut turun secara mendadak. Kurvanya menjadi bergerigi, dengan lompatan pada $$Q = 250$$ dan $$Q = 400$$.

<img src="{{ '/assets/img/blog/optimization-day-9-id.svg' | relative_url }}" alt="Kurva biaya persediaan dengan diskon volume yang bergerigi, jawaban metode klasik, dan jawaban terbaik" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Gambar 1. Kiri: kurva biaya dengan lompatan harga. Kanan: perbandingan jawaban.</em></p>

### Hasilnya

Gradient descent dijalankan dari lima titik awal berbeda (100, 200, 300, 500, 700). Semuanya berakhir di $$Q = 158{,}11$$, yaitu jawaban EOQ tanpa diskon. Tidak ada pesan kesalahan. Metode ini menyusuri bagian kurva yang mulus dan berhenti di dasar lekukan terdekat, tanpa mengetahui bahwa ada pilihan yang jauh lebih murah di seberang lompatan.

| Pilihan Q | Total biaya (USD) |
| ---: | ---: |
| 158 (jawaban metode klasik) | 10.632,46 |
| 250 | 10.200,00 |
| 400 (terbaik) | 9.925,00 |

Memesan 158 unit berarti biaya 7,1% lebih mahal daripada memesan 400 unit. Jawaban terbaik juga berada tepat di titik lompatan, yaitu tempat yang paling sulit dihitung oleh metode berbasis kemiringan. Cuevas dkk. mencatat pola yang sama pada contoh mereka: jika kemiringan dihitung tepat di lompatan, nilainya sangat besar dan dapat melempar solusi jauh keluar dari rentang yang diizinkan.

### Penyebab Lain: Kemiringan Nol yang Bukan Dasar

Masalah kedua tidak memerlukan lompatan. Pada $$f(x) = x^3$$, kemiringan di $$x = 0$$ bernilai nol, tetapi titik itu bukan titik minimum maupun titik maksimum, karena nilai fungsi turun di sebelah kiri dan naik di sebelah kanan. Pada dua variabel, bentuk seperti ini disebut **saddle point** (titik pelana): menurun pada satu arah dan menaik pada arah lain. Kemiringan nol saja belum cukup untuk menyatakan bahwa sebuah titik adalah dasar.

### Apa yang Bisa Dilakukan?

Cara paling sederhana adalah mengevaluasi biaya pada banyak kandidat Q, lalu memilih yang terendah, tanpa menghitung kemiringan sama sekali. Pada contoh ini, memeriksa seluruh Q dari 1 sampai 800 langsung menemukan Q = 400. Cara ini mudah untuk satu variabel, tetapi menjadi sangat mahal ketika variabel bertambah banyak. Karena itu dikembangkan metode pencarian yang tidak memakai kemiringan, dimulai dari yang paling sederhana, yaitu pencarian acak, hingga metode metaheuristik pada hari-hari berikutnya.

### Lalu Apa Gunanya?

Ada tiga pelajaran praktis. Pertama, periksa apakah fungsi tujuan mulus. Diskon volume, tarif bertingkat, dan data berupa tabel hampir selalu membuatnya bergerigi. Kedua, jawaban yang berhenti secara stabil belum tentu terbaik. Bandingkan dengan beberapa kandidat lain, terutama di titik-titik lompatan. Ketiga, kemiringan nol adalah syarat, bukan bukti bahwa titik tersebut dasar.

---

### Script Python

Contoh toko John pada tulisan ini dapat direproduksi dengan script Python berikut. Script menampilkan kemiringan di sekitar lompatan, menjalankan gradient descent dari beberapa titik awal, memeriksa semua kandidat Q, lalu menggambar grafiknya. Dibutuhkan Python 3.9+ dengan `numpy` dan `matplotlib`. Script memuat pernyataan hak cipta penulis (© 2026 Galih Prakoso, MIT License) yang harus tetap disertakan pada setiap salinan atau modifikasi.

<div class="code-view" data-src="{{ '/assets/code/day-9-classical-fails.py' | relative_url }}"><a href="{{ '/assets/code/day-9-classical-fails.py' | relative_url }}">day-9-classical-fails.py</a></div>

---

### Referensi

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 2, Section 2.1: The Zero-Derivative Method, pp. 21–22; Section 2.6: When the Gradient Descent Method Does not Work, pp. 30–34). Springer Nature.
