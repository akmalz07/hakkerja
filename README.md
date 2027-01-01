# Pembantu hak pekerja

Soal jawab undang-undang pekerjaan Malaysia dalam **Bahasa Melayu dan Inggeris**, untuk **pekerja swasta** (Semenanjung dan Labuan, Sabah, Sarawak) dan **penjawat awam**. Setiap jawapan datang dengan petikan sebiji daripada teks rasmi. Ini maklumat umum, bukan nasihat guaman, dan bukan laman Kerajaan.

## Cara ia berfungsi

1. `data/korpus.json`: 139 petikan daripada 13 sumber rasmi (Akta Kerja 1955, Ordinan Buruh Sabah dan Sarawak, P.U. (A) 395/1993, pekeliling JPA dan lain-lain), lengkap dengan pautan dan tarikh teks.
2. `data/jawapan.json`: 43 topik, setiap satu dengan jawapan berasingan untuk empat kumpulan pekerja. Petikan dipotong terus daripada korpus oleh skrip.
   `data/inggeris.json` ialah terjemahannya, dibina oleh `skrip/bina_inggeris.py` yang gagal jika ada teks atau nombor tertinggal. Petikan kekal dalam bahasa asal.
3. `js/carian.js`: carian BM25 dengan indeks BM dan Inggeris berasingan, dipilih ikut bahasa soalan, dengan kamus bahasa pasar dan pemotong imbuhan. Kalau tidak pasti, ia menunjukkan tiga topik yang hampir.
4. `js/ai.js`: Claude menjawab situasi khusus dengan hanya membaca petikan yang dijumpai. Petikan yang tidak sepadan dengan korpus dibuang, jawapan tanpa satu pun petikan sah ditahan, dan nombor yang tiada dalam sumber ditandakan.

## Ketepatan carian

Larian pertama, enjin dibekukan dahulu, 85 soalan yang ditulis orang lain (67 FAQ JPA, 18 FAQ firma guaman):

| Kaedah | Topik betul di tempat pertama | Dalam tiga teratas |
|---|---|---|
| BM25 | 69 / 85 (81%) | 76 / 85 (89%) |
| Gabungan (RRF) | 60 / 85 (71%) | 71 / 85 (84%) |
| multilingual-e5-small | 49 / 85 (58%) | 63 / 85 (74%) |

Bagi 36 soalan di luar liputan, enjin mengaku tidak pasti untuk 35. Ia juga tidak pasti untuk 54 daripada 85 soalan dalam liputan.

Bahasa Inggeris, larian pertama, 46 soalan daripada lima laman (semuanya sektor swasta): 33 / 46 (72%) di tempat pertama, 39 / 46 (85%) dalam tiga teratas. Bagi 18 soalan di luar liputan, enjin mengaku tidak pasti untuk 11 sahaja. Tiada soalan Inggeris bebas daripada penjawat awam ditemui.

Had: label oleh seorang penilai (Claude), belum disemak peguam. Selepas enjin dibaiki skornya 105 / 119 (BM) dan 42 / 46 (Inggeris), tetapi itu bukan lagi ujian bebas. **Ketepatan jawapan yang ditulis AI belum diukur.** Teks soalan pihak ketiga tidak disimpan di sini; `ujian/label_bebas.json` menyimpan nombor soalan, label dan keputusan sahaja.

## Jalankan

```
npm start   # http://localhost:8000
npm test    # semak petikan, penyemak AI, carian dan angka ketepatan
```

Tiada langkah binaan dan tiada pelayan. Butang AI memerlukan kunci API Claude pengguna sendiri, yang hanya disimpan dalam tab.
