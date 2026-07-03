import sys
import pandas as pd
from pathlib import Path

# Konfigurasi encoding stdout ke utf-8 agar aman mencetak emoji di Windows
sys.stdout.reconfigure(encoding='utf-8')

def print_preview(file_path, title, cols=None, n=3):
    path = Path(file_path)
    if not path.exists():
        print(f"\n[!] File tidak ditemukan: {path.name}")
        return
        
    try:
        df = pd.read_csv(path)
        print("\n" + "=" * 80)
        print(f"{title:^80}")
        print("=" * 80)
        print(f"Total Baris Data: {len(df):,}")
        print("-" * 80)
        
        # Pilih kolom yang ingin ditampilkan jika ditentukan
        display_df = df
        if cols:
            existing_cols = [c for c in cols if c in df.columns]
            display_df = df[existing_cols]
            
        # Ambil n data teratas
        samples = display_df.head(n)
        
        for idx, row in samples.iterrows():
            print(f"No. Data : {idx + 1}")
            for col in samples.columns:
                val = str(row[col]).replace('\n', ' ')
                # Potong teks tweet jika terlalu panjang di preview agar terminal rapi
                if col == "full_text" and len(val) > 120:
                    val = val[:117] + "..."
                print(f"  {col:<15}: {val}")
            print("-" * 80)
            
    except Exception as e:
        print(f"Terjadi error saat membaca {path.name}: {e}")

def main():
    print("\n" + "=" * 80)
    print(f"{'PREVIEW TAHAPAN SELEKSI DATA (BAB 4.2 SKRIPSI)':^80}")
    print("=" * 80)
    
    # 1. Ringkasan Seleksi (selection_summary.csv)
    summary_path = Path("data/raw/selection_summary.csv")
    if summary_path.exists():
        try:
            df_sum = pd.read_csv(summary_path)
            print("\nTABEL RINGKASAN SELEKSI DATA (selection_summary.csv):")
            print("-" * 80)
            print(f"{'Tahapan Seleksi':<35} | {'Jumlah Data':<20} | {'Persentase (%)':<15}")
            print("-" * 80)
            for _, row in df_sum.iterrows():
                # Mengambil persentase jika kolomnya ada
                pct_val = row['Persentase (%)'] if 'Persentase (%)' in df_sum.columns else '-'
                print(f"{row['Tahapan Seleksi']:<35} | {row['Jumlah Data']:<20,} | {pct_val:<15}")
            print("-" * 80)
        except Exception as e:
            print(f"Gagal membaca selection_summary.csv: {e}")
        print("=" * 80)
        
    # 2. Preview data hasil penggabungan (tweets_merged.csv)
    print_preview(
        "data/raw/tweets_merged.csv", 
        "1. PREVIEW DATA SETELAH PENGGABUNGAN (tweets_merged.csv)", 
        ["created_at", "username", "full_text"]
    )
    
    # 3. Preview data setelah hapus duplikat (tweets_no_duplicate.csv)
    print_preview(
        "data/raw/tweets_no_duplicate.csv", 
        "2. PREVIEW DATA BEBAS DUPLIKAT (tweets_no_duplicate.csv)", 
        ["created_at", "username", "full_text"]
    )
    
    # 4. Preview contoh tweet yang dibuang (tweets_removed.csv)
    print_preview(
        "data/raw/tweets_removed.csv", 
        "3. CONTOH TWEET YANG DIHAPUS/NOISE (tweets_removed.csv)", 
        ["full_text", "alasan_dihapus"]
    )
    
    # 5. Preview dataset terseleksi final (tweets_selected.csv)
    print_preview(
        "data/raw/tweets_selected.csv", 
        "4. PREVIEW DATASET TERSELEKSI AKHIR (tweets_selected.csv)", 
        ["created_at", "username", "full_text"]
    )

if __name__ == "__main__":
    main()
