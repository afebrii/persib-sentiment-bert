import os
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from utils import ensure_dir

# List of common Indonesian stopwords to filter out from the word cloud
INDONESIAN_STOPWORDS = {
    'yang', 'dan', 'di', 'ke', 'dari', 'ini', 'itu', 'untuk', 'dengan', 'adalah',
    'yaitu', 'ada', 'bisa', 'sudah', 'udh', 'udah', 'aja', 'saja', 'ga', 'gk', 'gak',
    'tidak', 'saya', 'kami', 'mereka', 'dia', 'kamu', 'kita', 'juga', 'tapi', 'tp',
    'kalo', 'kalau', 'akan', 'mau', 'ingin', 'oleh', 'karena', 'buat', 'pada', 'atau',
    'lah', 'pun', 'malah', 'kok', 'sih', 'deh', 'dong', 'pas', 'saat', 'lagi', 'jadi',
    'banyak', 'memang', 'emang', 'hal', 'serta', 'tersebut', 'terhadap', 'bagi',
    'tentang', 'seperti', 'melalui', 'secara', 'sehingga', 'namun', 'tetapi', 'jika',
    'bila', 'sementara', 'melainkan', 'yakni', 'supaya', 'agar', 'maupun', 'walaupun',
    'meskipun', 'kendati', 'demikian', 'bahwa', 'sebab', 'sangat', 'luar', 'biasa',
    'kali', 'kok', 'sih', 'telah', 'yaitu', 'yakni', 'tersebut', 'amat', 'apakah', 'atau',
    'bagaikan', 'bagaimana', 'bagaimanakah', 'bagi', 'bahkan', 'bahwa', 'bahwasanya',
    'sebagai', 'sebagaimana', 'sebanyak', 'sebelum', 'sebelumnya', 'sebenarnya',
    'seberapa', 'sebelum', 'sedang', 'sedangkan', 'sedikit', 'segala', 'sehingga',
    'sejak', 'sejenak', 'sejumlah', 'sekadar', 'seketika', 'sekali', 'sekalian',
    'sekaligus', 'sekalipun', 'sekarang', 'sekitar', 'sekitarnya', 'sela', 'selain',
    'selaku', 'selalu', 'selama', 'selamanya', 'selamat', 'selanjutnya', 'seluruh',
    'seluruhnya', 'sementara', 'semesta', 'semua', 'semuanya', 'semula', 'sendiri',
    'sendirinya', 'seolah', 'seolah-olah', 'seorang', 'sepanjang', 'sepantasnya',
    'sepantasnyalah', 'seperti', 'sepertinya', 'sepihak', 'sering', 'seringnya',
    'serta', 'serupa', 'sesaat', 'sesama', 'sesampai', 'sesudah', 'sesudahnya',
    'sesuai', 'sesuainyalah', 'sesuatu', 'sesuatunya', 'sesudah', 'sesudahnya',
    'setelah', 'setempat', 'setengah', 'seterusnya', 'setiap', 'setidaknya',
    'setidak-tidaknya', 'setiba', 'setibanya', 'setinggi', 'seusai', 'sewaktu',
    'siap', 'siapa', 'siapakah', 'siapapun', 'sini', 'sinilah', 'suatu', 'sudah',
    'sudahkah', 'sudahlah', 'supaya', 'tadi', 'tadinya', 'tahu', 'tak', 'tanpa',
    'tanya', 'tanyakan', 'tanyakah', 'tanyalah', 'tapi', 'tegas', 'tegasnya',
    'telah', 'tempat', 'tentang', 'tentu', 'tentulah', 'tentunya', 'tepat', 'terakhir',
    'terasa', 'terbanyak', 'terlebih', 'terlihat', 'termasuk', 'ternyata', 'tersedia',
    'tersebut', 'tersebutlah', 'tertentu', 'tertuju', 'terus', 'terutama', 'tetap',
    'tetapi', 'tiap', 'tiada', 'tiadakah', 'tiadalah', 'tiap-tiap', 'tidak', 'tidakkah',
    'tidaklah', 'toh', 'tunjuk', 'tunjukkan', 'tunjuklah', 'tunjuknya', 'turut',
    'untuk', 'untuklah', 'untung', 'untunglah', 'waduh', 'wah', 'wahai', 'walau',
    'walaupun', 'wong', 'ya', 'yaitu', 'yakni', 'yang'
}

def generate_wordcloud(text, title, output_path):
    """Generates and saves a word cloud image."""
    print(f"Generating word cloud: {title} -> {output_path}...")
    
    # Custom stopword removal
    words = [word for word in str(text).split() if word.lower() not in INDONESIAN_STOPWORDS]
    filtered_text = " ".join(words)
    
    # Ensure there is text to display
    if not filtered_text.strip():
        print(f"Warning: No words left after filtering stopwords for {title}.")
        filtered_text = "Persib Bandung"

    wordcloud = WordCloud(
        width=1200,
        height=600,
        background_color="white",
        colormap="viridis",
        max_words=200,
        collocations=False  # Avoid duplicate phrases
    ).generate(filtered_text)

    plt.figure(figsize=(15, 7.5))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title(title, fontsize=20, pad=20)
    plt.tight_layout(pad=0)
    
    ensure_dir(output_path)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Word cloud successfully saved to {output_path}")

def main():
    # Try finding the datasets
    processed_path = "data/processed/tweets_processed.csv"
    prelabeling_path = "tweets_final_prelabeling.csv"
    
    df = None
    dataset_name = ""
    
    if os.path.exists(processed_path):
        print(f"Using processed dataset: {processed_path}")
        df = pd.read_csv(processed_path)
        dataset_name = "Processed Dataset"
    elif os.path.exists(prelabeling_path):
        print(f"Using prelabeling dataset: {prelabeling_path}")
        df = pd.read_csv(prelabeling_path)
        dataset_name = "Prelabeling Dataset"
    else:
        print("Error: No dataset CSV files found!")
        return

    # Check for column 'full_text_clean'
    if "full_text_clean" not in df.columns:
        print("Error: Column 'full_text_clean' not found in dataset!")
        # Fallback to cleaned_text or full_text if available
        if "cleaned_text" in df.columns:
            df["full_text_clean"] = df["cleaned_text"]
        elif "full_text" in df.columns:
            df["full_text_clean"] = df["full_text"]
        else:
            print("Error: No text column found!")
            return

    # Combine all tweets
    all_text = " ".join(df["full_text_clean"].astype(str))
    
    # Generate overall word cloud
    overall_output = "outputs/grafik/wordcloud_persib_overall.png"
    generate_wordcloud(all_text, f"Word Cloud - Keseluruhan Dataset Tweet Persib ({dataset_name})", overall_output)

if __name__ == "__main__":
    main()
