import sys
import pandas as pd
from pathlib import Path

# Konfigurasi encoding stdout ke utf-8 agar aman mencetak emoji di Windows
sys.stdout.reconfigure(encoding='utf-8')

def main():
    # Path ke file tweets_removed.csv
    file_path = Path("data/raw/tweets_removed.csv")
    
    if not file_path.exists():
        print(f"File tidak ditemukan: {file_path.absolute()}")
        print("Silakan jalankan seleksi data terlebih dahulu atau pastikan data/raw/tweets_removed.csv telah terbentuk.")
        return
        
    try:
        # Membaca dataset removed
        df = pd.read_csv(file_path)
        
        # Mengambil 8 data teratas sebagai perwakilan contoh
        samples = df[["full_text", "alasan_dihapus"]].head(8)
        
        print("\n" + "=" * 80)
        print(f"{'CONTOH TWEET YANG DIHAPUS (TIDAK RELEVAN / NOISE)':^80}")
        print("=" * 80)
        
        for index, row in samples.iterrows():
            print(f"Contoh No. {index + 1}")
            print(f"  Alasan Dihapus : {row['alasan_dihapus']}")
            # Ganti baris baru (\n) menjadi spasi agar tampilan terminal lebih rapi
            tweet_clean = str(row['full_text']).replace('\n', ' ')
            print(f"  Isi Tweet      : {tweet_clean}")
            print("-" * 80)
            
    except Exception as e:
        print(f"Terjadi error saat membaca file: {e}")

if __name__ == "__main__":
    main()
