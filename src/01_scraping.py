import os
import subprocess
import time
from pathlib import Path
from getpass import getpass

import pandas as pd


# =========================
# KONFIGURASI SCRAPING
# =========================

# SINCE = "2024-08-01"
# UNTIL = "2025-05-15"
# LIMIT_PER_QUERY = 500

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DIR = PROJECT_ROOT / "data" / "raw"
TEMP_DIR = RAW_DIR / "tweets-data"
OUTPUT_FILE = RAW_DIR / "tweets_raw.csv"

RAW_DIR.mkdir(parents=True, exist_ok=True)
TEMP_DIR.mkdir(parents=True, exist_ok=True)

LIMIT_PER_QUERY = 500

periods = [
    ("2024-08-01", "2024-10-31"),
    ("2024-11-01", "2025-01-31"),
    ("2025-02-01", "2025-03-31"),
    ("2025-04-01", "2025-05-15"),
]

queries = [
    # Query umum
    "Persib",
    "Persib Bandung",
    "Bobotoh",
    "Maung Bandung",
    "#Persib",
    "#Bobotoh",
    "#PersibDay",
    "#PersibJuara",

    # Query pertandingan Liga 1
    "Persib Persija",
    "Persib Persebaya",
    "Persib Arema",
    "Persib Bali United",
    "Persib PSM",
    "Persib PSIS",
    "Persib Persik",
    "Persib Persis",
    "Persib Dewa United",
    "Persib Borneo",
    "Persib Barito",
    "Persib Madura",
    "Persib Persita",
    "Persib Semen Padang",
    "Persib PSBS",
    "Persib Malut United",
    "Persib PSS",
]


def run_command_realtime(command: str, cwd: Path) -> int:
    process = subprocess.Popen(
        command,
        shell=True,
        cwd=str(cwd),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        encoding="utf-8",
        errors="replace",
    )

    for line in iter(process.stdout.readline, ""):
        print(line, end="")

    process.wait()
    return process.returncode


def count_csv_rows(file_path: Path) -> int:
    if not file_path.exists() or file_path.stat().st_size == 0:
        return 0

    try:
        df = pd.read_csv(file_path)
        return len(df)
    except pd.errors.EmptyDataError:
        return 0
    except Exception:
        return 0


def load_env():
    """
    Membaca variabel lingkungan dari file .env secara manual jika tersedia.
    """
    env_path = PROJECT_ROOT / ".env"
    if env_path.exists():
        with open(env_path, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, val = line.split("=", 1)
                    os.environ[key.strip()] = val.strip().strip('"').strip("'")

def make_safe_filename(keyword: str, since: str, until: str) -> str:
    safe_keyword = (
        keyword.lower()
        .replace("#", "hashtag_")
        .replace(" ", "_")
        .replace("/", "_")
    )
    return f"{safe_keyword}_{since}_to_{until}.csv"


def scraping():
    print("=" * 70)
    print("SCRAPING DATA X/TWITTER MENGGUNAKAN TWEET HARVEST")
    print("=" * 70)

    load_env()
    auth_token = os.getenv("TWITTER_AUTH_TOKEN")

    if auth_token:
        print("Menggunakan auth_token dari file .env...")
    else:
        auth_token = getpass("Masukkan auth_token X: ")

    summary = []
    total_process = len(queries) * len(periods)
    process_index = 1

    for keyword in queries:
        for since, until in periods:
            filename = make_safe_filename(keyword, since, until)
            # Dihapus lang:id agar terhindar dari bug indeks kosong Twitter pada pencarian lama
            search_query = f'{keyword} since:{since} until:{until}'
            output_path = TEMP_DIR / filename

            print("\n" + "=" * 70)
            print(f"[{process_index}/{total_process}] Crawling keyword : {keyword}")
            print(f"Periode : {since} s.d. {until}")
            print(f"Query   : {search_query}")
            print(f"Output  : {output_path}")
            print("=" * 70)

            command = (
                f'npx --yes tweet-harvest@2.7.1 '
                f'-o "{filename}" '
                f'-s "{search_query}" '
                f'-l {LIMIT_PER_QUERY} '
                f'--token "{auth_token}"'
            )

            start_time = time.time()
            return_code = run_command_realtime(command, cwd=RAW_DIR)

            elapsed_time = round(time.time() - start_time, 2)
            jumlah_tweet = count_csv_rows(output_path)

            summary.append(
                {
                    "keyword": keyword,
                    "periode_awal": since,
                    "periode_akhir": until,
                    "filename": filename,
                    "jumlah_tweet": jumlah_tweet,
                    "status_code": return_code,
                    "waktu_detik": elapsed_time,
                }
            )

            print("-" * 70)
            print(f"Selesai crawling : {keyword}")
            print(f"Periode          : {since} - {until}")
            print(f"Jumlah tweet     : {jumlah_tweet}")
            print(f"Waktu            : {elapsed_time} detik")
            print("-" * 70)

            process_index += 1

    summary_df = pd.DataFrame(summary)

    print("\n" + "=" * 70)
    print("RINGKASAN HASIL SCRAPING")
    print("=" * 70)
    print(summary_df)
    print(f"\nTotal tweet sebelum digabung: {summary_df['jumlah_tweet'].sum()}")

    summary_df.to_csv(RAW_DIR / "scraping_summary.csv", index=False, encoding="utf-8-sig")





def run():
    scraping()


if __name__ == "__main__":
    run()