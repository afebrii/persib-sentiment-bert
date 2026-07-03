import os
import pandas as pd
from pathlib import Path

# Set project root and directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
TEMP_DIR = RAW_DIR / "tweets-data"

# File outputs for selection process
MERGED_FILE = RAW_DIR / "tweets_merged.csv"
CLEAN_FILE = RAW_DIR / "tweets_no_duplicate.csv"
SELECTED_FILE = RAW_DIR / "tweets_selected.csv"
REMOVED_FILE = RAW_DIR / "tweets_removed.csv"
SELECTION_SUMMARY_FILE = RAW_DIR / "selection_summary.csv"

def is_relevant_liga1(text):
    text = str(text).lower()

    exclude_keywords = [
        "afc", "champions league", "acl", "acl two",
        "port fc", "zhejiang", "lion city",
        "piala presiden", "friendly", "uji coba",
        "jual", "diskon", "store", "jersey", "merchandise",
        "tiket konser", "giveaway"
    ]

    for keyword in exclude_keywords:
        if keyword in text:
            return False

    include_keywords = [
        "persib", "bobotoh", "maung bandung",
        "liga 1", "bri liga 1",
        "persija", "persebaya", "arema", "bali united",
        "psm", "psis", "persik", "persis", "dewa united",
        "borneo", "barito", "madura", "persita",
        "semen padang", "psbs", "malut united", "pss"
    ]

    return any(keyword in text for keyword in include_keywords)


def get_removed_reason(text):
    text = str(text).lower()

    if any(k in text for k in ["afc", "champions league", "acl", "acl two", "port fc", "zhejiang", "lion city"]):
        return "Kompetisi di luar Liga 1"

    if any(k in text for k in ["jual", "diskon", "store", "jersey", "merchandise", "giveaway"]):
        return "Promosi atau jual beli"

    if any(k in text for k in ["friendly", "uji coba", "piala presiden"]):
        return "Pertandingan di luar Liga 1"

    return "Tidak relevan dengan ruang lingkup penelitian"


def merge_csv_files():
    print("\n" + "=" * 70)
    print("MENGGABUNGKAN DAN MENYELEKSI HASIL SCRAPING")
    print("=" * 70)

    if not TEMP_DIR.exists():
        raise FileNotFoundError(f"Folder {TEMP_DIR} tidak ditemukan. Silakan jalankan scraping terlebih dahulu.")

    csv_files = list(TEMP_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError("Tidak ada file CSV hasil scraping di folder tweets-data.")

    df_list = []

    for file in csv_files:
        try:
            temp_df = pd.read_csv(file)

            if len(temp_df) > 0:
                temp_df["source_file"] = file.name
                df_list.append(temp_df)
                print(f"OK  : {file.name} ({len(temp_df)} data)")
            else:
                print(f"SKIP: {file.name} kosong")

        except pd.errors.EmptyDataError:
            print(f"SKIP: {file.name} kosong / EmptyDataError")
        except Exception as e:
            print(f"SKIP: {file.name} error: {e}")

    if not df_list:
        raise ValueError("Semua file CSV kosong. Tidak ada data yang bisa digabungkan.")

    df_merged = pd.concat(df_list, ignore_index=True)
    df_merged.to_csv(MERGED_FILE, index=False, encoding="utf-8-sig")

    jumlah_merged = len(df_merged)

    text_column = None
    for col in ["full_text", "text", "tweet"]:
        if col in df_merged.columns:
            text_column = col
            break

    if text_column is None:
        raise ValueError("Kolom teks tidak ditemukan. Cek nama kolom dataset.")

    jumlah_missing = df_merged[text_column].isna().sum()
    jumlah_duplikat = df_merged.duplicated(subset=[text_column]).sum()

    df_clean = df_merged.dropna(subset=[text_column])
    df_clean = df_clean.drop_duplicates(subset=[text_column])
    df_clean.to_csv(CLEAN_FILE, index=False, encoding="utf-8-sig")

    df_selected = df_clean[df_clean[text_column].apply(is_relevant_liga1)].copy()
    df_removed = df_clean[~df_clean[text_column].apply(is_relevant_liga1)].copy()

    df_removed["alasan_dihapus"] = df_removed[text_column].apply(get_removed_reason)

    df_selected.to_csv(SELECTED_FILE, index=False, encoding="utf-8-sig")
    df_removed.to_csv(REMOVED_FILE, index=False, encoding="utf-8-sig")

    # Hitung persentase relatif terhadap hasil pengumpulan data awal
    pct_merged = 100.0
    pct_duplikat = (jumlah_duplikat / jumlah_merged * 100) if jumlah_merged > 0 else 0
    pct_missing = (jumlah_missing / jumlah_merged * 100) if jumlah_merged > 0 else 0
    pct_removed = (len(df_removed) / jumlah_merged * 100) if jumlah_merged > 0 else 0
    pct_selected = (len(df_selected) / jumlah_merged * 100) if jumlah_merged > 0 else 0

    summary = pd.DataFrame([
        {"Tahapan Seleksi": "Hasil pengumpulan data", "Jumlah Data": jumlah_merged, "Persentase (%)": f"{pct_merged:.2f}%"},
        {"Tahapan Seleksi": "Setelah penggabungan dataset", "Jumlah Data": jumlah_merged, "Persentase (%)": f"{pct_merged:.2f}%"},
        {"Tahapan Seleksi": "Data duplikat", "Jumlah Data": jumlah_duplikat, "Persentase (%)": f"{pct_duplikat:.2f}%"},
        {"Tahapan Seleksi": "Missing value", "Jumlah Data": jumlah_missing, "Persentase (%)": f"{pct_missing:.2f}%"},
        {"Tahapan Seleksi": "Tweet tidak relevan", "Jumlah Data": len(df_removed), "Persentase (%)": f"{pct_removed:.2f}%"},
        {"Tahapan Seleksi": "Dataset akhir hasil seleksi", "Jumlah Data": len(df_selected), "Persentase (%)": f"{pct_selected:.2f}%"},
    ])

    summary.to_csv(SELECTION_SUMMARY_FILE, index=False, encoding="utf-8-sig")

    print("\nRINGKASAN SELEKSI DATA")
    print(summary.to_string(index=False))

    print("\nFile hasil seleksi disimpan:")
    print("1.", MERGED_FILE)
    print("2.", CLEAN_FILE)
    print("3.", REMOVED_FILE)
    print("4.", SELECTED_FILE)
    print("5.", SELECTION_SUMMARY_FILE)

if __name__ == "__main__":
    merge_csv_files()
