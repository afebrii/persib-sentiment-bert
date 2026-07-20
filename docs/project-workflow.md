# Tahapan Pengerjaan Project Pengumpulan & Preprocessing Data Opini Persib Bandung

Dokumen ini menjelaskan alur pengerjaan project mulai dari pengumpulan data percakapan publik di platform X (Twitter) mengenai performa Persib Bandung, seleksi data relevan, hingga preprocessing teks agar siap digunakan untuk analisis lanjutan.

---

# Tahap Pengerjaan Modul

Proses pengerjaan dipisahkan menjadi beberapa modul Python di dalam folder `src/` agar lebih mudah dikembangkan, diuji, dan dipelihara.

Struktur folder `src/`:

```
src/
├── 01_scraping.py
├── 02_seleksi_data.py
├── 03_preprocessing.py
├── generate_wordcloud.py
└── utils.py
```

---

## 1. Pengumpulan Data (01_scraping.py)

### Tujuan
Mengumpulkan data percakapan publik dari platform X (Twitter) menggunakan teknik web scraping berdasarkan kata kunci yang telah ditentukan.

### Input
- Keyword pencarian (25 kueri)
- Rentang waktu (multi-periode: Agustus 2024 s.d. Mei 2025)
- Jumlah tweet (limit 500 per kueri per periode)

### Proses
- Menghubungkan scraper ke platform X menggunakan `twitter_auth_token` dari file `.env`.
- Mengambil tweet sesuai kata kunci dan periode menggunakan `tweet-harvest` via Node.js.
- Menyimpan hasil scraping mentah per kueri di folder `tweets-data/`.

### Output
```
data/raw/tweets-data/*.csv
```

---

## 2. Seleksi Data (02_seleksi_data.py)

### Tujuan
Menggabungkan hasil scraping, melakukan pembersihan data duplikat dan nilai kosong, serta menyaring tweet yang relevan dengan kompetisi Liga 1 (membuang promosi/iklan, kompetisi AFC, taruhan/betting, dll.).

### Input
```
data/raw/tweets-data/*.csv
```

### Proses
- Membaca dan menggabungkan seluruh file CSV di folder `tweets-data/`.
- Menghapus tweet duplikat berdasarkan teks asli.
- Menyaring relevansi tweet berdasarkan kata kunci inklusi/eksklusi kebisingan (noise).
- Memisahkan data terpilih dan mencatat alasan data yang terbuang.
- Menyimpan ringkasan statistik proses seleksi.

### Output
```
data/raw/tweets_selected.csv    # Tweet hasil seleksi
data/raw/tweets_removed.csv     # Tweet yang dibuang beserta alasannya
data/raw/selection_summary.csv  # Ringkasan data per tahapan seleksi
```

---

## 3. Text Preprocessing (03_preprocessing.py)

### Tujuan
Membersihkan dan menyiapkan data teks sebelum digunakan pada analisis kata atau pemodelan NLP.

### Input
```
data/raw/tweets_selected.csv
```

### Tahapan Text Preprocessing
1. **Cleaning**:
   Menghapus URL, Mention (`@username`), simbol Hashtag (`#`), tag simulasi, karakter khusus non-alfabet, angka, emoji, tanda baca, serta spasi berlebih.
2. **Case Folding**:
   Mengubah seluruh huruf menjadi huruf kecil (lowercase).
3. **Text Normalization**:
   Mengubah kata tidak baku/slang menjadi kata baku berdasarkan kamus slang yang telah didefinisikan (contoh: *gk* → *tidak*, *udh* → *sudah*).
4. **Pembersihan Tambahan (Noise Filter)**:
   Menerapkan filter noise final setelah teks dibersihkan untuk memastikan tidak ada sisa keyword iklan/promosi yang lolos, serta membuang baris kosong.

### Output
```
data/processed/tweets_processed.csv
tweets_final_prelabeling.csv
outputs/grafik/preprocessing_comparison.png (Grafik perbandingan panjang teks)
```

---

## 4. Analisis Word Cloud (generate_wordcloud.py)

### Tujuan
Menganalisis dan memvisualisasikan sebaran kata kunci dominan pada opini publik terkait Persib Bandung yang telah dipreprocessing.

### Input
```
data/processed/tweets_processed.csv
```

### Proses
- Membaca dataset hasil preprocessing.
- Melakukan filter stopwords umum Bahasa Indonesia tambahan agar kata hubung/tidak bermakna tidak muncul di word cloud.
- Menghitung dan membuat visualisasi awan kata (Word Cloud) dari seluruh teks terproses.

### Output
```
outputs/grafik/wordcloud_persib_overall.png
```