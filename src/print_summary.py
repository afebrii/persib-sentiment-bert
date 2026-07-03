import pandas as pd
from pathlib import Path

def main():
    # Path ke file scraping_summary.csv
    file_path = Path("data/raw/scraping_summary.csv")
    
    if not file_path.exists():
        print(f"File tidak ditemukan: {file_path.absolute()}")
        return
        
    try:
        # Membaca data summary
        df = pd.read_csv(file_path)
        
        # Mengelompokkan berdasarkan kata kunci dan menjumlahkan tweet (menjaga urutan asli)
        grouped = df.groupby('keyword', sort=False)['jumlah_tweet'].sum().reset_index()
        grouped.columns = ['Kata Kunci', 'Jumlah Tweet']
        
        # Menambahkan kolom nomor urut (No)
        grouped.insert(0, 'No', grouped.index + 1)
        
        total_tweets = grouped['Jumlah Tweet'].sum()
        
        # Mencetak tabel berformat rapi di terminal
        print("\n" + "=" * 80)
        print(f"{'HASIL PENGUMPULAN DATA BERDASARKAN KATA KUNCI':^80}")
        print("=" * 80)
        print(f"{'No':<5} | {'Kata Kunci':<35} | {'Jumlah Tweet':<15} | {'Persentase (%)':<15}")
        print("-" * 80)
        for _, row in grouped.iterrows():
            pct = (row['Jumlah Tweet'] / total_tweets * 100) if total_tweets > 0 else 0
            pct_str = f"{pct:.2f}%"
            print(f"{row['No']:<5} | {row['Kata Kunci']:<35} | {row['Jumlah Tweet']:<15,} | {pct_str:<15}")
        print("-" * 80)
        print(f"{'Total Keseluruhan Tweet':<43} | {total_tweets:<15,} | {'100.00%':<15}")
        print("=" * 80)
        
    except Exception as e:
        print(f"Terjadi error saat membaca data: {e}")

if __name__ == "__main__":
    main()
