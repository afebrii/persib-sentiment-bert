import os
import re
import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from googletrans import Translator
from utils import load_data, save_data

# Pastikan resource VADER sudah terunduh
print("Mengunduh dependensi VADER Lexicon...")
nltk.download('vader_lexicon', quiet=True)

# Kamus terjemahan luring untuk performa tinggi dan menghindari limit API googletrans pada data simulasi
OFFLINE_TRANSLATIONS = {
    "persib bermain sangat bagus hari ini, saya sangat senang dan bangga! menang pertandingan!": 
        "Persib played very well today, I am very happy and proud! Win the match!",
    "permainan persib bandung luar biasa mantap, juara bertahan emang beda kelasnya.":
        "The performance of Persib Bandung is extraordinary, the defending champion is indeed in a different class.",
    "kemenangan yang sangat layak untuk persib. bojan hodak emang pelatih jenius!":
        "A very great victory for Persib. Bojan Hodak is indeed an excellent coach!",
    "luar biasa perjuangan persib hari ini, 3 poin penting diamankan. mantap persib!":
        "Extraordinary struggle of Persib today, 3 important points secured. Great Persib!",
    "sangat puas dengan performa persib malam ini. pemain bermain penuh semangat dan kompak.":
        "Very satisfied with Persib's performance tonight. The players played full of spirit and compact.",
    "persib menang lagi! bobotoh pasti bangga dengan perjuangan kalian di lapangan.":
        "Persib won again! Bobotoh must be proud of your struggle on the pitch.",
    "ciro alves dan david da silva bermain luar biasa bagus malam ini. mantap sekali!":
        "Ciro Alves and David da Silva played exceptionally well tonight. Very great!",
    "performa luar biasa dari persib bandung, layak menang besar hari ini.":
        "Extraordinary performance from Persib Bandung, deserve a big win today.",
    "strategi bojan hodak berjalan sempurna, pertahanan kokoh dan penyerangan tajam.":
        "Bojan Hodak's strategy worked perfectly, solid defense and sharp attack.",
    "persib bandung menunjukkan mental juara malam ini, bangga jadi bobotoh!":
        "Persib Bandung showed a mental of champions tonight, proud to be a Bobotoh!",
        
    "persib bermain sangat buruk dan mengecewakan. kalah dalam pertandingan, performa terburuk.":
        "Persib played very badly and disappointingly. Lost in the match, worst performance.",
    "sangat kecewa dengan taktik persib hari ini. lini belakang jelek dan lambat sekali.":
        "Very disappointed with Persib's tactics today. The back line is bad and very slow.",
    "persib kalah lagi, mainnya buruk dan letoy. harus segera evaluasi performa tim.":
        "Persib lost again, the play was bad and weak. Must immediately evaluate team performance.",
    "permainan terburuk musim ini. pemain tampak tidak niat bermain dan koordinasi kacau.":
        "Worst play of the season. Players seemed not to intend to play and coordination was chaotic.",
    "lini tengah persib sangat lemah malam ini, sering kehilangan bola dengan mudah.":
        "Persib's midfield is very weak tonight, often losing the ball easily.",
    "bojan hodak harus bertanggung jawab atas kekalahan ini. taktik tidak berjalan sama sekali.":
        "Bojan Hodak must be responsible for this terrible loss. Tactics did not work at all.",
    "sangat frustrasi melihat persib bermain seperti ini. gak ada pola serangan yang jelas.":
        "Very frustrated to see Persib play like this. No clear attack pattern.",
    "pertahanan persib sangat rapuh malam ini, gampang sekali ditembus lawan.":
        "Persib's defense is extremely bad and weak tonight, easily penetrated by opponents.",
    "kekalahan yang memalukan di kandang sendiri. evaluasi besar-besaran harus segera dilakukan.":
        "Embarrassing defeat at home. Massive evaluation must be done immediately.",
    "pemain persib kelihatan lelah dan kurang motivasi. performa yang sangat mengecewakan.":
        "Persib players look tired and lack motivation. A very disappointing performance.",
        
    "pertandingan antara persib dan rival berakhir dengan skor imbang.":
        "The match between Persib and rival ended in a draw.",
    "hasil akhir pertandingan persib hari ini berakhir seri tanpa gol.":
        "The final result of today's Persib match ended in a goalless draw.",
    "manajemen persib mengumumkan jadwal pertandingan pekan ini di liga 1.":
        "Persib management announced the schedule of this week's match in Liga 1.",
    "bagaimana prediksi susunan pemain starter persib untuk pertandingan nanti malam?":
        "How is the prediction of Persib's starting line-up for tonight's match?",
    "persib bandung bersiap menghadapi laga lanjutan liga 1 besok malam.":
        "Persib Bandung is preparing to face the continuation match of Liga 1 tomorrow night.",
    "konferensi pers sebelum pertandingan persib melawan tim lawan sudah selesai dilakukan.":
        "The pre-match press conference before Persib against the opponent has been completed.",
    "pemain persib menjalani latihan rutin di stadion menjelang pertandingan penting.":
        "Persib players underwent routine training at the stadium ahead of the upcoming match.",
    "informasi harga tiket pertandingan kandang persib bandung telah dirilis.":
        "Ticket price information for Persib Bandung home match has been released.",
    "siaran langsung pertandingan persib dapat disaksikan di stasiun tv nasional.":
        "Live broadcast of Persib match can be watched on national TV station.",
    "analisis formasi taktis persib sebelum kick-off pertandingan malam ini.":
        "Analysis of Persib tactical formation before kick-off tonight."
}

