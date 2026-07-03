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

# 1. Filter kebisingan final (final_noise_keywords)
final_noise_keywords = [
    # Kompetisi luar Liga 1
    "afc", "acl", "acltwo", "acl two",
    "champions league", "liga champions",
    "port fc", "zhejiang", "lion city",
    "asean championship", "timnasday", "timnas",

    # Promosi, tiket, streaming, giveaway
    "live streaming", "livestreaming", "link streaming",
    "streaming", "vidio platinum", "langganan paket",
    "langganan vidio", "tiket gratis", "giveaway",
    "give away", "gratis untuk kamu", "jual", "dijual",
    "for sale", "forsale", "wts", "wtb", "beli paket",
    "diskon", "promo", "voucher", "jersey", "kaos",
    "store", "merchandise", "passport planet",
    "passportplanet", "persib app",

    # Politik / sosial umum
    "jokowi", "prabowo", "gibran", "ridwan kamil",
    "dedi mulyadi", "gubernur", "wakil gubernur",
    "pilkada", "pemilu", "cagub", "politik",
    "rezim", "pdip", "gerindra", "indonesiagelap",
    "kabinet",

    # Suporter non-performa
    "steward", "pelecehan", "pemukulan", "memukul",
    "petugas keamanan", "paving blok", "polresta",
    "kronologis", "korban", "ambulance", "ambulan",
    "demo", "boikot", "rusuh", "kericuhan", "tawuran",
    "hooligan", "casuals", "casualidd", "keadilan",
    "dilarangnya suporter", "suporter tim tamu", "konvoi",
    "orang tua", "perekonomian", "singenggalberes", "tasikmalaya",

    # Pribadi / quote / umum
    "lamar", "nikah", "cewek", "pacar",
    "wilujeng enjing", "selamat pagi", "quotes",
    "motivasi", "jika kamu mencintai", "ulang tahun",
    "viral", "kulem",

    # Transfer / musim depan
    "rumor transfer", "rumours", "bursa transfer",
    "calon pemain", "rekrutan baru", "wilujeng sumping",
    "berpamitan", "pelabuhan ciro",

    # Perayaan umum / anniversary
    "anniversary", "celebration", "hari jadi persib",
    "ulang tahun persib", "selamat ulang tahun",
    "th anniversary"
]

# Daftar entitas utama Persib / lawan / pelatih / pemain
primary_entities = [
    "persib", "bobotoh", "maung bandung", "bojan hodak", "bojan", "hodak",
    # Lawan liga 1
    "persija", "persebaya", "arema", "bali united", "psm", "psis", 
    "persik", "persis", "dewa united", "borneo", "barito", "madura", 
    "persita", "semen padang", "psbs", "malut united", "pss",
    # Nama pemain persib populer
    "david da silva", "da silva", "ciro alves", "ciro", "marc klok", "beckham putra",
    "ryan kurnia", "dimas drajad", "tyronne del pino", "tyronne", "nick kuipers",
    "kevin mendoza", "teja pakualam", "dedi kusnandar", "henhen herdiana", "henhen",
    "reonaldi", "hehanusa", "rezaldi hehanussa", "rezaldi", "doni tri", "febri hariyadi"
]

# Daftar kata kunci penting untuk tweet pendek agar tidak terhapus
important_short_keywords = [
    "gol", "goal", "ft", "full time", "ht",
    "menang", "kalah", "imbang", "seri",
    "skor", "poin", "klasemen", "juara",
    "lawan", "vs", "liga",
    "persija", "persebaya", "arema", "psis",
    "pss", "persik", "persita", "psm",
    "borneo", "barito", "bali", "dewa",
    "madura", "malut", "psbs", "semen padang",
    "ciro", "david", "tyronne", "beckham",
    "bojan", "hodak"
]

def is_noise_final(text):
    text = str(text).lower()
    for keyword in final_noise_keywords:
        if keyword in text:
            return True
    return False

def is_low_information(text):
    text = str(text).lower().strip()
    words = text.split()

    if len(words) >= 5:
        return False

    for keyword in important_short_keywords:
        if keyword in text:
            return False

    return True

# Fungsi final seleksi relevansi
def is_relevant_liga1_performance(text):
    text = str(text).lower()

    # 1. Cek entitas utama Persib / lawan / pelatih / pemain
    if not any(entity in text for entity in primary_entities):
        return False

    # 2. Cek aturan khusus kata "maung" tanpa konteks Persib/bola
    if "maung" in text:
        primary_keywords = ["persib", "liga", "bojan", "pemain", "pertandingan"]
        if not any(k in text for k in primary_keywords):
            return False

    # 3. Cek filter negatif (noise final)
    if is_noise_final(text):
        return False

    # 4. Cek info minim / pendek
    if is_low_information(text):
        return False

    return True


def get_removed_reason(text):
    text = str(text).lower().strip()

    # Cek entitas utama first
    if not any(entity in text for entity in primary_entities):
        return "Tidak menyebutkan entitas utama Persib/Liga 1"

    # Cek kata "maung"
    if "maung" in text:
        primary_keywords = ["persib", "liga", "bojan", "pemain", "pertandingan"]
        if not any(k in text for k in primary_keywords):
            return "Penyebutan 'maung' tanpa konteks Persib/Liga 1"

    # Cek kategori spesifik dalam final_noise_keywords
    promosi_tiket = [
        "jual", "dijual", "for sale", "forsale", "tiket sudah bisa", "beli tiket",
        "dapatkan tiket", "pesan tiket", "persib app", "passport planet",
        "merchandise", "jersey", "store", "promo", "diskon", "voucher"
    ]
    if any(k in text for k in promosi_tiket):
        return "Promosi atau jual beli / giveaway / tiket"

    suporter_non_perf = [
        "demo ke manajemen", "massa aksi", "kericuhan", "rusuh", "steward",
        "intimidasi", "pelecehan", "korban", "ambulance", "ambulan",
        "keadilan", "casuals", "casualidd"
    ]
    if any(k in text for k in suporter_non_perf):
        return "Konten non-performa / kehidupan pribadi suporter / kericuhan / ambulance"

    politik = [
        "indonesiagelap", "rezim", "politik", "pilkada", "pemilu", "cagub",
        "ridwan kamil", "dedi mulyadi"
    ]
    if any(k in text for k in politik):
        return "Konten politik atau tokoh publik"

    luar_liga = [
        "afc", "acl", "acltwo", "acl two", "champions league", "liga champions",
        "port fc", "zhejiang", "china", "yellow dragon", "huanglong",
        "semangat biru di asia", "semangatbirudiasia"
    ]
    if any(k in text for k in luar_liga):
        return "Kompetisi di luar Liga 1 / Timnas / Piala Asia"

    quote_pribadi = [
        "lamar", "nikah", "cewek", "pacar", "wilujeng enjing", "selamat pagi bobotoh",
        "quotes", "motivasi", "jika kamu mencintai"
    ]
    if any(k in text for k in quote_pribadi):
        return "Kutipan / sapaan pribadi / non-sepak bola"

    sejarah = [
        "today years ago", "tahun yang lalu", "persib dulu baru kamu"
    ]
    if any(k in text for k in sejarah):
        return "Konten sejarah / masa lalu / throwback"

    if is_low_information(text):
        return "Tweet terlalu pendek dan informasi rendah"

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

    df_selected = df_clean[df_clean[text_column].apply(is_relevant_liga1_performance)].copy()
    df_removed = df_clean[~df_clean[text_column].apply(is_relevant_liga1_performance)].copy()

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
