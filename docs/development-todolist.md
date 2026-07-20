# Development Todo List: Pengumpulan & Preprocessing Data Opini Persib

Dokumen ini berisi daftar tugas pengembangan (todolist) untuk proyek pengumpulan, seleksi, dan preprocessing data opini suporter Persib Bandung. Seluruh poin diselaraskan dengan spesifikasi pada [project-brief.md](file:///e:/Coding/Nlp/persib-sentiment-bert/docs/project-brief.md) dan rancangan modul di [project-workflow.md](file:///e:/Coding/Nlp/persib-sentiment-bert/docs/project-workflow.md).

---

## 📋 DAFTAR TUGAS UTAMA

### 🛠️ Fase 1: Setup Lingkungan & Dependensi
- [x] Inisialisasi struktur folder proyek (data, outputs, src)
- [x] Konfigurasi file dependensi `requirements.txt`
- [x] Buat virtual environment Python dan instal dependensi dari `requirements.txt`
  - *Perintah*: `pip install -r requirements.txt`

### 📥 Fase 2: Pengumpulan Data opni (`src/01_scraping.py`)
- [x] **Modul `src/01_scraping.py`**
  - [x] Implementasi integrasi/eksekusi pencarian tweet menggunakan `tweet-harvest`
  - [x] Lakukan scraping dengan kata kunci pencarian Liga 1
  - [x] Kumpulkan data hingga mencapai total minimal 6,000+ tweet
  - [x] Simpan dataset mentah per kueri di `data/raw/tweets-data/`

### 🔍 Fase 3: Seleksi Data (`src/02_seleksi_data.py`)
- [x] **Modul `src/02_seleksi_data.py`**
  - [x] Gabungkan seluruh file CSV hasil pencarian kueri
  - [x] Hapus baris duplikat berdasarkan teks tweet asli
  - [x] Bersihkan baris dengan *missing values*
  - [x] Lakukan penyaringan tweet relevan (hanya seputar kompetisi Liga 1)
  - [x] Pisahkan tweet tidak relevan (*noise*) dan catat alasan penghapusannya
  - [x] Simpan file luaran seleksi data:
    - `data/raw/tweets_merged.csv` (gabungan mentah)
    - `data/raw/tweets_no_duplicate.csv` (bebas duplikat & missing)
    - `data/raw/tweets_removed.csv` (tweet yang dibuang beserta alasannya)
    - `data/raw/tweets_selected.csv` (dataset terseleksi final)
    - `data/raw/selection_summary.csv` (tabel ringkasan jumlah data per tahapan)

### 🧹 Fase 4: Preprocessing Teks (`src/03_preprocessing.py`)
- [x] **Modul `src/03_preprocessing.py`**
  - [x] Implementasi fungsi Pembersihan Teks (*Cleaning*):
    - [x] Hapus URL / Link website
    - [x] Hapus Mention (`@username`)
    - [x] Hapus Hashtag (`#tag`)
    - [x] Hapus Emoji, HTML Tag, tanda baca, dan karakter khusus
    - [x] Hapus spasi berlebih
  - [x] Implementasi *Case Folding* (konversi teks menjadi lowercase/huruf kecil)
  - [x] Implementasi Normalisasi Teks (*Text Normalization*) untuk memetakan kata tidak baku (contoh: *gk* → *tidak*, *udh* → *sudah*)
  - [x] Jalankan pipeline preprocessing pada `tweets_selected.csv` dan simpan hasilnya ke `data/processed/tweets_processed.csv` dan `tweets_final_prelabeling.csv`
  - [x] Hasilkan visualisasi perbandingan panjang teks sebelum dan sesudah preprocessing di `outputs/grafik/preprocessing_comparison.png`

### 📊 Fase 5: Analisis Awan Kata (`src/generate_wordcloud.py`)
- [x] **Modul `src/generate_wordcloud.py`**
  - [x] Muat data hasil preprocessing dari `data/processed/tweets_processed.csv`
  - [x] Gabungkan semua teks dan filter stopwords tambahan Bahasa Indonesia
  - [x] Buat Word Cloud dari teks tweet hasil preprocessing untuk melihat topik pembicaraan utama, lalu simpan ke `outputs/grafik/wordcloud_persib_overall.png`

---

## 📈 TARGET QUALITY CHECKLIST
- [x] Data terkumpul minimal 6,000+ tweet sebelum seleksi
- [x] Bebas data duplikat dan missing values pada dataset terseleksi
- [x] Noise tweet (promosi/iklan, taruhan, kompetisi non-Liga 1) berhasil disaring dan dibuang
- [x] Teks hasil preprocessing bersih dari URL, mention, hashtag, karakter khusus, tanda baca, emoji, dan spasi berlebih
- [x] Kata slang dan singkatan tidak baku berhasil dinormalisasi menjadi kata baku (misal: *gk* -> *tidak*)
- [x] Word Cloud berhasil dibentuk dan visualisasi tersimpan dengan benar
