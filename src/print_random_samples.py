import sys
import pandas as pd
from pathlib import Path

# Konfigurasi encoding stdout ke utf-8 agar aman mencetak emoji di Windows
sys.stdout.reconfigure(encoding='utf-8')

def main():
    file_path = Path("data/processed/tweets_processed.csv")
    output_path = Path("outputs/100_samples_check.txt")
    
    if not file_path.exists():
        print(f"File tidak ditemukan: {file_path.absolute()}")
        return
        
    try:
        df = pd.read_csv(file_path)
        # Ambil 100 sampel acak dengan random_state tetap agar reproducible
        samples = df.sample(n=100, random_state=42)
        
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("=" * 100 + "\n")
            f.write(f"{'100 SAMPEL ACAK DATASET PREPROCESSING UNTUK PENGECEKAN NOISE':^100}\n")
            f.write("=" * 100 + "\n\n")
            
            for idx, (_, row) in enumerate(samples.iterrows()):
                original_tweet = str(row['full_text']).strip().replace('\n', ' ')
                clean_tweet = str(row['full_text_clean']).strip()
                
                f.write(f"No. {idx + 1} (Indeks Asli: {row.name})\n")
                f.write(f"  Tweet Asli   : {original_tweet}\n")
                f.write(f"  Terproses    : {clean_tweet}\n")
                f.write("-" * 100 + "\n")
                
        print(f"Berhasil membuat 100 sampel acak untuk pengecekan noise di: {output_path}")
        print("Silakan buka berkas tersebut untuk melakukan pengecekan kualitas data.")
            
    except Exception as e:
        print(f"Terjadi error: {e}")

if __name__ == "__main__":
    main()
