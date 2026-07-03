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
        
        # Mengambil 5 baris contoh spesifik untuk normalisasi slang
        # Indeks 27 (yg->yang), 51 (vs->lawan), 107 (kalo->kalau - Taktik Bojan), 247 (emang->memang), 231 (ga udh bgt->tidak sudah banget)
        target_indices = [27, 51, 107, 247, 231]
        samples = df.iloc[target_indices]
        
        print("\n" + "=" * 90)
        print(f"{'TABEL 4.7 CONTOH HASIL NORMALISASI SLANG (SEBELUM VS SESUDAH)':^90}")
        print("=" * 90)
        
        for idx, (_, row) in enumerate(samples.iterrows()):
            before = str(row['case_folded_text']).strip()
            after = str(row['full_text_clean']).strip()
            
            print(f"Contoh No. {idx + 1}")
            print(f"  SEBELUM (Case Folded) : {before}")
            print(f"  SESUDAH (Normalized)  : {after}")
            print("-" * 90)
            
    except Exception as e:
        print(f"Terjadi error saat membaca data: {e}")

if __name__ == "__main__":
    main()
