# Tahapan Pengerjaan Project Analisis Sentimen Persib Menggunakan BERT

Dokumen ini menjelaskan alur pengerjaan project analisis sentimen terhadap percakapan publik di platform X (Twitter) mengenai performa Persib Bandung menggunakan model **Bidirectional Encoder Representations from Transformers (BERT)**. Seluruh tahapan disusun secara bertahap mulai dari pengolahan data hingga analisis hasil.

---

# Tahap 4 - Pengerjaan Setiap Modul

Pada tahap ini setiap proses penelitian dipisahkan menjadi beberapa modul Python agar lebih mudah dikembangkan, diuji, dan dipelihara.

Struktur folder:

```
src/
│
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

---

## 4.1 Pengumpulan Data (01_scraping.py)

### Tujuan

Mengumpulkan data percakapan publik dari platform X (Twitter) menggunakan teknik web scraping berdasarkan kata kunci yang telah ditentukan.

### Input

- Keyword pencarian (25 kueri)
- Rentang waktu (multi-periode)
- Jumlah tweet (limit 500 per kueri per periode)

### Proses

- Menghubungkan scraper ke platform X
- Mengambil tweet sesuai kata kunci dan periode
- Menyimpan hasil scraping mentah per kueri

### Output

```
data/raw/tweets-data/*.csv
```

---

## 4.2 Seleksi Data (02_seleksi_data.py)

### Tujuan

Menggabungkan hasil scraping, melakukan pembersihan data duplikat dan nilai kosong, serta menyaring tweet yang relevan dengan kompetisi Liga 1 (membuang promosi/iklan, kompetisi AFC, laga uji coba, dll.).

### Input

```
data/raw/tweets-data/*.csv
```

### Proses

- Membaca dan menggabungkan seluruh file CSV di folder `tweets-data/`
- Menghapus tweet duplikat berdasarkan teks
- Menyaring relevansi tweet berdasarkan kata kunci inklusi/eksklusi
- Memisahkan data terpilih dan mencatat alasan data yang terbuang
- Menyimpan ringkasan statistik proses seleksi

### Output

```
data/raw/tweets_selected.csv
data/raw/tweets_removed.csv
data/raw/selection_summary.csv
```

---

## 4.3 Text Preprocessing (03_preprocessing.py)

### Tujuan

Membersihkan dan menyiapkan data teks sebelum digunakan pada proses pelabelan dan pelatihan model BERT.

### Input

```
tweets_selected.csv
```

### Tahapan Text Preprocessing

#### Cleaning

Menghapus:

- URL
- Mention (@username)
- Hashtag (#)
- Emoji
- HTML Tag
- Tanda baca
- Karakter khusus
- Spasi berlebih

---

#### Case Folding

Mengubah seluruh huruf menjadi huruf kecil (lowercase).

Contoh:

```
PERSIB MENANG

↓

persib menang
```

---

#### Translation (Opsional)

Menerjemahkan kata atau kalimat berbahasa asing ke Bahasa Indonesia apabila diperlukan.

Contoh:

```
Good Game

↓

Permainan Bagus
```

---

#### Text Normalization

Mengubah kata tidak baku menjadi kata baku.

Contoh:

```
gk

↓

tidak

udh

↓

sudah
```

---

#### Tokenization

Memecah kalimat menjadi token atau kata.

Contoh:

```
Persib bermain sangat bagus

↓

["Persib","bermain","sangat","bagus"]
```

---

#### Stopword Removal

Menghapus kata yang tidak memiliki makna penting.

Contoh:

```
yang
dan
di
ke
itu
```

---

#### Stemming

Mengubah kata berimbuhan menjadi kata dasar.

Contoh:

```
bermain

↓

main

mencetak

↓

cetak
```

### Output

```
data/processed/tweets_processed.csv
```

---

## 4.4 Pelabelan Data (04_labeling.py)

### Tujuan

Memberikan label sentimen pada setiap tweet terproses sehingga dapat digunakan sebagai data supervised learning.

### Input

```
tweets_processed.csv
```

### Proses

- Membaca dataset hasil preprocessing
- Menerjemahkan ke Bahasa Inggris (menggunakan googletrans)
- Memberikan label dengan VADER

Kategori label:

- Positif
- Negatif
- Netral

- Menyimpan dataset yang telah diberi label

### Output

```
data/labeled/tweets_labeled.csv
```

---

## 4.5 Pembagian Dataset (05_split_dataset.py)

### Tujuan

Mempersiapkan dataset agar siap digunakan pada proses pelatihan model BERT.

### Input

```
tweets_labeled.csv
```

### Tahapan

#### Label Encoding

Mengubah label menjadi angka.

Contoh

```
Positif → 0

Negatif → 1

Netral → 2
```

---

#### Dataset Balancing

Menyeimbangkan jumlah data pada setiap kelas apabila terdapat ketidakseimbangan.

Metode yang dapat digunakan:

- Undersampling
- Oversampling
- Class Weight

---

#### Dataset Splitting

Membagi dataset menjadi

- Training Dataset
- Validation Dataset
- Testing Dataset

Contoh:

```
80%
10%
10%
```

### Output

```
data/final/train.csv

data/final/validation.csv

data/final/test.csv
```

---

## 4.6 Fine-Tuning Model BERT (06_train_bert.py)

### Tujuan

Melatih model BERT menggunakan dataset yang telah dipersiapkan.

### Input

```
train.csv

validation.csv
```

### Tahapan

#### Load Dataset

Membaca dataset training dan validation.

---

#### Load Tokenizer

Menggunakan tokenizer sesuai model BERT yang dipilih.

Contoh:

- IndoBERT
- mBERT

---

#### Tokenisasi

Mengubah teks menjadi token ID yang dapat dipahami oleh model BERT.

---

#### Fine-Tuning

Melatih model menggunakan data training.

Tahapan yang dilakukan meliputi:

- Forward Propagation
- Loss Calculation
- Backpropagation
- Update Parameter

---

#### Validation

Melakukan evaluasi pada validation dataset untuk mengetahui performa model selama proses training.

---

#### Save Model

Menyimpan model hasil training.

### Output

```
models/bert_model/
```

---

## 4.7 Evaluasi Model (07_evaluation.py)

### Tujuan

Mengukur performa model yang telah dilatih.

### Input

```
bert_model

test.csv
```

### Tahapan

#### Prediksi Sentimen

Model melakukan prediksi terhadap data uji.

---

#### Confusion Matrix

Membandingkan hasil prediksi dengan label sebenarnya.

---

#### Accuracy

Mengukur tingkat prediksi yang benar.

---

#### Precision

Mengukur ketepatan prediksi pada setiap kelas.

---

#### Recall

Mengukur kemampuan model menemukan seluruh data pada setiap kelas.

---

#### F1-Score

Mengukur keseimbangan antara Precision dan Recall.

### Output

```
outputs/

confusion_matrix.png

classification_report.csv
```

---

## 4.8 Analisis Hasil (08_analysis.py)

### Tujuan

Menganalisis hasil klasifikasi sentimen yang diperoleh dari model BERT.

### Input

Hasil prediksi model.

### Tahapan

#### Distribusi Sentimen

Menghitung jumlah data

- Positif
- Negatif
- Netral

---

#### Visualisasi

Menampilkan hasil menggunakan grafik.

Contoh

- Pie Chart
- Bar Chart
- Word Cloud

---

#### Interpretasi Hasil

Melakukan analisis terhadap:

- Distribusi sentimen masyarakat
- Performa model
- Kelebihan model
- Kekurangan model
- Perbandingan dengan penelitian sebelumnya

### Output

```
outputs/

sentiment_distribution.png

wordcloud.png

analysis_report.pdf
```

---

# Tahap 5 - Main Program

Seluruh modul diintegrasikan ke dalam satu file utama bernama `main.py`.

Struktur proses:

```
Pengumpulan Data
        │
  Seleksi Data
        │
Text Preprocessing
        │
 Pelabelan Data
        │
Pembagian Dataset
        │
Fine-Tuning Model
        │
 Evaluasi Model
        │
 Analisis Hasil
```

Fungsi `main.py` adalah menjalankan seluruh tahapan penelitian secara berurutan sehingga alur penelitian menjadi lebih terstruktur dan mudah direproduksi.

---

# Tahap 6 - Fine-Tuning Menggunakan Google Colab

Karena proses pelatihan model BERT membutuhkan GPU, maka proses Fine-Tuning dilakukan menggunakan Google Colab.

Tahapan:

1. Upload dataset

```
train.csv

validation.csv
```

2. Upload file

```
06_train_bert.py
```

3. Jalankan proses Fine-Tuning.

4. Simpan model hasil training.

5. Download folder

```
bert_model/
```

6. Salin kembali ke project Visual Studio Code.

Lokasi penyimpanan:

```
models/bert_model/
```

---

# Tahap 7 - Evaluasi dan Analisis di Visual Studio Code

Setelah model selesai dilatih pada Google Colab, proses selanjutnya dilakukan kembali menggunakan Visual Studio Code.

Tahapan yang dilakukan meliputi:

- Memuat model hasil Fine-Tuning.
- Melakukan prediksi terhadap data uji.
- Menghitung Accuracy.
- Menghitung Precision.
- Menghitung Recall.
- Menghitung F1-Score.
- Membuat Confusion Matrix.
- Membuat visualisasi hasil klasifikasi.
- Menganalisis distribusi sentimen masyarakat terhadap performa Persib Bandung.

Tahap ini menghasilkan seluruh output yang akan digunakan pada Bab IV skripsi, termasuk tabel evaluasi model, grafik distribusi sentimen, serta pembahasan hasil penelitian.