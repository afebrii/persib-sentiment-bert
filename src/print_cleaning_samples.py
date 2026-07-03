import sys
import pandas as pd
from pathlib import Path

# Konfigurasi encoding stdout ke utf-8 agar aman mencetak emoji di Windows
sys.stdout.reconfigure(encoding='utf-8')

def main():
    file_path = Path("data/processed/tweets_processed.csv")
    
    if not file_path.exists():
        print(f"File tidak ditemukan: {file_path.absolute()}")
        print("Silakan jalankan preprocessing terlebih dahulu dengan python src/03_preprocessing.py")
        return
        
    try:
        df = pd.read_csv(file_path)
        
        # Mengambil 5 baris contoh spesifik yang paling representatif dan pendek
        # Indeks 26 (URL/Emoji), 185 (Mention), 34 (Hashtag), 12 (Angka/Emoji), 230 (Gabungan)
        target_indices = [26, 185, 34, 12, 230]
        samples = df.iloc[target_indices]
        
        # Fallback jika sampel gabungan tidak genap 5
        if len(samples) < 5:
            samples = df.head(5)
            
        print("\n" + "=" * 90)
        print(f"{'TABEL 4.5 CONTOH HASIL CLEANING (SEBELUM VS SESUDAH)':^90}")
        print("=" * 90)
        
        for idx, (_, row) in enumerate(samples.iterrows()):
            original = str(row['full_text']).replace('\n', ' ').strip()
            cleaned = str(row['cleaned_text']).strip()
            
            print(f"Contoh No. {idx + 1}")
            print(f"  SEBELUM (Tweet Asli) : {original}")
            print(f"  SESUDAH (Cleaned)    : {cleaned}")
            print("-" * 90)
            
    except Exception as e:
        print(f"Terjadi error saat membaca data: {e}")

if __name__ == "__main__":
    main()
