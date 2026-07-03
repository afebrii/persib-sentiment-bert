# Project Brief: Analisis Sentimen Publik terhadap Performa Persib Bandung Menggunakan BERT

**Nama Proyek:** Analisis Sentimen Percakapan Publik di X (Twitter) terhadap Performa Persib Bandung pada Liga 1 2024/2025 Menggunakan Model BERT
**Peneliti:** Firda Aulia Safira (NPM 217006064)
**Program Studi:** Informatika, Fakultas Teknik, Universitas Siliwangi
**Status Dokumen:** Ringkasan proyek — disusun dari naskah Seminar Hasil Penelitian (Tugas Akhir) dan dokumen alur kerja teknis (`project-workflow.md`)

---

## 1. Latar Belakang

Persib Bandung adalah salah satu klub sepak bola terbesar di Liga 1 Indonesia dengan basis suporter yang luas dan aktif di media sosial X (Twitter). Fluktuasi performa tim pada musim 2024/2025 memicu beragam reaksi publik — mulai dari dukungan hingga kritik — yang mencerminkan persepsi suporter terhadap klub. Penelitian analisis sentimen berbasis *deep learning*, khususnya menggunakan model **BERT (Bidirectional Encoder Representations from Transformers)**, masih jarang diterapkan pada konteks sepak bola domestik Indonesia. Proyek ini mengisi celah tersebut dengan menganalisis opini publik terhadap performa Persib Bandung menggunakan pendekatan BERT, yang dinilai lebih mampu menangkap konteks bahasa dibanding metode konvensional seperti Naïve Bayes atau SVM.

## 2. Rumusan Masalah

1. Bagaimana model BERT dapat digunakan untuk mengidentifikasi dan mengklasifikasikan sentimen (positif, negatif, netral) pada opini pengguna X terhadap performa Persib Bandung di Liga 1 2024/2025?
2. Bagaimana efektivitas model BERT dalam mengklasifikasikan sentimen tersebut, diukur melalui akurasi, precision, recall, dan F1-score?

## 3. Tujuan Proyek

- Menerapkan model BERT untuk mengidentifikasi dan mengklasifikasikan sentimen penggemar Persib Bandung berdasarkan unggahan di X (Twitter).
- Mengevaluasi efektivitas model BERT melalui metrik akurasi, precision, recall, dan F1-score.

## 4. Manfaat

- Memberi wawasan bagi manajemen tim dan pelatih mengenai opini serta sentimen suporter terhadap performa tim.
- Menjadi referensi akademik untuk penelitian analisis sentimen berbasis BERT di ranah baru (olahraga/sepak bola).
- Mendukung pengambilan keputusan strategis terkait performa tim dan hubungan dengan penggemar.

## 5. Ruang Lingkup & Batasan

| Aspek | Batasan |
|---|---|
| Sumber data | Cuitan publik di X (Twitter), tidak mencakup data pribadi/konten tidak relevan |
| Periode data | 9 Agustus 2024 – 24 Mei 2025 (musim Liga 1 2024/2025) |
| Model | BERT-based (implementasi menggunakan `bert-base-uncased`) |
| Kategori sentimen | Positif, Negatif, Netral |
| Metrik evaluasi | Akurasi, F1-score, Recall (serta Precision) |

## 6. Alur Kerja Proyek (Pipeline)

Proyek dikembangkan secara modular dengan struktur folder `src/` agar setiap tahap mudah dikembangkan, diuji, dan dipelihara:

```
src/
├── 01_scraping.py
├── 02_seleksi_data.py
├── 03_preprocessing.py
├── 04_labeling.py
├── 05_split_dataset.py
├── 06_train_bert.py
├── 07_evaluation.py
├── 08_analysis.py
└── utils.py
```

Seluruh modul diintegrasikan melalui `main.py` sehingga alur penelitian berjalan berurutan dan mudah direproduksi.

### 6.1 Pengumpulan Data (`01_scraping.py`)
- **Metode:** Web scraping/crawling menggunakan tool **tweet-harvest** (Node.js v20.20.0) dengan autentikasi `twitter_auth_token`.
- **Kata kunci:** Multi-query (25 kueri pencarian) untuk melacak performa Persib dan pertandingan Liga 1.
- **Target awal:** 2.000 tweet — **realisasi:** 6.054 tweet berhasil dikumpulkan di folder `data/raw/tweets-data/`.

### 6.2 Seleksi Data (`02_seleksi_data.py`)
- **Metode:** Penggabungan seluruh file kueri, pembersihan data duplikat, penghapusan baris kosong (*missing values*), serta pemfilteran relevansi (membuang promosi/iklan, kompetisi di luar Liga 1 seperti AFC/Piala Presiden).
- **Hasil Seleksi:** 
  - Dataset gabungan: 6.054 tweet
  - Data duplikat dibuang: 1.105 tweet
  - Tweet tidak relevan dibuang: 330 tweet
  - Dataset akhir setelah seleksi: 4.619 tweet
- **Output:** `data/raw/tweets_selected.csv`, `data/raw/tweets_removed.csv`, `data/raw/selection_summary.csv`.

### 6.3 Text Preprocessing (`03_preprocessing.py`)
Tahapan pembersihan teks meliputi:
- Case folding (lowercase)
- Penghapusan URL, mention, hashtag, tanda baca, karakter khusus
- Stopword removal
- Tokenization & stemming menggunakan Sastrawi
- **Output:** `data/processed/tweets_processed.csv`

### 6.4 Penerjemahan & Pelabelan Data (`04_labeling.py`)
- Teks terproses diterjemahkan ke Bahasa Inggris (menggunakan pustaka `googletrans`) karena tool pelabelan sentimen (VADER) berbasis kosakata Inggris.
- Label sentimen ditentukan menggunakan **VADER** ke dalam 3 kategori: Positif, Negatif, Netral.
- **Output:** `data/labeled/tweets_labeled.csv`

