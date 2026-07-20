# Project Brief: Pengumpulan, Seleksi, dan Preprocessing Data Opini Publik terhadap Performa Persib Bandung

**Nama Proyek:** Pengumpulan, Seleksi, dan Preprocessing Data Percakapan Publik di X (Twitter) terhadap Performa Persib Bandung pada Liga 1 2024/2025
**Peneliti:** Firda Aulia Safira (NPM 217006064)
**Program Studi:** Informatika, Fakultas Teknik, Universitas Siliwangi
**Status Dokumen:** Ringkasan proyek - difokuskan pada pembersihan dan persiapan data teks (scraping, seleksi, preprocessing)

---

## 1. Latar Belakang

Persib Bandung adalah salah satu klub sepak bola terbesar di Liga 1 Indonesia dengan basis suporter yang luas dan aktif di media sosial X (Twitter). Reaksi suporter yang dinamis di media sosial menghasilkan volume data teks yang sangat besar. Namun, data dari media sosial X cenderung kotor, mengandung banyak noise, duplikasi, link promosi/iklan, bahasa slang, dan tidak terstruktur. Sebelum data opini tersebut dapat digunakan untuk pemodelan machine learning (seperti analisis sentimen menggunakan BERT), tahapan krusial yang harus dilalui adalah pengumpulan data (scraping), seleksi relevansi data, dan preprocessing teks. Tahapan ini bertujuan menghasilkan dataset bersih berkualitas tinggi yang siap digunakan untuk pemodelan NLP lebih lanjut.

## 2. Rumusan Masalah

1. Bagaimana cara mengumpulkan, menyeleksi, dan membersihkan (preprocessing) opini pengguna X terkait performa Persib Bandung di Liga 1 2024/2025?
2. Bagaimana karakteristik dan distribusi kata pada dataset opini suporter Persib Bandung setelah dilakukan preprocessing?

## 3. Tujuan Proyek

- Melakukan pengumpulan data opini suporter Persib Bandung dari media sosial X secara otomatis.
- Menyaring opini relevan seputar kompetisi Liga 1 2024/2025 dan membuang postingan bising (noise).
- Menerapkan pipeline preprocessing teks (cleaning, case folding, normalization) untuk menghasilkan dataset bersih.
- Menganalisis kata kunci dominan pada dataset terproses menggunakan Word Cloud.

## 4. Manfaat

- Menyediakan dataset opini terpreprocessing berkualitas tinggi yang siap digunakan untuk penelitian pemodelan NLP lebih lanjut.
- Memberikan wawasan visual (Word Cloud) mengenai topik pembicaraan utama bobotoh mengenai Persib Bandung.

## 5. Ruang Lingkup & Batasan

| Aspek | Batasan |
|---|---|
| Sumber data | Cuitan publik di X (Twitter) |
| Periode data | 9 Agustus 2024 – 24 Mei 2025 (musim Liga 1 2024/2025) |
| Tahapan | Pengumpulan data, Seleksi Relevansi, Preprocessing Teks, Analisis Word Cloud |
| Output | Dataset mentah, Terseleksi, Terpreprocessing, dan Visualisasi Kata |

## 6. Alur Kerja Proyek (Pipeline)

Proyek dikembangkan secara modular di dalam folder `src/`:

```
src/
├── 01_scraping.py
├── 02_seleksi_data.py
├── 03_preprocessing.py
├── generate_wordcloud.py
└── utils.py
```

### 6.1 Pengumpulan Data (`01_scraping.py`)
- **Metode:** Web scraping menggunakan tool **tweet-harvest** dengan autentikasi `twitter_auth_token`.
- **Kata kunci:** Multi-query (25 kueri pencarian) untuk melacak opini suporter Persib dan pertandingan Liga 1.
- **Output:** `data/raw/tweets-data/*.csv`.

### 6.2 Seleksi Data (`02_seleksi_data.py`)
- **Metode:** Penggabungan file scraping, pembersihan duplikasi teks, penghapusan baris kosong (*missing values*), serta pemfilteran relevansi (membuang promosi/iklan, kompetisi di luar Liga 1 seperti AFC/Piala Presiden).
- **Output:** 
  - `data/raw/tweets_selected.csv` (dataset terseleksi final)
  - `data/raw/tweets_removed.csv` (tweet yang dibuang beserta alasannya)
  - `data/raw/selection_summary.csv` (tabel ringkasan jumlah data per tahapan)

### 6.3 Text Preprocessing & Visualisasi (`03_preprocessing.py` & `generate_wordcloud.py`)
- **Preprocessing:** Case folding (lowercase), Cleaning (URL, mention, hashtag, tanda baca, karakter khusus), Normalization (slang ke kata baku).
- **Word Cloud:** Analisis kata kunci dominan keseluruhan setelah preprocessing.
- **Output:** 
  - `data/processed/tweets_processed.csv` (data final preprocessing)
  - `outputs/grafik/preprocessing_comparison.png` (grafik distribusi panjang teks)
  - `outputs/grafik/wordcloud_persib_overall.png` (word cloud keseluruhan kata kunci)

## 7. Deliverables

- Dataset mentah, terseleksi, dan hasil preprocessing (`.csv`)
- Visualisasi perbandingan panjang teks (`preprocessing_comparison.png`)
- Grafik Word Cloud kata kunci dominan (`wordcloud_persib_overall.png`)