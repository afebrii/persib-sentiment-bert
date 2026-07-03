# Development Todo List: Analisis Sentimen Persib Menggunakan BERT

Dokumen ini berisi daftar tugas pengembangan (todolist) untuk proyek analisis sentimen opini suporter Persib Bandung menggunakan model BERT. Seluruh poin diselaraskan dengan spesifikasi pada [project-brief.md](file:///e:/Coding/Nlp/persib-sentiment-bert/docs/project-brief.md) dan rancangan modul di [project-workflow.md](file:///e:/Coding/Nlp/persib-sentiment-bert/docs/project-workflow.md).

---

## 📋 DAFTAR TUGAS UTAMA

### 🛠️ Fase 1: Setup Lingkungan & Dependensi
- [x] Inisialisasi struktur folder proyek (data, models, outputs, src, notebooks)
- [x] Konfigurasi file dependensi `requirements.txt`
- [x] Buat virtual environment Python dan instal dependensi dari `requirements.txt`
  - *Perintah*: `pip install -r requirements.txt`

### 📥 Fase 2: Pengumpulan Data (`src/01_scraping.py`)
- [ ] **Modul `src/01_scraping.py`**
  - [ ] Implementasi integrasi/eksekusi pencarian tweet menggunakan `tweet-harvest`
  - [ ] Lakukan scraping dengan kata kunci pencarian Liga 1
  - [ ] Kumpulkan data hingga mencapai total minimal 6,000+ tweet
  - [ ] Simpan dataset mentah per kueri di `data/raw/tweets-data/`

### 🔍 Fase 3: Seleksi Data (`src/02_seleksi_data.py`)
- [ ] **Modul `src/02_seleksi_data.py`**
  - [ ] Gabungkan seluruh file CSV hasil pencarian kueri
  - [ ] Hapus baris duplikat berdasarkan teks tweet
  - [ ] Bersihkan baris dengan *missing values*
  - [ ] Lakukan penyaringan tweet relevan (hanya seputar kompetisi Liga 1)
  - [ ] Pisahkan tweet tidak relevan (*noise*) dan catat alasan penghapusannya
  - [ ] Simpan file luaran seleksi data:
    - `data/raw/tweets_merged.csv` (gabungan mentah)
    - `data/raw/tweets_no_duplicate.csv` (bebas duplikat & missing)
    - `data/raw/tweets_removed.csv` (tweet yang dibuang beserta alasannya)
    - `data/raw/tweets_selected.csv` (dataset terseleksi final)
    - `data/raw/selection_summary.csv` (tabel ringkasan jumlah data per tahapan)

### 🧹 Fase 4: Preprocessing Teks (`src/03_preprocessing.py`)
- [ ] **Modul `src/03_preprocessing.py`**
  - [ ] Implementasi fungsi Pembersihan Teks (*Cleaning*):
    - [ ] Hapus URL / Link website
    - [ ] Hapus Mention (`@username`)
    - [ ] Hapus Hashtag (`#tag`)
    - [ ] Hapus Emoji, HTML Tag, tanda baca, dan karakter khusus
    - [ ] Hapus spasi berlebih
  - [ ] Implementasi *Case Folding* (konversi teks menjadi lowercase/huruf kecil)
  - [ ] Implementasi Normalisasi Teks (*Text Normalization*) untuk memetakan kata tidak baku (contoh: *gk* → *tidak*, *udh* → *sudah*)
  - [ ] Implementasi Penghapusan Stopwords (*Stopword Removal*) menggunakan pustaka Sastrawi/NLTK
  - [ ] Implementasi Stemming menggunakan pustaka Sastrawi untuk mereduksi kata ke kata dasar
  - [ ] Jalankan pipeline preprocessing pada `tweets_selected.csv` dan simpan hasilnya ke `data/processed/tweets_processed.csv`

### 🏷️ Fase 5: Pelabelan Data (VADER) (`src/04_labeling.py`)
- [ ] **Modul `src/04_labeling.py`**
  - [ ] Integrasikan translator menggunakan pustaka `googletrans` untuk menerjemahkan tweet terproses dari Bahasa Indonesia ke Bahasa Inggris
  - [ ] Implementasikan pelabelan otomatis berbasis kamus leksikon **VADER Sentiment** pada teks terjemahan
  - [ ] Petakan skor polarity VADER ke 3 kelas sentimen: *Positif*, *Negatif*, dan *Netral*
  - [ ] Simpan dataset berlabel ke `data/labeled/tweets_labeled.csv`

### 📊 Fase 6: Pembagian Dataset (`src/05_split_dataset.py`)
- [ ] Lakukan *Label Encoding* pada target sentimen:
  - `Negatif` → `0`
  - `Netral` → `1`
  - `Positif` → `2`
- [ ] Terapkan penanganan ketidakseimbangan kelas (*Imbalance Data Check*) menggunakan metode **Class Weight** (`compute_class_weight` dari scikit-learn)
- [ ] Pisahkan dataset menjadi data Training (80% / 446 data) dan data Testing (20% / 112 data) dengan opsi `stratify` aktif agar proporsi kelas seimbang
- [ ] Simpan file final ke:
  - `data/final/train.csv`
  - `data/final/test.csv`
  - `data/final/validation.csv`

### 🤖 Fase 7: Pelatihan & Fine-Tuning BERT (`src/06_train_bert.py`)
- [ ] Buat notebook Google Colab baru (karena membutuhkan GPU untuk komputasi BERT)
- [ ] Muat dataset `train.csv` dan model dasar `bert-base-uncased`
- [ ] Konfigurasi Tokenizer (`BertTokenizer`) dengan parameter `max_length=128`, padding, dan truncation
- [ ] Buat kelas kustom `WeightedTrainer` yang mewarisi `Trainer` dari Hugging Face untuk menerapkan `Weighted Loss` menggunakan `nn.CrossEntropyLoss(weight=class_weights)`
- [ ] Konfigurasi hyperparameter pelatihan:
  - Epoch: 8
  - Batch Size: 8
  - Warmup Ratio: 0.1
  - Weight Decay: 0.01
- [ ] Jalankan proses Fine-Tuning pada GPU Colab
- [ ] Unduh folder model hasil pelatihan dan letakkan secara lokal di `models/bert_model/`

### 📉 Fase 8: Evaluasi Model (`src/07_evaluation.py`)
- [ ] Muat model hasil fine-tuning lokal dari `models/bert_model/`
- [ ] Lakukan prediksi kelas sentimen pada data uji `test.csv`
- [ ] Hitung metrik performa model:
  - Akurasi (Target: 83.04%)
  - Precision, Recall, dan F1-score untuk masing-masing kelas (Positif, Negatif, Netral)
  - Rata-rata Macro Average F1-score (Target: ~0.79)
- [ ] Buat diagram Confusion Matrix dan simpan ke `outputs/confusion_matrix.png`
- [ ] Simpan laporan klasifikasi lengkap ke `outputs/classification_report.csv`

### 📈 Fase 9: Analisis Hasil & Visualisasi (`src/08_analysis.py`)
- [ ] Hitung distribusi frekuensi dan persentase setiap kelas sentimen
- [ ] Buat visualisasi distribusi sentimen (Pie Chart atau Bar Chart) dan simpan ke `outputs/sentiment_distribution.png`
- [ ] Buat Word Cloud dari teks tweet hasil preprocessing untuk melihat topik pembicaraan utama, lalu simpan ke `outputs/wordcloud.png`
- [ ] Buat laporan PDF ringkas mengenai interpretasi hasil evaluasi dan analisis sentimen di `outputs/analysis_report.pdf`

### 🔄 Fase 10: Integrasi Pipeline Utama (`main.py`)
- [ ] Hubungkan seluruh modul `src/01` sampai `src/08` di dalam script utama `main.py`
- [ ] Pastikan alur kerja dapat berjalan secara berurutan dan otomatis dari awal hingga akhir dengan satu perintah eksekusi: `python main.py`

---

## 📈 TARGET PERFORMANCE CHECKLIST
- [ ] Akurasi Evaluasi >= 83%
- [ ] Macro Average F1-Score >= 0.79
- [ ] F1-Score kelas Positif >= 0.90
- [ ] Precision kelas Netral mencapai 1.00
- [ ] Analisis kesenjangan klasifikasi kelas Netral terdokumentasikan dengan baik
