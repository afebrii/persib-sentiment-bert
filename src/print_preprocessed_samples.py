import sys
import pandas as pd
from pathlib import Path

# Konfigurasi encoding stdout ke utf-8 agar aman mencetak emoji di Windows
sys.stdout.reconfigure(encoding='utf-8')

def main():
    file_path = Path("data/processed/tweets_processed.csv")
    
    if not file_path.exists():
        print(f"File tidak ditemukan: {file_path.absolute()}")
        print("Silakan jalankan preprocessing terlebih dahulu dengan: python src/03_preprocessing.py")
        return
        
    try:
        df = pd.read_csv(file_path)
        samples = df.head(5)
        
        print("\n" + "=" * 90)
        print(f"{'5 CONTOH DATA SETELAH TAHAP PREPROCESSING (tweets_processed.csv)':^90}")
        print("=" * 90)
        
        for idx, (_, row) in enumerate(samples.iterrows()):
            original_tweet = str(row['full_text']).strip().replace('\n', ' ')
            cleaned_tweet = str(row['cleaned_text']).strip()
            case_folded_tweet = str(row['case_folded_text']).strip()
            normalized_tweet = str(row['full_text_clean']).strip()
            
            print(f"Data No. {idx + 1}")
            print(f"  Tweet Asli   : {original_tweet}")
            print(f"  Cleaning     : {cleaned_tweet}")
            print(f"  Case Folding : {case_folded_tweet}")
            print(f"  Normalization: {normalized_tweet}")
            print("-" * 90)
            
    except Exception as e:
        print(f"Terjadi error saat membaca data: {e}")

if __name__ == "__main__":
    main()
