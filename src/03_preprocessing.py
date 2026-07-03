import os
import re
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tqdm import tqdm
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from utils import load_data, save_data, ensure_dir

# Aktifkan progres bar pandas
tqdm.pandas()

# Inisialisasi Sastrawi
print("Menginisialisasi Sastrawi Stemmer dan Stopword Remover...")
stemmer_factory = StemmerFactory()
stemmer = stemmer_factory.create_stemmer()

stopword_factory = StopWordRemoverFactory()
stopword_remover = stopword_factory.create_stop_word_remover()

# Kamus normalisasi kata tidak baku (slang)
SLANG_DICT = {
    "gk": "tidak",
    "gak": "tidak",
    "ga": "tidak",
    "gajelas": "tidak jelas",
    "udh": "sudah",
    "udah": "sudah",
    "dgn": "dengan",
    "yg": "yang",
    "emang": "memang",
    "kalo": "kalau",
    "pas": "saat",
    "vs": "lawan",
    "tp": "tapi",
    "bgt": "banget",
    "letoy": "lemah",
    "mainnya": "bermain",
    "main": "bermain",
    "menang": "menang",
    "kalah": "kalah"
}

def clean_text(text):
    """
    1. Cleaning: menghapus URL, mention, hashtag, emoji, HTML tag, tanda baca, karakter khusus.
    2. Case folding: mengubah ke lowercase.
    """
    if not isinstance(text, str):
        return ""
    
    # Case Folding
    text = text.lower()
    
    # Hapus URL
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # Hapus Mention (@username)
    text = re.sub(r'@\w+', '', text)
    
    # Hapus Hashtag (#tag)
    text = re.sub(r'#\w+', '', text)
    
    # Hapus HTML Tag
    text = re.sub(r'<.*?>', '', text)
    
    # Hapus tag simulasi tambahan [Simulasi #...]
    text = re.sub(r'\[simulasi\s*#\d+\]', '', text)
    
    # Hapus karakter khusus, angka, emoji, dan tanda baca (hanya sisakan huruf dan spasi)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Hapus spasi berlebih
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def normalize_text(text):
    """
    Mengubah kata tidak baku menjadi kata baku berdasarkan kamus slang.
    """
    words = text.split()
    normalized_words = [SLANG_DICT.get(w, w) for w in words]
    return " ".join(normalized_words)

def remove_stopwords_sastrawi(text):
    """
    Menghapus kata-kata stopword menggunakan Sastrawi.
    """
    return stopword_remover.remove(text)

def stem_text_sastrawi(text):
    """
    Stemming teks menggunakan Sastrawi Stemmer.
    """
    return stemmer.stem(text)

def preprocess_pipeline(df):
    print("Memulai proses cleaning & case folding...")
    df['cleaned_text'] = df['full_text'].progress_apply(clean_text)
    
    print("Memulai proses normalisasi slang...")
    df['normalized_text'] = df['cleaned_text'].progress_apply(normalize_text)
    
    print("Memulai proses stopword removal...")
    df['stopword_removed'] = df['normalized_text'].progress_apply(remove_stopwords_sastrawi)
    
    print("Memulai proses stemming Sastrawi (ini memerlukan waktu beberapa saat)...")
    df['processed_text'] = df['stopword_removed'].progress_apply(stem_text_sastrawi)
    
    return df

def generate_comparison_visual(df):
    """
    Menghasilkan histogram perbandingan panjang karakter sebelum dan sesudah preprocessing.
    """
    print("Membuat visualisasi perbandingan panjang teks sebelum dan sesudah preprocessing...")
    plt.figure(figsize=(12, 5))
    
    # Hitung panjang karakter
    df['len_before'] = df['full_text'].str.len()
    df['len_after'] = df['processed_text'].str.len()
    
    # Plot histogram panjang sebelum preprocessing
    plt.subplot(1, 2, 1)
    sns.histplot(df['len_before'], bins=20, kde=True, color='red', alpha=0.6)
    plt.title('Distribusi Panjang Teks Sebelum Preprocessing')
    plt.xlabel('Jumlah Karakter')
    plt.ylabel('Frekuensi')
    
    # Plot histogram panjang sesudah preprocessing
    plt.subplot(1, 2, 2)
    sns.histplot(df['len_after'], bins=20, kde=True, color='green', alpha=0.6)
    plt.title('Distribusi Panjang Teks Setelah Preprocessing')
    plt.xlabel('Jumlah Karakter')
    plt.ylabel('Frekuensi')
    
    plt.tight_layout()
    chart_path = "outputs/grafik/preprocessing_comparison.png"
    ensure_dir(chart_path)
    plt.savefig(chart_path, dpi=300)
    plt.close()
    print(f"Visualisasi perbandingan disimpan di {chart_path}")

def main():
    input_path = "data/raw/tweets_selected.csv"
    output_path = "data/processed/tweets_processed.csv"
    
    print(f"Membaca data terseleksi dari {input_path}...")
    df = load_data(input_path)
    
    # Jalankan preprocessing
    df_processed = preprocess_pipeline(df)
    
    # Buat visualisasi perbandingan panjang teks
    generate_comparison_visual(df_processed)
    
    # Simpan hasil preprocessing
    # Bersihkan kolom temporal yang digunakan untuk visualisasi panjang teks sebelum menyimpan
    save_cols = ['created_at', 'username', 'full_text', 'processed_text']
    df_save = df_processed[save_cols]
    
    save_data(df_save, output_path)

if __name__ == "__main__":
    main()
