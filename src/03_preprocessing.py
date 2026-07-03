import os
import re
import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tqdm import tqdm
from utils import load_data, save_data, ensure_dir

# Set encoding terminal to UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# Aktifkan progres bar pandas
tqdm.pandas()

# Kamus normalisasi kata tidak baku (slang) sesuai docs/03_preprocessing.md
SLANG_DICT = {
    "gk": "tidak",
    "gak": "tidak",
    "ga": "tidak",
    "yg": "yang",
    "bgt": "banget",
    "bgtt": "banget",
    "sm": "sama",
    "dr": "dari",
    "udh": "sudah",
    "udah": "sudah",
    "dgn": "dengan",
    "emang": "memang",
    "kalo": "kalau",
    "pas": "saat",
    "vs": "lawan",
    "tp": "tapi",
    "gajelas": "tidak jelas",
    "letoy": "lemah",
}

# 1. Filter kebisingan final (final_noise_keywords) sesuai docs/02_seleksi_data_revised.md
final_noise_keywords = [
    # tiket / promosi / giveaway
    "tiket vip",
    "tiket sudah bisa",
    "tiket pertandingan",
    "tiketnya",
    "giveaway",
    "pemenang",
    "member",
    "passport",
    "voucher",
    "promo",
    "diskon",

    # kompetisi luar Liga 1
    "afc",
    "acl",
    "huanglong",
    "semangatbirudiasia",
    "champions league",
    "liga champions",
    "zhejiang",
    "port fc",
    "lion city",

    # betting / taruhan
    "odds",
    "parlay",
    "value bet",
    "stake your predictions",

    # historis / umum
    "liga dunhill",
    "mengenang",
    "bangunan bersejarah",
    "kisah cinta terlarang",
    "freepalestine",
    "nyinggung bobotoh"
]

def is_noise_final(text):
    text = str(text).lower()
    return any(keyword in text for keyword in final_noise_keywords)

def clean_text(text):
    """
    4.3.1 Cleaning:
    - Menghapus URL
    - Menghapus mention
    - Menghapus hashtag (menghilangkan simbol @ dan # namun mempertahankan kata)
    - Menghapus emoji, karakter khusus, tanda baca, dan angka
    - Menghapus spasi berlebih
    """
    if not isinstance(text, str):
        return ""
    
    # Hapus URL
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    
    # Menghapus mention (nama akun yang diawali @)
    text = re.sub(r'@\w+', '', text)
    
    # Menghapus hashtag (hanya simbol # yang dihapus)
    text = text.replace("#", "")
    
    # Hapus tag simulasi tambahan [Simulasi #...] jika ada
    text = re.sub(r'\[simulasi\s*\d+\]', '', text, flags=re.IGNORECASE)
    
    # Hapus karakter khusus, angka, emoji, dan tanda baca (hanya sisakan huruf alfabet dan spasi)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Hapus spasi berlebih
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def case_fold_text(text):
    """
    4.3.2 Case Folding:
    Mengubah semua huruf menjadi lowercase.
    """
    return text.lower()

def normalize_text(text):
    """
    4.3.3 Normalization:
    Mengubah kata tidak baku menjadi kata baku menggunakan kamus slang.
    """
    words = text.split()
    normalized_words = [SLANG_DICT.get(w, w) for w in words]
    return " ".join(normalized_words)

def preprocess_pipeline(df):
    print("Memulai tahapan preprocessing data...")
    
    print("1. Tahap Cleaning...")
    df['cleaned_text'] = df['full_text'].progress_apply(clean_text)
    
    print("2. Tahap Case Folding...")
    df['case_folded_text'] = df['cleaned_text'].progress_apply(case_fold_text)
    
    print("3. Tahap Normalization...")
    df['full_text_clean'] = df['case_folded_text'].progress_apply(normalize_text)
    
    return df

def generate_comparison_visual(df):
    """
    Menghasilkan histogram perbandingan panjang karakter sebelum dan sesudah preprocessing.
    """
    print("Membuat visualisasi perbandingan panjang teks sebelum dan sesudah preprocessing...")
    plt.figure(figsize=(12, 5))
    
    # Hitung panjang karakter
    df['len_before'] = df['full_text'].str.len()
    df['len_after'] = df['full_text_clean'].str.len()
    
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
    print(f"Visualisasi perbandingan disimpan di: {chart_path}")

def main():
    input_path = "data/raw/tweets_selected.csv"
    output_path = "data/processed/tweets_processed.csv"
    
    if not os.path.exists(input_path):
        print(f"File input tidak ditemukan: {input_path}")
        return
        
    print(f"Membaca dataset terseleksi dari {input_path}...")
    df = load_data(input_path)
    
    # Jalankan preprocessing
    df_processed = preprocess_pipeline(df)
    
    # Hapus data kosong setelah preprocessing hasil clean text
    df_processed = df_processed.dropna(subset=["full_text_clean"])
    df_processed = df_processed[df_processed["full_text_clean"].str.strip() != ""]
    
    # Terapkan filter final (noise) dari docs/02_seleksi_data_revised.md
    df_processed = df_processed[~df_processed["full_text_clean"].apply(is_noise_final)]
    
    # Hapus data yang ada di berkas kandidat noise tambahan (jika ada)
    noise_files = [
        "docs/kandidat_noise_tweets_processed_7.csv",
        "docs/kandidat_noise_tweets_processed_8.csv"
    ]
    for noise_path in noise_files:
        if os.path.exists(noise_path):
            print(f"Menghapus data noise dari {noise_path}...")
            df_noise = pd.read_csv(noise_path)
            noise_texts = set(df_noise['full_text'].dropna().str.strip())
            df_processed = df_processed[~df_processed['full_text'].str.strip().isin(noise_texts)]
        
    # Hapus duplikat hasil text clean
    df_processed = df_processed.drop_duplicates(subset=["full_text_clean"])
    
    # Buat visualisasi perbandingan panjang teks
    generate_comparison_visual(df_processed)
    
    # Simpan hasil preprocessing
    # Menyertakan kolom-kolom transformasi agar mudah disalin untuk laporan Bab 4 skripsi
    save_cols = ['created_at', 'username', 'full_text', 'cleaned_text', 'case_folded_text', 'full_text_clean']
    df_save = df_processed[save_cols]
    
    save_data(df_save, output_path)
    df_save.to_csv("tweets_final_prelabeling.csv", index=False)
    print(f"Hasil preprocessing disimpan di: {output_path} dan tweets_final_prelabeling.csv")
    
    # Tampilkan tabel transformasi untuk dicopy ke skripsi
    print("\n" + "=" * 100)
    print(f"{'TABEL TRANSFORMASI PREPROCESSING (CONTOH SKRIPSI)':^100}")
    print("=" * 100)
    samples = df_save.head(5)
    for idx, row in samples.iterrows():
        print(f"Contoh {idx+1}:")
        # Ganti baris baru (\n) menjadi spasi agar tampilan terminal lebih rapi
        original = str(row['full_text']).replace('\n', ' ').strip()
        print(f"  Tweet Asli   : {original}")
        print(f"  Cleaning     : {row['cleaned_text']}")
        print(f"  Case Folding : {row['case_folded_text']}")
        print(f"  Normalization: {row['full_text_clean']}")
        print("-" * 100)

if __name__ == "__main__":
    main()
