---
layout: post
lang: id
title: "Menuruni Bukit saat Berkabut: Mengenal Gradient Descent"
date: 2026-11-29 12:00:00 +0300
description: "Optimasi di Teknik Industri, Hari #8: cara kerja gradient descent, rumusnya, dan mengapa ukuran langkah menentukan hasil."
og_image: /assets/img/blog/optimization-day-8-id.png
permalink: /id/tulisan/2026/gradient-descent/
tags: optimasi gradient-descent ukuran-langkah eoq teknik-industri
categories: seri-optimasi
giscus_comments: false
related_posts: false
---

<link rel="stylesheet" href="{{ '/assets/css/justify.css' | relative_url }}?v=16">

<script src="{{ '/assets/js/lang-switch.js' | relative_url }}?v=1" data-lang="id" defer></script>

<script src="{{ '/assets/js/img-zoom.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/post-edit.js' | relative_url }}?v=1" data-src="{{ page.path }}" defer></script>
<script src="{{ '/assets/js/series-nav.js' | relative_url }}?v=1" defer></script>
<script src="{{ '/assets/js/share-buttons.js' | relative_url }}?v=4" defer></script>
<script src="{{ '/assets/js/code-view.js' | relative_url }}?v=1" defer></script>

<script src="{{ '/assets/js/lang-nav-id.js' | relative_url }}" defer></script>
<script src="{{ '/assets/js/tag-links.js' | relative_url }}?v=1" defer></script>

*Seri: Optimasi di Teknik Industri, Hari #8. Topik: Gradient Descent* · [Read in English]({{ '/blog/2026/gradient-descent/' | relative_url }})

