---
layout: post
lang: id
title: "Simulated Annealing: Pencarian dengan Penerimaan Solusi yang Lebih Buruk"
date: 2026-12-08 12:00:00 +0300
description: "Optimasi di Teknik Industri, Hari #12: simulated annealing, pencarian acak yang kadang menerima solusi yang lebih buruk agar bisa keluar dari jebakan."
og_image: /assets/img/blog/optimization-day-12-id.png
permalink: /id/tulisan/2026/simulated-annealing/
tags: optimasi simulated-annealing metaheuristik diskon-volume teknik-industri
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

*Seri: Optimasi di Teknik Industri, Hari #12. Topik: Simulated Annealing* · [Read in English]({{ '/blog/2026/accepting-worse-moves/' | relative_url }})

[Hari #11]({{ '/id/tulisan/2026/local-adaptive-random-search/' | relative_url }}) menunjukkan bahwa pencarian acak yang hanya menerima nilai lebih baik bisa terjebak jika ukuran langkah terlalu kecil. Tulisan ini membahas simulated annealing, yang menambahkan satu aturan: solusi yang lebih buruk kadang tetap diterima.

### Ide Pemikiran

Sebagai contoh, sebuah kelereng diletakkan di atas nampan yang permukaannya bergelombang. Jika nampan diam, kelereng tetap berada di lembah terdekat, walaupun ada lembah lain yang lebih dalam. Jika nampan diguncangkan kuat di awal, kelereng bisa melompati bukit di antara lembah. Guncangan kemudian dikurangi sedikit demi sedikit sampai kelereng menetap, dan peluangnya besar berhenti di lembah yang dalam.

Metode ini terinspirasi dari proses annealing pada metalurgi, yaitu logam yang dipanaskan lalu didinginkan perlahan. Nilai yang berperan sebagai panas disebut temperatur ($$T$$). Aturannya sebagai berikut: nilai baru diundi di sekitar nilai saat ini. Jika biayanya lebih murah, nilai baru langsung diterima. Jika solusi baru lebih buruk, yaitu biayanya lebih tinggi sebesar $$\Delta$$, nilai baru tetap diterima dengan peluang:

$$P = e^{-\Delta / T}$$

Pada temperatur tinggi peluang ini besar, sehingga pencarian berani melewati area dengan solusi yang lebih buruk. Seiring temperatur diturunkan, peluang mengecil dan pencarian semakin mirip dengan metode yang hanya menerima nilai lebih baik. Temperatur diturunkan secara bertahap: pada setiap iterasi, nilainya dikalikan faktor $$\alpha$$ yang lebih kecil dari 1. Nilai terbaik yang sudah pernah ditemukan disimpan terpisah. Cuevas dkk. mencatat bahwa metode ini mirip dengan adaptive random search, tetapi memakai persamaan yang diambil dari proses fisika.

Sebagai gambaran, pada contoh toko John berikut, berpindah dari $$Q = 158$$ ke $$Q = 249$$ menaikkan biaya sebesar 66,35 USD:

| Temperatur T | Peluang menerima langkah tersebut |
| :--- | :--- |
| 300 | 80,2% |
| 100 | 51,5% |
| 30 | 11,0% |
| 10 | 0,1% |
| 3 | 0,0% |

### Contoh: Kembali ke Permasalahan Toko John

Masalahnya sama dengan [Hari #11]({{ '/id/tulisan/2026/local-adaptive-random-search/' | relative_url }}), dengan titik awal $$Q = 100$$ dan 100 iterasi. Ukuran langkah awal sengaja kecil ($$\sigma = 50$$), yaitu pengaturan yang membuat metode tanpa temperatur hampir selalu terjebak. Temperatur awal 300 USD diturunkan secara geometris menjadi 1 USD. Ukuran langkah memakai jadwal yang sama dengan adaptive random search, agar perbedaannya hanya pada aturan penerimaan. Buku rujukan memakai temperatur sekaligus sebagai ukuran langkah, sedangkan di sini keduanya dipisahkan.

Pada satu percobaan, iterasi ke-5 melompat ke $$Q = 251$$ (10.201,20 USD), melewati lompatan harga pertama. Kemudian nilai saat ini bergerak naik melewati segmen tengah dengan menerima langkah yang lebih mahal: $$Q = 261$$, 268, 311, 332, 335, hingga $$Q = 397$$ dengan biaya 10.419,94 USD. Iterasi ke-29 menyeberang ke $$Q = 412$$ (9.945,36 USD), dan $$Q = 400$$ tercapai pada iterasi ke-70 dengan biaya 9.925,00 USD. Dari 39 langkah yang diterima, 22 di antaranya lebih mahal daripada nilai saat itu.

Percobaan ini termasuk yang berhasil. Seperti terlihat pada tabel berikut, hanya sekitar 23% percobaan dengan pengaturan ini yang berakhir tepat di $$Q = 400$$.

<img src="{{ '/assets/img/blog/optimization-day-12-id.svg' | relative_url }}" alt="Lintasan satu kali simulated annealing pada kurva biaya bergerigi, dan perbandingan dengan metode yang hanya menerima nilai lebih baik" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Gambar 1. Kiri: lintasan satu percobaan yang berhasil. Kanan: persentase percobaan yang berakhir dalam 1% dari biaya terbaik.</em></p>

### Kapan Simulated Annealing Membantu?

Setiap pengaturan dijalankan 100.000 kali dengan 100 iterasi, dimulai dari $$Q = 100$$. Kolom "Hanya terima yang lebih baik" adalah adaptive random search dari [Hari #11]({{ '/id/tulisan/2026/local-adaptive-random-search/' | relative_url }}), dan simulated annealing memakai temperatur awal 300.

| Ukuran langkah awal | Metode | Rata-rata biaya terbaik (USD) | Dalam 1% dari terbaik | Tepat Q = 400 |
| :--- | :--- | :--- | :--- | :--- |
| 50 | Hanya terima yang lebih baik | 10.456,38 | 0,6% | 0,6% |
| 50 | Simulated annealing | 10.197,65 | 25,4% | 23,1% |
| 100 | Hanya terima yang lebih baik | 9.988,24 | 77,5% | 64,7% |
| 100 | Simulated annealing | 9.944,85 | 93,1% | 73,3% |
| 200 | Hanya terima yang lebih baik | 9.926,14 | 100,0% | 61,5% |
| 200 | Simulated annealing | 9.926,28 | 100,0% | 59,6% |

Hasilnya menunjukkan bahwa manfaat simulated annealing bergantung pada ukuran langkah. Jika langkah terlalu kecil ($$\sigma = 50$$), metode yang hanya menerima nilai lebih baik hampir selalu terjebak, sedangkan simulated annealing berhasil keluar pada 25,4% percobaan. Pada $$\sigma = 100$$, persentase percobaan yang berakhir dalam 1% dari biaya terbaik naik dari 77,5% menjadi 93,1%.

Jika langkah sudah cukup besar ($$\sigma = 200$$), keduanya hampir sama, bahkan simulated annealing sedikit lebih rendah pada hasil yang tepat (59,6% dibanding 61,5%) karena beberapa iterasi dipakai untuk menerima langkah yang lebih mahal. Simulated annealing tidak menggantikan pemilihan ukuran langkah yang baik, tetapi mengurangi akibat dari ukuran langkah yang kurang tepat.

### Batasan Simulated Annealing

Metode ini menambah parameter: temperatur awal, laju penurunan, dan temperatur akhir. Temperatur harus sesuai dengan skala biaya. Pada contoh ini selisih biaya antar langkah berkisar puluhan hingga ratusan USD, sehingga temperatur awal 300 masuk akal, sedangkan temperatur awal 1 akan sama dengan menolak hampir semua langkah yang lebih mahal. Temperatur yang terlalu tinggi membuat pencarian berkelana tanpa arah. Selain itu, pada masalah dengan satu variabel seperti ini, memeriksa seluruh 800 nilai $$Q$$ tetap lebih murah daripada 100 iterasi yang dijalankan berulang kali.

### Lalu Apa Gunanya?

Ada tiga pelajaran praktis. Pertama, menerima solusi yang lebih buruk secara terkendali memungkinkan pencarian keluar dari jebakan yang tidak bisa dilewati metode yang hanya menurun. Kedua, temperatur yang diturunkan perlahan memberi peralihan dari menjelajah ke menyisir, seperti pada adaptive random search. Ketiga, metode ini tetap tidak memerlukan kemiringan, sehingga cocok untuk fungsi biaya yang bergerigi, tetapi pengaturan parameternya perlu diuji pada masalah yang dihadapi.

---

### Script Python

Contoh toko John pada tulisan ini dapat direproduksi dengan script Python berikut. Script menghitung peluang penerimaan, menampilkan satu percobaan langkah demi langkah, membandingkan metode yang hanya menerima nilai lebih baik dengan simulated annealing pada 100.000 percobaan, lalu menggambar grafiknya. Dibutuhkan Python 3.9+ dengan `numpy` dan `matplotlib`. Script memuat pernyataan hak cipta penulis (© 2026 Galih Prakoso, MIT License) yang harus tetap disertakan pada setiap salinan atau modifikasi.

<div class="code-view" data-src="{{ '/assets/code/day-12-simulated-annealing.py' | relative_url }}"><a href="{{ '/assets/code/day-12-simulated-annealing.py' | relative_url }}">day-12-simulated-annealing.py</a></div>

---

### Referensi

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 8, Sections 8.1–8.2: Introduction and Description of the Simulated Annealing Method, pp. 153–155). Springer Nature.