### 6.5 Pembagian Dataset (`05_split_dataset.py`)
- **Label Encoding:** Negative → 0, Neutral → 1, Positive → 2
- **Penanganan Imbalance Data:** menggunakan **Class Weight** (`compute_class_weight`), bukan under/oversampling.
- **Split:** 80% training / 20% testing dengan `stratify` pada label agar proporsi kelas tetap seimbang.
- **Output:** `data/final/train.csv`, `validation.csv`, `test.csv`

### 6.6 Fine-Tuning Model BERT (`06_train_bert.py`)
- **Model dasar:** `bert-base-uncased` (BertTokenizer, max_length = 128 token, padding & truncation aktif)
- **Pendekatan khusus:** kelas kustom `WeightedTrainer` (turunan `Trainer` dari Hugging Face) dengan `compute_loss` yang dimodifikasi menggunakan `nn.CrossEntropyLoss` + parameter `weight` agar model lebih peka terhadap kelas minoritas.
- **Konfigurasi pelatihan:**

  | Parameter | Nilai |
  |---|---|
  | Epoch | 8 |
  | Batch size | 8 |
  | Warmup ratio | 0.1 |
  | Weight decay | 0.01 |

- Proses fine-tuning dijalankan di **Google Colab** (karena membutuhkan GPU), lalu model hasil training diunduh dan disalin kembali ke proyek lokal (Visual Studio Code) di `models/bert_model/`.

### 6.6 Evaluasi Model (`06_evaluation.py`)
- Prediksi terhadap data uji, dilanjutkan perhitungan Confusion Matrix, Accuracy, Precision, Recall, dan F1-Score.
- **Output:** `outputs/confusion_matrix.png`, `outputs/classification_report.csv`

### 6.7 Analisis Hasil (`07_analysis.py`)
- Distribusi sentimen (jumlah data per kategori), visualisasi (pie chart, bar chart, word cloud), serta interpretasi hasil (perbandingan dengan penelitian sebelumnya, kelebihan/kekurangan model).
- **Output:** `outputs/sentiment_distribution.png`, `outputs/wordcloud.png`, `outputs/analysis_report.pdf`

## 7. Hasil Utama (dari Bab IV Naskah)

| Metrik | Nilai |
|---|---|
| Akurasi | 83,04% |
| Macro Average F1-Score | 0,79 (nilai eksak 0,6696 sebelum pembulatan pada narasi kesimpulan) |
| F1-Score kelas Positif | 0,9029 |
| F1-Score kelas Negatif | 0,6061 |
| Precision kelas Netral | 1,00 |
| Recall kelas Netral | 0,33 |

**Confusion Matrix (112 data uji):**

| Actual \ Predicted | Negatif | Netral | Positif |
|---|---|---|---|
| **Negatif** | 10 | 0 | 9 |
| **Netral** | 2 | 4 | 6 |
| **Positif** | 2 | 0 | 79 |

**Insight kunci:**
- Model sangat kuat mengenali sentimen **positif** (79/81 benar) — mencerminkan dominasi dukungan suporter terhadap performa klub.
- Penerapan **Class Weight** terbukti membantu stabilitas prediksi pada kelas minoritas (Negatif & Netral) meski jumlah sampelnya jauh lebih kecil.
- Kelemahan utama: kelas **Netral** sering salah diklasifikasikan sebagai **Positif** (6 dari 12 data), mengindikasikan kemiripan fitur linguistik antara ekspresi netral dan positif pada teks suporter.

## 8. Catatan Kesenjangan antara Rencana Pipeline dan Implementasi Aktual

Dokumen `project-workflow.md` menggambarkan rancangan pipeline yang lebih umum (mis. opsi model IndoBERT/mBERT, label langsung dalam Bahasa Indonesia, tahap stemming eksplisit), sedangkan implementasi aktual pada naskah Bab IV menggunakan:
- Penerjemahan teks ke Bahasa Inggris sebelum pelabelan (karena keterbatasan tool VADER pada Bahasa Indonesia),
- Model `bert-base-uncased` (versi bahasa Inggris), bukan IndoBERT/mBERT,
- Penyeimbangan data dengan **Class Weight**, bukan under/oversampling.

Poin ini sebaiknya diklarifikasi/diselaraskan pada dokumentasi teknis final agar konsisten dengan laporan skripsi.

## 9. Keterbatasan Penelitian

- Jumlah data hasil crawling jauh di bawah target (558 dari target 2.000 tweet), berdampak pada ukuran data uji yang kecil per kelas (khususnya kelas Netral hanya 12 sampel).
- Recall kelas Netral masih rendah (0,33), menunjukkan model masih kesulitan membedakan ekspresi netral dari positif.

## 10. Rekomendasi Pengembangan Selanjutnya

1. **Penambahan dataset** khususnya untuk kelas minoritas (Netral dan Negatif) agar model mempelajari variasi linguistik yang lebih kaya.
2. **Eksperimen hyperparameter** lebih lanjut (jumlah epoch, learning rate) untuk mengurangi kesalahan prediksi di luar diagonal confusion matrix.
3. Mempertimbangkan penggunaan model berbasis Bahasa Indonesia (IndoBERT/mBERT) untuk menghindari ketergantungan pada proses translasi.

## 11. Deliverables

- Dataset mentah, hasil pelabelan, dan hasil preprocessing (`.csv`)
- Model hasil fine-tuning (`models/bert_model/`)
- Laporan evaluasi (confusion matrix, classification report)
- Visualisasi hasil (distribusi sentimen, word cloud, heatmap)
- Naskah Seminar Hasil Penelitian / Tugas Akhir (Bab I–V)