Pada [Hari #5]({{ '/id/tulisan/2026/satu-puncak-vs-banyak-puncak/' | relative_url }}) dan [Hari #6]({{ '/id/tulisan/2026/convex-vs-non-convex/' | relative_url }}), metode gradien beberapa kali disebut karena bisa terjebak di optimum lokal. Kali ini cara kerja metode tersebut dibahas, yaitu **gradient descent**, mulai dari analogi hingga rumus dan contoh angkanya.

### Menuruni Bukit saat Berkabut

Jika berada di sebuah bukit besar dengan kabut tebal yang menutupi sekeliling, jarak pandang hanya beberapa meter ke depan. Tujuannya adalah turun ke dasar bukit. Hal sederhana yang bisa dilakukan adalah memilih arah yang menurun paling curam, melangkah ke arah tersebut, lalu mengulanginya dari posisi yang baru. Cuevas dkk. memperkenalkan gradient descent dengan analogi ini. Metode tersebut tidak perlu melihat seluruh bukit, cukup mengetahui kemiringan di tempat berdiri.

### Rumus

Mulai dari titik awal $$x_0$$, setiap langkah menghitung titik berikutnya dengan rumus:

$$x_{n+1} = x_n - \alpha \times \nabla f(x_n)$$

Di sini $$\nabla f(x_n)$$ adalah **gradient**, yaitu kemiringan fungsi pada titik saat ini (pada satu variabel, nilainya sama dengan turunan). Tanda minus membuat langkah bergerak berlawanan dengan arah kemiringan naik. Jika kurva naik ke kanan, $$x$$ berkurang. Jika kurva turun ke kanan, $$x$$ bertambah. Besaran $$\alpha$$ adalah **ukuran langkah**, dan setiap langkah disebut **iterasi**.

### Contoh: Jumlah Pesanan Toko John

Contoh ini memakai biaya persediaan toko John pada [Hari #2]({{ '/id/tulisan/2026/masalah-john-model-eoq/' | relative_url }}): $$TC(Q) = \frac{D}{Q}S + \frac{Q}{2}H$$ dengan $$D = 1.000$$, $$S = 50$$, dan $$H = 4$$. Kemiringannya adalah $$TC'(Q) = -\frac{DS}{Q^2} + \frac{H}{2}$$. Pencarian dimulai dari $$Q = 300$$ dengan $$\alpha = 40$$:

| Langkah | Q | Kemiringan | Total biaya |
| ---: | ---: | ---: | ---: |
| 0 | 300,00 | +1,4444 | 766,67 |
| 1 | 242,22 | +1,1478 | 690,87 |
| 2 | 196,31 | +0,7026 | 647,32 |
| 3 | 168,21 | +0,2328 | 633,67 |
| 4 | 158,89 | +0,0196 | 632,46 |
| 5 | 158,11 | −0,0001 | 632,46 |

<img src="{{ '/assets/img/blog/optimization-day-8-id.svg' | relative_url }}" alt="Langkah gradient descent menuruni kurva biaya EOQ dan pengaruh ukuran langkah" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Gambar 1. Kiri: langkah menuruni kurva biaya. Kanan: pengaruh ukuran langkah (α).</em></p>

Langkah-langkahnya makin pendek karena kemiringan makin landai saat mendekati dasar. Hasilnya mendekati $$Q^* = \sqrt{2DS/H} = 158{,}11$$, yaitu jawaban tepat dari rumus EOQ.

### Ukuran Langkah (α) Menentukan Hasil

Jika langkah terlalu kecil, metode menjadi sangat lambat. Jika terlalu besar, langkah bisa melompati dasar dan mendarat di sisi seberang. Hal yang sama terjadi pada contoh ini:

| α | Hasil | Keterangan |
| ---: | :--- | :--- |
| 5 | 124 langkah | Sampai di dasar, tetapi lambat |
| 40 | 7 langkah | Pas |
| 90 | Tidak berhenti | Melompat bolak-balik antara Q ≈ 132 dan Q ≈ 210 |

Karena itu ukuran langkah sering disesuaikan selama proses berjalan.

### Kapan Harus Berhenti?

Ada dua kriteria umum. Pertama, berhenti ketika kemiringan sudah sangat kecil (praktis nol), atau ketika perubahan solusi sudah sangat kecil. Kedua, tetapkan batas jumlah iterasi sebagai pengaman. Jika rumus kemiringan sulit diperoleh, kemiringan bisa dihitung dari dua titik yang berdekatan. Pada contoh ini hasilnya Q = 158,110 setelah 5 langkah, hampir sama dengan hasil memakai rumus (158,114).

### Keterbatasan Gradient Descent

Gradient descent hanya mengetahui kemiringan di sekitarnya. Pada masalah convex ([Hari #6]({{ '/id/tulisan/2026/convex-vs-non-convex/' | relative_url }})), metode ini pasti sampai ke dasar yang sama dari titik awal mana pun. Pada masalah multimodal ([Hari #5]({{ '/id/tulisan/2026/satu-puncak-vs-banyak-puncak/' | relative_url }})), metode ini berhenti di lekukan yang terdekat dari titik awalnya. Metode ini juga membutuhkan kurva yang mulus. Pada EOQ dengan diskon volume yang kurvanya bergerigi, kemiringan tidak terdefinisi di titik lompatan. Hari #9 akan membahas situasi ketika metode klasik seperti ini gagal.

### Lalu Apa Gunanya?

Ada tiga pelajaran praktis. Pertama, gradient descent hanya membutuhkan titik awal dan kemiringan, sehingga mudah diterapkan. Kedua, ukuran langkah perlu diuji agar tidak terlalu lambat dan tidak terlalu besar sehingga titik terus melompat bolak-balik melewati titik minimum. Ketiga, periksa dulu jenis masalahnya: pada masalah convex hasilnya bisa dipercaya, sedangkan pada masalah lain sebaiknya jalankan dari beberapa titik awal.

---

### Script Python

Contoh toko John pada tulisan ini dapat direproduksi dengan script Python berikut. Script mencetak tabel langkah, membandingkan beberapa ukuran langkah, menghitung kemiringan secara numerik, lalu menggambar grafiknya. Dibutuhkan Python 3.9+ dengan `numpy` dan `matplotlib`. Script memuat pernyataan hak cipta penulis (© 2026 Galih Prakoso, MIT License) yang harus tetap disertakan pada setiap salinan atau modifikasi.

<div class="code-view" data-src="{{ '/assets/code/day-8-gradient-descent.py' | relative_url }}"><a href="{{ '/assets/code/day-8-gradient-descent.py' | relative_url }}">day-8-gradient-descent.py</a></div>

---

### Referensi

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 1, Section 1.3: Introduction to Solution Methods "the Gradient Descent", pp. 7–9; Chapter 2, Section 2.3: The Stopping Criterion, p. 24). Springer Nature.