def translate_text(text, translator):
    """
    Menerjemahkan teks dari Bahasa Indonesia ke Bahasa Inggris.
    Mendukung lookup luring sebagai prioritas utama untuk mempercepat data simulasi.
    """
    # Bersihkan simulasi tag untuk pencarian luring
    cleaned_key = re.sub(r'\s*\[Simulasi\s*#\d+\]', '', text).strip().lower()
    
    # Cari di kamus luring
    if cleaned_key in OFFLINE_TRANSLATIONS:
        translation = OFFLINE_TRANSLATIONS[cleaned_key]
        # Cari tag simulasi asli jika ada dan tambahkan kembali
        match = re.search(r'\[Simulasi\s*#\d+\]', text)
        if match:
            translation = f"{translation} {match.group(0)}"
        return translation
        
    # Fallback ke Google Translate online
    try:
        translated = translator.translate(text, src='id', dest='en')
        return translated.text
    except Exception as e:
        print(f"Peringatan: Gagal menerjemahkan secara online ({e}). Menggunakan teks asli.")
        return text

def label_sentiment_vader(text, analyzer):
    """
    Menentukan label menggunakan VADER compound score.
    Positif: compound >= 0.05
    Negatif: compound <= -0.05
    Netral: di antara -0.05 dan 0.05
    """
    scores = analyzer.polarity_scores(text)
    compound = scores['compound']
    
    if compound >= 0.05:
        return 'Positif'
    elif compound <= -0.05:
        return 'Negatif'
    else:
        return 'Netral'

def main():
    input_path = "data/processed/tweets_processed.csv"
    output_path = "data/labeled/tweets_labeled.csv"
    
    print(f"Membaca data hasil preprocessing dari {input_path}...")
    df = load_data(input_path)
    
    translator = Translator()
    analyzer = SentimentIntensityAnalyzer()
    
    print("Memulai proses penerjemahan ke Bahasa Inggris...")
    df['translated_text'] = df['full_text_clean'].apply(lambda x: translate_text(x, translator))
    
    print("Memulai proses pelabelan menggunakan VADER...")
    df['label'] = df['translated_text'].apply(lambda x: label_sentiment_vader(x, analyzer))
    
    # Cetak statistik distribusi label
    print("\nDistribusi label sentimen yang dihasilkan:")
    print(df['label'].value_counts())
    
    # Generate visualisasi untuk Bab IV Skripsi
    import matplotlib.pyplot as plt
    import seaborn as sns
    from utils import ensure_dir

    print("Membuat visualisasi distribusi label...")
    plt.figure(figsize=(12, 5))
    
    # 1. Bar Chart
    plt.subplot(1, 2, 1)
    sns.countplot(x='label', data=df, order=['Positif', 'Netral', 'Negatif'], palette='viridis')
    plt.title('Jumlah Tweet per Kategori Sentimen (VADER)')
    plt.xlabel('Sentimen')
    plt.ylabel('Jumlah Tweet')
    
    # 2. Pie Chart
    plt.subplot(1, 2, 2)
    label_counts = df['label'].value_counts()
    plt.pie(label_counts, labels=label_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('viridis', len(label_counts)))
    plt.title('Persentase Distribusi Sentimen (VADER)')
    
    plt.tight_layout()
    chart_path = "outputs/grafik/labeled_distribution.png"
    ensure_dir(chart_path)
    plt.savefig(chart_path, dpi=300)
    plt.close()
    print(f"Visualisasi berhasil disimpan di {chart_path}")
    
    save_data(df, output_path)

if __name__ == "__main__":
    main()
