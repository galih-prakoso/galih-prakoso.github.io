---
layout: post
lang: id
title: "Mencari Solusi Tanpa Kemiringan: Pencarian Acak (Random Search)"
date: 2026-12-04 12:00:00 +0300
description: "Optimasi di Teknik Industri, Hari #10: pencarian acak, metode paling sederhana yang tidak memerlukan kemiringan, beserta kelebihan dan batasannya."
og_image: /assets/img/blog/optimization-day-10-id.png
permalink: /id/tulisan/2026/pencarian-acak/
tags: optimasi random-search pencarian-acak diskon-volume eoq teknik-industri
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

*Seri: Optimasi di Teknik Industri, Hari #10. Topik: Pencarian Acak (Random Search)* · [Read in English]({{ '/blog/2026/random-search/' | relative_url }})

[Hari #9]({{ '/id/tulisan/2026/metode-klasik-gagal/' | relative_url }}) menunjukkan bahwa gradient descent berhenti di jawaban yang salah ketika kurva biaya bergerigi. Tulisan ini membahas metode paling sederhana yang tidak memerlukan kemiringan sama sekali: pencarian acak.

### Ide Pemikiran

Sebagai contoh, untuk menemukan warung makan yang paling murah di sebuah kota, seseorang bisa mencoba beberapa warung yang dipilih secara acak, lalu mengingat harga terendah yang pernah ditemui. Tidak diperlukan peta atau petunjuk arah. Semakin banyak warung yang dicoba, semakin besar peluang menemukan yang murah.

Pencarian acak bekerja dengan cara yang sama. Langkahnya ada tiga: menentukan rentang nilai yang boleh dipilih, menetapkan jumlah percobaan (iterasi), lalu mengulang undian nilai, menghitung biaya, dan menyimpan nilai terbaik yang sudah ditemukan. Karena hanya membutuhkan nilai fungsi tujuan, metode ini tidak peduli apakah kurvanya mulus atau bergerigi. Cuevas dkk. memperkenalkannya sebagai metode pertama untuk masalah diskon volume, sekaligus dasar bagi metode yang lebih canggih.

### Contoh: Kembali ke Permasalahan Toko John

Masalahnya sama dengan [Hari #9]({{ '/id/tulisan/2026/metode-klasik-gagal/' | relative_url }}): $$D = 1.000$$, $$S = 50$$, $$H = 4$$, dengan harga 10 USD per unit untuk pesanan di bawah 250, 9,5 USD untuk 250 sampai 399, dan 9 USD untuk 400 atau lebih. Jumlah pesanan $$Q$$ berupa bilangan bulat dari 1 sampai 800.

Pada satu kali percobaan dengan 50 undian, nilai terbaik berubah enam kali: dari $$Q = 671$$ (biaya 10.416,52 USD) pada undian pertama, lalu $$Q = 332$$, 268, 481, dan 447, hingga $$Q = 409$$ pada undian ke-44 dengan biaya 9.940,25 USD. Hasil ini hanya 0,15% di atas jawaban terbaik ($$Q = 400$$, 9.925 USD), dan sekitar 6,5% lebih murah daripada jawaban gradient descent ($$Q = 158$$, 10.632,46 USD). Tidak ada satu pun langkah yang memakai kemiringan.

Biaya terbaik yang tersimpan hanya bisa turun atau tetap, tidak pernah naik. Hasil undian yang lebih buruk langsung diabaikan, sedangkan undian yang lebih baik menggantikan nilai yang tersimpan. Karena itu, hasil akhir tidak pernah lebih buruk daripada undian pertama, dan semakin banyak undian, semakin kecil peluang melewatkan area yang murah.

<img src="{{ '/assets/img/blog/optimization-day-10-id.svg' | relative_url }}" alt="Satu kali pencarian acak pada kurva biaya yang bergerigi, dan peluang keberhasilan menurut jumlah undian" style="max-width: 100%; height: auto; display: block; margin: 1rem auto 0.25rem;">
<p style="text-align: center;"><em>Gambar 1. Kiri: 50 undian acak pada kurva biaya. Kanan: seberapa sering hasilnya dekat dengan nilai terbaik.</em></p>

### Seberapa Andal?

Satu kali percobaan bisa beruntung atau sial, sehingga pencarian dengan jumlah undian yang sama diulang 100.000 kali.

| Jumlah undian | Rata-rata biaya terbaik (USD) | Hasil dalam 1% dari terbaik | Tepat Q = 400 |
| :--- | :--- | :--- | :--- |
| 10 | 10.044,25 | 53,3% | 1,3% |
| 25 | 9.977,23 | 84,6% | 3,1% |
| 50 | 9.950,96 | 97,6% | 6,1% |
| 100 | 9.937,67 | 99,9% | 11,8% |
| 200 | 9.930,94 | 100,0% | 22,0% |
| 400 | 9.927,59 | 100,0% | 39,7% |

Penjelasannya sederhana. Dari 800 nilai Q, ada 58 nilai (Q = 400 sampai 457) yang memiliki biaya dalam 1% dari yang terbaik, sehingga satu undian punya peluang 7,25% untuk berhenti di area tersebut. Dengan 50 undian, peluang paling sedikit satu undian berhenti pada area di sekitar titik optimum sudah sekitar 98%. Sebaliknya, mendapat tepat Q = 400 hanya punya peluang 1 dari 800 per undian, sehingga baru sekitar 40% pada 400 undian.

Pencarian acak cepat memberi jawaban yang cukup baik, tetapi tidak menjamin jawaban yang tepat. Dalam percobaan ini, bahkan 10 undian hampir selalu mengalahkan Q = 158 dari gradient descent.

### Batasannya

Ada dua batasan. Pertama, setiap undian bersifat independen: hasil undian sebelumnya tidak dipakai untuk memilih undian berikutnya. Setiap nilai dalam rentang memiliki peluang yang sama untuk terpilih, sehingga pencarian tetap menyebar ke seluruh rentang, termasuk area yang sudah jelas mahal.

Kedua, ruang pencarian membesar dengan sangat cepat ketika variabel bertambah. Satu variabel dengan 800 pilihan hanya memiliki 800 kombinasi. Dua variabel menghasilkan 640.000 kombinasi, tiga variabel 512 juta, dan lima variabel sekitar 3,3 × 10<sup>14</sup>. Pada contoh toko John, memeriksa seluruh 800 nilai Q sebenarnya lebih murah daripada 400 undian. Pencarian acak baru benar-benar berguna ketika ruang pencarian terlalu besar untuk diperiksa seluruhnya. Cuevas dkk. juga menyebut varian seperti local random search dan adaptive random search yang memanfaatkan informasi dari iterasi sebelumnya, dan akan dibahas pada tulisan berikutnya.

### Lalu Apa Gunanya?

Ada tiga pelajaran praktis. Pertama, pencarian acak cocok sebagai pembanding awal: jika metode yang lebih rumit tidak bisa mengalahkan undian acak, ada yang perlu diperiksa. Kedua, metode ini tidak terganggu oleh fungsi biaya yang bergerigi, bertingkat, atau berupa tabel, karena hanya memerlukan nilai biaya. Ketiga, jumlah undian menentukan kualitas hasil, sehingga perlu ditetapkan sesuai batas waktu dan sumber daya komputasi yang tersedia.

---

### Script Python

Contoh toko John pada tulisan ini dapat direproduksi dengan script Python berikut. Script menampilkan satu kali pencarian langkah demi langkah, mengulang pencarian 100.000 kali untuk berbagai jumlah undian, menghitung ukuran ruang pencarian, lalu menggambar grafiknya. Dibutuhkan Python 3.9+ dengan `numpy` dan `matplotlib`. Script memuat pernyataan hak cipta penulis (© 2026 Galih Prakoso, MIT License) yang harus tetap disertakan pada setiap salinan atau modifikasi.

<div class="code-view" data-src="{{ '/assets/code/day-10-random-search.py' | relative_url }}"><a href="{{ '/assets/code/day-10-random-search.py' | relative_url }}">day-10-random-search.py</a></div>

---

### Referensi

Cuevas, E., Rosas Caro, J. C., Alejo Reyes, A., González Ayala, P., & Rodriguez, A. (2025). *Optimization in Industrial Engineering: From Classical Methods to Modern Metaheuristics with MATLAB Applications* (Chapter 2, Section 2.7: The Random Search Algorithm, pp. 35–37). Springer Nature.
