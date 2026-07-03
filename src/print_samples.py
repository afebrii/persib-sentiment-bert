import sys
import pandas as pd
from pathlib import Path

# Konfigurasi encoding stdout ke utf-8 agar aman mencetak emoji di Windows
sys.stdout.reconfigure(encoding='utf-8')

def main():
    # Path ke file tweets_selected.csv
    file_path = Path("data/raw/tweets_selected.csv")
    
    if not file_path.exists():
        print(f"File tidak ditemukan: {file_path.absolute()}")
        print("Silakan jalankan seleksi data terlebih dahulu atau pastikan data/raw/tweets_selected.csv telah terbentuk.")
        return
        
    try:
        # Membaca dataset raw
        df = pd.read_csv(file_path)
        
        # Filter tweet yang memuat kata kunci performa/pertandingan Liga 1
        keywords = 'menang|kalah|seri|taktik|bojan|performa|liga 1|bermain|poin|gol|juara'
        df_filtered = df[df['full_text'].str.contains(keywords, case=False, na=False)]
        
        # Memilih kolom dan mengambil 8 data pertama hasil filter
        samples = df_filtered[["created_at", "username", "full_text"]].head(8)
        
        print("\n" + "=" * 80)
        print(f"{'CONTOH DATASET SETELAH SELEKSI - GAMBAR 4.5 (tweets_selected.csv)':^80}")
        print("=" * 80)
        
        for index, row in samples.iterrows():
            print(f"No. Data : {index + 1}")
            print(f"Waktu    : {row['created_at']}")
            print(f"Username : @{row['username']}")
            # Ganti baris baru (\n) menjadi spasi agar tampilan terminal lebih rapi
            tweet_clean = str(row['full_text']).replace('\n', ' ')
            print(f"Tweet    : {tweet_clean}")
            print("-" * 80)
            
    except Exception as e:
        print(f"Terjadi error saat membaca file: {e}")

if __name__ == "__main__":
    main()
