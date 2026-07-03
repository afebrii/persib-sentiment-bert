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
        
        # Mengambil 5 baris contoh spesifik yang paling representatif untuk case folding
        # Indeks 26 (Mendoza/WeArePERSIB), 16 (PERSIB/Liga), 22 (YOU/BOBOTOH), 45 (Henhen Rindu), 37 (OUR SILENCE)
        target_indices = [26, 16, 22, 45, 37]
        samples = df.iloc[target_indices]
        
        print("\n" + "=" * 90)
        print(f"{'TABEL 4.6 CONTOH HASIL CASE FOLDING (SEBELUM VS SESUDAH)':^90}")
        print("=" * 90)
        
        for idx, (_, row) in enumerate(samples.iterrows()):
            before = str(row['cleaned_text']).strip()
            after = str(row['case_folded_text']).strip()
            
            print(f"Contoh No. {idx + 1}")
            print(f"  SEBELUM (Cleaned)     : {before}")
            print(f"  SESUDAH (Case Folded) : {after}")
            print("-" * 90)
            
    except Exception as e:
        print(f"Terjadi error saat membaca data: {e}")

if __name__ == "__main__":
    main()
