# Persib Sentiment BERT

Proyek analisis sentimen terkait Persib menggunakan model BERT.

## Struktur Folder

```
persib-sentiment-bert/
│
├── data/
│   ├── raw/          # Data mentah sebelum diproses
│   ├── labeled/      # Data yang telah diberi label
│   ├── processed/    # Data setelah preprocessing
│   └── final/        # Data final siap pakai untuk pemodelan
│
├── models/           # Tempat menyimpan checkpoint dan model BERT
│
├── outputs/          # Hasil keluaran dari model/analisis
│   ├── confusion_matrix/
│   ├── grafik/
│   ├── prediction/
│   └── report/
│
├── src/              # Kode sumber program (.py)
│
├── notebooks/        # Jupyter Notebook untuk analisis eksperimental
│
├── requirements.txt  # Daftar dependensi library Python
├── README.md         # Dokumentasi proyek
└── main.py           # Entrypoint aplikasi utama
```
