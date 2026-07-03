Tambahkan filter seleksi data ini supaya tweet yang masuk benar-benar membahas performa Persib di Liga 1, bukan sekadar mengandung kata Persib/Bobotoh.

1. Filter kompetisi luar Liga 1
outside_competition_keywords = [
    "afc",
    "acl",
    "acl two",
    "afc champions league",
    "champions league two",
    "port fc",
    "zhejiang",
    "lion city",
    "piala presiden",
    "friendly match",
    "uji coba",
]
2. Filter promosi / jual beli
promotion_keywords = [
    "jual",
    "dijual",
    "diskon",
    "promo",
    "merchandise",
    "jersey",
    "store",
    "official store",
    "giveaway",
    "voucher",
    "tiket sudah bisa",
    "beli tiket",
    "memberSIB",
    "persib app",
]
3. Filter konten viral/non-performa
non_performance_keywords = [
    "lamar",
    "cewek",
    "nikah",
    "pacar",
    "viral",
    "ulang tahun",
    "ultah",
    "konser",
    "nonton bareng film",
    "war tiket",
    "hadiah",
]
4. Filter rumor transfer / musim depan
transfer_rumor_keywords = [
    "rumor transfer",
    "calon pemain",
    "musim depan",
    "resmi bergabung",
    "dikontrak",
    "perpanjang kontrak",
    "bursa transfer",
]
5. Filter tweet terlalu pendek
def is_too_short(text):
    words = str(text).split()
    return len(words) < 5
6. Filter tweet hanya hashtag/nama klub
low_information_keywords = [
    "persib",
    "persib bandung",
    "bobotoh",
    "maung bandung",
    "persibday",
    "persib juara",
    "wearepersib",
]

Gunakan seperti ini:

def is_low_information(text):
    text = str(text).lower().strip()
    return text in low_information_keywords
Fungsi final seleksi relevansi
def is_relevant_liga1_performance(text):
    text = str(text).lower()

    negative_filters = (
        outside_competition_keywords
        + promotion_keywords
        + non_performance_keywords
        + transfer_rumor_keywords
    )

    if any(keyword in text for keyword in negative_filters):
        return False

    if is_too_short(text):
        return False

    if is_low_information(text):
        return False

    return True
Alasan filter ini lebih baik

Filter ini tidak terlalu ketat, karena tidak mewajibkan tweet mengandung kata seperti “menang”, “gol”, atau “klasemen”. Jadi tweet seperti:

Bojan Hodak salah melakukan pergantian pemain.

tetap bisa masuk karena relevan dengan performa, meskipun tidak mengandung kata “menang” atau “gol”.

Setelah filter ini dijalankan, lakukan preprocessing ulang dari tweets_selected.csv.

Jenis noise yang masih saya temukan
1. Kehidupan pribadi Bobotoh ❌

Contoh:

Bobotoh Persib yang lagi viral lamar cewek...

Wilujeng enjing Bobotoh, kumaha kulemna?

Ini tidak membahas performa tim.

Saya sarankan hapus.

2. Quotes yang memakai hashtag Persib ❌

Contoh:

Jika kamu mencintai seseorang... #PersibDay

Ini tidak ada hubungan dengan sepak bola.

Hapus.

3. Fashion / Casual Bobotoh ❌

Contoh:

Bobotoh Casuals...

Ini membahas komunitas atau gaya berpakaian, bukan performa Persib.

Hapus.

4. Link streaming ⚠️

Contoh:

Link Live Streaming Persib vs Bali United...

Menurut saya ini tidak mengandung opini.

Ada dua pilihan:

jika tujuan penelitian adalah semua percakapan terkait pertandingan, boleh dipertahankan (akan cenderung berlabel netral),
jika tujuan penelitian adalah analisis sentimen terhadap performa, lebih baik dihapus.

Saya cenderung memilih dihapus.

5. Ajakan nobar ⚠️

Contoh:

Hayu nobar Persib vs Persija.

Tidak membahas performa.

Saya sarankan hapus.

6. Jadwal pertandingan ⚠️

Contoh:

Jadwal Liga 1 Pekan 19...

Ini hanya informasi.

Kalau Anda ingin fokus pada sentimen terhadap performa, saya lebih menyarankan hapus.

7. Starting XI ⚠️

Contoh:

Starting XI Persib...

Menurut saya ini masih boleh dipertahankan karena sering memicu opini dan berkaitan dengan strategi pertandingan.

8. Link berita

Misalnya:

Tribunnews...

Kalau isi tweet hanya judul berita + link tanpa opini, saya menyarankan hapus.

Yang menurut saya sangat relevan

Ini justru sangat bagus.

Misalnya:

✅

Persib menang...

✅

Bojan Hodak...

✅

Ryan Kurnia...

✅

Persib vs Persija...

✅

Klasemen Liga 1...

✅

Cedera pemain...

✅

Hukuman PSSI...

✅

Statistik pertandingan...

Semua ini saya pertahankan.

Filter tambahan yang saya rekomendasikan

Saya akan menambahkan kategori berikut.

noise_keywords = [
    "lamar",
    "nikah",
    "pacar",
    "viral",
    "quotes",
    "wilujeng enjing",
    "selamat pagi bobotoh",
    "casuals",
]
streaming_keywords = [
    "live streaming",
    "link streaming",
    "siaran langsung",
]
schedule_keywords = [
    "jadwal",
    "kick off",
    "jam 19.00",
]
nobar_keywords = [
    "nobar",
    "ayo nobar",
]
quote_keywords = [
    "jika kamu mencintai",
    "kata kata",
    "motivasi",
]
Saya juga menemukan satu hal yang menurut saya perlu diperbaiki

Tweet seperti ini

Hoshi org bandung soalnya maung

Menurut saya tidak relevan.

Karena hanya menyebut

maung

Tetapi bukan membahas Persib.

Kalau hanya mengandung

maung

tanpa

persib
liga
bojan
pemain
pertandingan

↓

hapus.

Rekomendasi terbesar saya

Kalau saya menjadi pembimbing Anda, saya tidak akan lagi menambah banyak filter berbasis kata satu per satu, karena lama-kelamaan akan sulit dipelihara.

Sebagai gantinya, saya akan membuat aturan relevansi seperti berikut:

Tweet harus mengandung minimal satu entitas utama Persib, misalnya:
Persib,
Bobotoh,
Maung Bandung,
nama pemain,
Bojan Hodak,
nama lawan di Liga 1.
Dan tidak boleh termasuk kategori yang jelas bukan analisis performa, seperti:
promosi,
kehidupan pribadi suporter,
kutipan motivasi,
link streaming,
jadwal tanpa opini,
ajakan nobar,
fashion atau komunitas.

Dengan pendekatan ini, saya memperkirakan dataset Anda akan berkurang dari 4.493 menjadi sekitar 3.900–4.100 tweet, tetapi kualitasnya akan meningkat signifikan. Dataset dengan sekitar 4.000 tweet yang benar-benar relevan menurut saya lebih kuat untuk penelitian analisis sentimen dibanding mempertahankan hampir 4.500 tweet yang masih mengandung 10–15% noise. Ini juga akan membuat hasil pelabelan dan fine-tuning IndoBERT lebih representatif terhadap tujuan penelitian Anda.

Secara kasar dari sampel yang saya cek, dataset ini sudah sekitar 85–90% relevan, tetapi masih ada sekitar 10–15% data yang berpotensi noise / kurang sesuai konteks performa Persib di Liga 1.

Jenis noise yang masih muncul

Beberapa contoh pola yang masih saya temukan:

Konten Bobotoh yang tidak membahas performa tim
Contoh seperti cerita Bobotoh, aksi komunitas, ambulans, korban, keadilan, dan gerakan suporter. Ini memang mengandung kata Bobotoh/Persib, tetapi tidak membahas performa Persib di Liga 1.
Konten politik atau tokoh publik
Contoh seperti pembahasan Ridwan Kamil, cagub, pilkada, atau politik. Ini sebaiknya dihapus karena tidak berkaitan dengan performa tim.
Konten tiket, jual beli, promo, atau merchandise
Contoh seperti wts tiket, jual tiket, beli tiket, jersey, store, dan promosi lain. Ini bukan opini terhadap performa Persib.
Konten kompetisi di luar Liga 1
Masih ada sedikit data yang mengarah ke pertandingan di luar Liga 1 atau konteks non-Liga 1.
Tweet terlalu pendek atau informasi rendah
Contoh seperti hanya berisi full time persibday wearepersib, ht komentarna bobotoh, atau hashtag saja. Data seperti ini kurang bermakna untuk analisis sentimen.
Transfer / kontrak / musim depan
Beberapa tweet membahas pemain musim depan, kontrak, atau transfer. Kalau fokus penelitian Anda adalah performa Persib pada Liga 1 2024/2025, bagian ini lebih baik dihapus.
Filter tambahan yang saya sarankan

Gunakan filter tambahan ini di tahap seleksi data, lalu setelah itu jalankan preprocessing ulang.

outside_competition_keywords = [
    "afc",
    "acl",
    "champions league",
    "acl two",
    "port fc",
    "zhejiang",
    "lion city",
    "pfcvprsb",
    "groundn stove",
    "stove league",
    "k league",
    "kleague"
]

promotion_keywords = [
    "wts",
    "wtb",
    "jual",
    "dijual",
    "ready tiket",
    "zonauang",
    "promo",
    "diskon",
    "merchandise",
    "jersey",
    "store",
    "voucher",
    "giveaway",
    "nazar",
    "bagibagi",
    "bagi bagi",
    "rezeki",
    "passport planet",
    "planet persib"
]

streaming_nobar_keywords = [
    "live streaming",
    "link streaming",
    "streaming",
    "siaran langsung",
    "nobar",
    "nonbar",
    "nonton bareng"
]

politic_keywords = [
    "ridwan kamil",
    "cagub",
    "pilkada",
    "politik",
    "elit politik",
    "pemilu",
    "gerindra",
    "pdip",
    "jabatan",
    " rk "
]

supporter_non_performance_keywords = [
    "lamar",
    "nikah",
    "cewek",
    "pacar",
    "viral",
    "wilujeng enjing",
    "kulem",
    "quotes",
    "motivasi",
    "casualidd",
    "casuals",
    "ambulance",
    "ambulan",
    "dana terkumpul",
    "korban",
    "kronologis",
    "keadilan",
    "pelecehan",
    "penyerangan steward",
    "steward",
    "intimidasi",
    "hiatus biru",
    "northernwall",
    "hooligan",
    "tawuran",
    "kericuhan",
    "rusuh",
    "boikot",
    "massa aksi",
    "freepalestine"
]

transfer_keywords = [
    "transfer",
    "rumor transfer",
    "calon pemain",
    "musim depan",
    "dikontrak",
    "perpanjang kontrak",
    "wilujeng sumping"
]

history_noise_keywords = [
    "today years ago",
    "tahun yang lalu",
    "mengenang",
    "forever persib",
    "persib dulu baru kamu",
    "bangunan bersejarah"
]

Lalu gunakan fungsi seleksi seperti ini:

def is_noise(text):
    text = str(text).lower()

    noise_keywords = (
        outside_competition_keywords
        + promotion_keywords
        + streaming_nobar_keywords
        + politic_keywords
        + supporter_non_performance_keywords
        + transfer_keywords
        + history_noise_keywords
    )

    if any(keyword in text for keyword in noise_keywords):
        return True

    return False

Tambahkan juga filter untuk teks yang terlalu pendek, tetapi jangan terlalu ketat:

def is_too_short(text):
    text = str(text).strip()
    words = text.split()

    if len(words) < 4:
        return True

    return False

Kemudian:

df = df[~df["full_text_clean"].apply(is_noise)]
df = df[~df["full_text_clean"].apply(is_too_short)]
Catatan penting

Saya tidak menyarankan menghapus semua tweet jadwal, lineup, starting XI, atau informasi pertandingan, karena data seperti itu masih bisa menjadi kelas netral. Contoh seperti ini masih boleh dipertahankan:

lineup persib lawan psm
persib akan menghadapi pss sleman
kick off persib melawan persija
starting xi persib

Data seperti ini tidak mengandung sentimen kuat, tetapi tetap relevan dengan pertandingan Liga 1 dan bisa berguna untuk label netral.

Kesimpulan saya

Dataset Anda sekarang sudah cukup baik, tetapi belum ideal untuk langsung dilabeli. Saya menyarankan lakukan satu kali seleksi tambahan dengan filter di atas. Kemungkinan data akan turun dari 3.981 menjadi sekitar 3.700–3.850 tweet, tetapi kualitasnya akan jauh lebih baik dan lebih sesuai dengan fokus skripsi.

Setelah filter tambahan ini diterapkan, jalankan ulang:

Seleksi Data
↓
Preprocessing
↓
Cek sampel 100 data
↓
Pelabelan

Kalau dari 100 sampel acak nanti hanya tersisa 3–5 tweet noise, dataset sudah layak masuk ke tahap pelabelan.


Menurut saya, dataset ini sudah jauh lebih bersih dibanding sebelumnya, tetapi masih ada sedikit noise. Tidak sebanyak sebelumnya. Perkiraan saya, noise yang masih tersisa sekitar ±3–5% atau kurang lebih 150 data kandidat noise yang perlu dicek/dihapus.

Jenis noise yang masih muncul
1. Konten Bobotoh yang tidak membahas performa Persib

Contoh pola:

dari bobotoh adalah dari tasikmalaya ... tidak mempunyai orang tua ... perekonomian kakaknya

Ini mengandung kata Bobotoh, tetapi tidak membahas pertandingan, pemain, pelatih, hasil, atau performa Persib.

Sebaiknya dihapus.

2. Konten jual beli, tiket, merchandise, dan promosi

Contoh pola:

for sale klik here persib... kaos...

dapatkan tiketnya sekarang di Persib App

Kalau hanya informasi tiket/promosi, menurut saya tidak perlu masuk dataset analisis sentimen performa.

Sebaiknya dihapus.

3. Konten politik atau tokoh publik

Contoh pola:

kata buat RK Bobotoh tulen

Dedi Mulyadi konvoi bareng Bobotoh...

Ini lebih membahas tokoh publik/perayaan/politik, bukan performa Persib di Liga 1.

Sebaiknya dihapus.

4. Kompetisi di luar Liga 1 / konteks Asia / Timnas

Masih ada beberapa tweet seperti:

semangat biru di asia

Huanglong Sports Center

timnasday

Karena judul penelitian Anda fokus ke Liga 1 2024/2025, tweet seperti ini sebaiknya dihapus jika konteks utamanya bukan pertandingan Liga 1.

5. Tweet terlalu pendek dan informasi rendah

Contoh:

persib bandung

enjoy point bobotoh

area bobotoh

ht komentarna bobotoh

Data seperti ini terlalu pendek dan tidak cukup menjelaskan opini atau konteks performa.

Sebaiknya dihapus.

Tapi jangan hapus semua tweet pendek

Beberapa tweet pendek tetap relevan, misalnya:

ft persib barito

gol ciro persib borneo

lineup persib lawan psm

Itu masih berhubungan dengan pertandingan, jadi boleh dipertahankan sebagai data netral atau positif/negatif tergantung konteks.

Jadi filter pendeknya jangan asal len(words) < 5, tetapi harus dicek apakah tweet pendek itu masih mengandung konteks pertandingan.

Filter tambahan terakhir yang saya sarankan

Gunakan filter ini untuk membersihkan sisa noise.

noise_keywords_final = [
    # Promosi, tiket, merchandise
    "wts", "wtb", "for sale", "jual", "dijual",
    "ready tiket", "beli tiket", "dapatkan tiket",
    "pesan tiket", "tiketnya sekarang",
    "kaos", "tshirt", "forsale",
    "merchandise", "jersey", "store",
    "promo", "diskon", "voucher", "giveaway",
    "give away", "games fantasib", "prediksib",

    # Konten suporter non-performa
    "orang tua", "perekonomian", "singenggalberes",
    "pemukulan suporter", "memukul panitia",
    "paving blok", "petugas keamanan", "aparat polresta",
    "steward", "intimidasi", "pelecehan",
    "keadilan", "massa aksi", "korban",
    "ambulance", "ambulan", "kronologis",
    "bantu bobotoh", "kawalsampaibebas",
    "casualidd", "casuals",

    # Politik / tokoh publik
    "ridwan kamil", "rk", "dedi mulyadi",
    "gubernur", "wakil gubernur",
    "cagub", "pilkada", "pemilu",
    "politik", "gerindra", "pdip",
    "jokowi", "walikota", "prabowo", "gibran",

    # Kompetisi luar Liga 1 / Timnas / Asia
    "afc champions", "champions league",
    "semangatbirudiasia", "huanglong",
    "zhejiang", "port fc", "lion city",
    "piala presiden", "asean championship",
    "piala aff", "timnasday", "kualifikasi",

    # Quote / pribadi / non sepak bola
    "selamat pagi bobotoh", "wilujeng enjing",
    "kulem", "lamar", "nikah", "cewek",
    "pacar", "quotes", "motivasi",
    "jika kamu mencintai",

    # Transfer / rumor
    "rumours", "rumor transfer",
    "calon pemain", "bursa transfer",
    "rekrutan baru", "wilujeng sumping",

    # Sejarah / umum
    "today years ago", "tahun yang lalu",
    "pssi didirikan", "persib dulu baru kamu"
]

Lalu tambahkan fungsi berikut:

def is_noise_final(text):
    text = str(text).lower()

    for keyword in noise_keywords_final:
        if keyword in text:
            return True

    return False

Untuk tweet pendek, gunakan filter yang lebih aman:

important_short_keywords = [
    "gol", "goal", "ft", "full time", "ht",
    "lineup", "starting", "skor",
    "menang", "kalah", "imbang", "seri",
    "poin", "juara", "liga",
    "persib lawan", "vs",
    "arema", "psm", "psis", "pss",
    "persik", "persita", "persija",
    "persis", "dewa", "madura",
    "bali", "persebaya", "malut",
    "borneo", "barito", "semen padang"
]

def is_low_information(text):
    text = str(text).lower().strip()
    words = text.split()

    if len(words) >= 5:
        return False

    for keyword in important_short_keywords:
        if keyword in text:
            return False

    return True

Lalu jalankan:

df = df[~df["full_text_clean"].apply(is_noise_final)]
df = df[~df["full_text_clean"].apply(is_low_information)]
Kesimpulan saya

Dataset Anda sudah layak mendekati tahap pelabelan, tetapi sebaiknya lakukan satu kali filter final lagi. Setelah filter ini, kemungkinan data akan turun dari 3.949 menjadi sekitar 3.750–3.850 tweet.

Menurut saya itu lebih bagus. Lebih baik dataset sedikit berkurang tetapi benar-benar relevan dengan:

performa Persib pada Liga 1 2024/2025

Kesimpulan saya: masih ada noise, tetapi sudah jauh berkurang. Dataset ini sudah cukup baik, namun belum sepenuhnya bersih untuk langsung masuk pelabelan. Dari pengecekan pola dan sampel, kandidat noise kira-kira masih sekitar 5–8%. Kalau Anda juga ingin menghapus tweet seperti link streaming, nobar, dan tiket, noise yang perlu dibuang bisa mendekati 10–11%.

Temuan utama

Saya menemukan beberapa hal yang masih perlu dibersihkan:

Temuan	Jumlah Perkiraan
Data kosong setelah preprocessing	1
Duplikat berdasarkan full_text_clean	57
Kandidat noise kuat	±269
Kandidat noise jika streaming/nobar ikut dihapus	±451

Jadi, menurut saya jangan langsung ke pelabelan dulu. Lakukan filter final ringan dulu.

Contoh noise yang masih ada
1. Terlalu pendek / informasi rendah

Contoh:

bobotoh

persib bandung

persibday

Ini tidak cukup untuk dianalisis sentimennya.

2. Kompetisi luar Liga 1

Contoh:

terimakasih kepada bobotoh yang sudah mendukung perjuangan persib di negeri china ... acltwo

jadwal drawing persib bandung di acl ...

Karena penelitian Anda fokus pada Liga 1 2024/2025, data seperti ini sebaiknya dihapus.

3. Konten politik / sosial non-pertandingan

Contoh:

indonesiagelap guys musuh kita bukan bobotoh tapi rezim

Ini bukan pembahasan performa Persib.

4. Konten suporter non-performa

Contoh:

bobotoh tengah merayakan hari jadi persib bandung...

para bobotoh melakukan demo ke manajemen persib

Kalau tidak membahas performa pertandingan, pemain, pelatih, hasil, atau klasemen, lebih baik dihapus.

5. Link streaming / nobar / tiket

Contoh:

link live streaming persib bandung lawan psbs biak...

tiket pertandingan sudah bisa didapatkan di persib app...

Ini memang terkait pertandingan, tetapi lebih bersifat informasi layanan, bukan opini terhadap performa. Menurut saya, untuk penelitian sentimen terhadap performa, lebih baik dihapus.

Filter final yang saya sarankan

Tambahkan filter ini sebelum masuk pelabelan.

final_noise_keywords = [
    # kompetisi luar Liga 1
    "afc", "acl", "acltwo", "acl two",
    "champions league", "liga champions",
    "port fc", "zhejiang", "china",
    "yellow dragon", "huanglong",
    "semangat biru di asia", "semangatbirudiasia",

    # politik / sosial umum
    "indonesiagelap", "rezim", "politik",
    "pilkada", "pemilu", "cagub",
    "ridwan kamil", "dedi mulyadi",

    # promosi / tiket / merchandise
    "jual", "dijual", "for sale", "forsale",
    "tiket sudah bisa", "beli tiket",
    "dapatkan tiket", "pesan tiket",
    "persib app", "passport planet",
    "merchandise", "jersey", "store",
    "promo", "diskon", "voucher",

    # streaming / nobar
    "link live streaming", "live streaming",
    "link streaming", "siaran langsung",
    "nobar", "nonbar", "nonton bareng",

    # konten suporter non-performa
    "demo ke manajemen", "massa aksi",
    "kericuhan", "rusuh", "steward",
    "intimidasi", "pelecehan", "korban",
    "ambulance", "ambulan",
    "keadilan", "casuals", "casualidd",

    # konten pribadi / quote / tidak relevan
    "lamar", "nikah", "cewek", "pacar",
    "wilujeng enjing", "selamat pagi bobotoh",
    "quotes", "motivasi",
    "jika kamu mencintai",

    # sejarah / umum
    "today years ago", "tahun yang lalu",
    "persib dulu baru kamu"
]

Kemudian gunakan fungsi ini:

def is_noise_final(text):
    text = str(text).lower()

    for keyword in final_noise_keywords:
        if keyword in text:
            return True

    return False

Tambahkan juga filter data kosong dan duplikat:

df = df.dropna(subset=["full_text_clean"])
df = df[df["full_text_clean"].str.strip() != ""]
df = df.drop_duplicates(subset=["full_text_clean"])

Untuk tweet pendek, gunakan filter yang aman:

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

def is_low_information(text):
    text = str(text).lower().strip()
    words = text.split()

    if len(words) >= 5:
        return False

    for keyword in important_short_keywords:
        if keyword in text:
            return False

    return True

Lalu jalankan:

df = df[~df["full_text_clean"].apply(is_noise_final)]
df = df[~df["full_text_clean"].apply(is_low_information)]
Kesimpulan

Dataset terbaru Anda sudah lebih baik, tetapi masih ada noise. Saya sarankan lakukan satu kali filter final lagi. Setelah itu kemungkinan data akan turun dari 3.991 menjadi sekitar 3.600–3.800 tweet.

Kesimpulan saya: dataset ini sudah jauh lebih bersih dan sudah mendekati layak untuk masuk pelabelan, tetapi masih ada sedikit noise. Tidak banyak seperti sebelumnya.

Dari pengecekan pola, saya menemukan sekitar ±171 kandidat noise kuat atau sekitar 4,6% dari total data. Jadi kualitas dataset Anda sekarang sudah sekitar 95% relevan.

Ringkasan hasil cek
Pemeriksaan	Hasil
Jumlah data	3.676
Data kosong	0
Duplikat full_text_clean	0
Kandidat noise kuat	±171
Perkiraan noise	±4–5%

Menurut saya, ini sudah bagus. Namun kalau ingin dataset lebih rapi sebelum pelabelan, hapus kandidat noise terakhir ini.

Noise yang masih muncul

Beberapa jenis noise yang masih ada:

Kompetisi luar Liga 1
Contoh pola: lion city, acl, afc, asean championship, timnas.
Promosi, tiket, streaming, giveaway
Contoh pola: tiket gratis, link streaming, vidio platinum, giveaway.
Politik atau isu sosial umum
Contoh pola: jokowi, prabowo, politik, wakil gubernur.
Suporter non-performa
Contoh pola: konvoi, demo, pemukulan suporter, steward, kericuhan.
Ulang tahun/perayaan umum Persib
Contoh pola: anniversary, hari jadi persib, selamat ulang tahun.
Transfer/rumor musim depan
Contoh pola: rumor transfer, berpamitan, rekrutan baru.

Untuk penelitian Anda yang fokus pada sentimen terhadap performa Persib di Liga 1 2024/2025, data seperti itu sebaiknya dihapus.

Filter final yang saya sarankan

Gunakan ini untuk membersihkan sisa noise terakhir:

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

Tambahkan juga filter untuk data yang terlalu pendek tapi tidak punya konteks pertandingan:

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
    return any(keyword in text for keyword in final_noise_keywords)

def is_low_information(text):
    text = str(text).lower().strip()
    words = text.split()

    if len(words) >= 5:
        return False

    return not any(keyword in text for keyword in important_short_keywords)

Lalu jalankan:

df = df[~df["full_text_clean"].apply(is_noise_final)]
df = df[~df["full_text_clean"].apply(is_low_information)]

df.to_csv("tweets_final_prelabeling.csv", index=False)
Kesimpulan akhir

Menurut saya, setelah filter final ini diterapkan, dataset Anda kemungkinan akan turun dari 3.676 menjadi sekitar 3.500-an tweet. Itu sudah sangat cukup dan lebih aman

Kesimpulan saya: masih ada noise, tetapi sudah sedikit. Dataset ini sudah jauh lebih bersih dibanding versi sebelumnya. Perkiraan noise kuat yang masih tersisa sekitar ±180 data atau sekitar 5% dari total dataset.

Jadi kualitas dataset sekarang kira-kira sudah 95% relevan.

Ringkasan hasil cek
Pemeriksaan	Hasil
Jumlah data	3.606
Data kosong	0
Duplikat berdasarkan full_text_clean	0
Kandidat noise kuat	±180
Perkiraan noise	±5%

Menurut saya, ini sudah hampir siap masuk pelabelan, tetapi sebaiknya bersihkan satu kali lagi untuk menghapus noise yang masih jelas.

Noise yang masih saya temukan
1. Konten nobar, tiket, promosi, dan acara

Contoh pola yang masih muncul:

nobar persib

pesan tiketnya sekarang

nonton gratis

cgv

jabrix coffee

Ini masih berkaitan dengan Persib, tetapi bukan membahas performa tim.

2. Betting / prediksi judi

Contoh pola:

gamblingx

stake your predictions

odds home

prediksi parlay

Ini sebaiknya dihapus karena tidak sesuai dengan konteks penelitian.

3. Tweet tanpa entitas Persib yang jelas

Masih ada beberapa tweet yang setelah preprocessing menjadi terlalu umum, misalnya:

ngamimitian tilu point

we say it loud we are proud

poin penting dari bali keep going

Kalimat seperti ini sulit dikaitkan langsung dengan Persib jika berdiri sendiri.

4. Kompetisi luar Liga 1

Masih ada sedikit pola seperti:

piala presiden

acl

afc

champions league

Karena penelitian Anda fokus pada Liga 1 2024/2025, data seperti ini sebaiknya tetap dihapus.

5. Transfer atau rumor pemain

Contoh pola:

saddil ramdani reportedly set to join persib

diincar persib

memboyong eks bintang persib

Kalau fokus penelitian adalah performa selama Liga 1 2024/2025, data transfer/rumor lebih baik tidak digunakan.

Filter final yang saya sarankan

Gunakan filter ini saja. Jangan terlalu banyak menambah filter lagi, karena dataset Anda sudah cukup bersih.

final_noise_keywords = [
    # Nobar, tiket, acara, promosi
    "nobar",
    "nobarbiru",
    "nonton bareng",
    "nonton gratis",
    "cgv",
    "jabrix coffee",
    "pesan tiket",
    "dapatkan tiket",
    "beli tiket",
    "tiketnya",
    "tiket gratis",
    "persib app",
    "passport planet",
    "passportplanet",
    "promo",
    "diskon",
    "voucher",
    "giveaway",
    "give away",
    "merchandise",
    "jersey",
    "kaos",
    "store",

    # Betting / judi / prediksi taruhan
    "gamblingx",
    "stake your predictions",
    "odds home",
    "prediksi parlay",
    "parlay",
    "value bet",

    # Kompetisi luar Liga 1
    "afc",
    "acl",
    "acltwo",
    "acl two",
    "champions league",
    "liga champions",
    "piala presiden",
    "port fc",
    "zhejiang",
    "lion city",
    "asean club",
    "asean championship",
    "timnas",

    # Suporter / sosial non-performa
    "steward",
    "pemukulan",
    "memukul",
    "pelecehan",
    "korban",
    "demo",
    "boikot",
    "kericuhan",
    "rusuh",
    "tawuran",
    "rasis",
    "ormas",
    "pro israel",
    "tegaklahsepertidiawal",

    # Quote / pribadi / umum
    "lamar",
    "nikah",
    "cewek",
    "pacar",
    "wilujeng enjing",
    "selamat pagi",
    "quotes",
    "motivasi",
    "today years ago",
    "tahun yang lalu",

    # Transfer / rumor
    "rumor transfer",
    "rumours",
    "bursa transfer",
    "calon pemain",
    "rekrutan baru",
    "wilujeng sumping",
    "berpamitan",
    "set to join",
    "diincar persib",
    "memboyong eks"
]

Fungsinya:

def is_noise_final(text):
    text = str(text).lower()
    return any(keyword in text for keyword in final_noise_keywords)

Tambahkan juga filter untuk tweet yang tidak menyebut entitas utama Persib:

persib_entities = [
    "persib",
    "bobotoh",
    "maung",
    "pangeran biru",
    "bojan",
    "hodak",
    "ciro",
    "david",
    "tyronne",
    "beckham",
    "klok",
    "teja",
    "igbonefo",
    "kastaneer"
]

def has_persib_entity(text):
    text = str(text).lower()
    return any(entity in text for entity in persib_entities)

Lalu jalankan:

df = df[~df["full_text_clean"].apply(is_noise_final)]
df = df[df["full_text_clean"].apply(has_persib_entity)]
Keputusan saya

Menurut saya, setelah filter final ini dijalankan, dataset kemungkinan akan turun dari 3.606 menjadi sekitar 3.400–3.500 tweet.

Keputusan saya

Menurut saya, dataset ini sudah layak masuk ke tahap 4.4 Pelabelan Data.

Namun sebelum lanjut, lakukan satu pembersihan kecil saja untuk menghapus noise yang jelas, yaitu:

final_noise_keywords = [
    # tiket / promosi / giveaway
    "tiket vip",
    "tiket sudah bisa",
    "tiket pertandingan",
    "tiketnya",
    "giveaway",
    "pemenang",
    "member",
    "passport",
    "voucher",
    "promo",
    "diskon",

    # kompetisi luar Liga 1
    "afc",
    "acl",
    "huanglong",
    "semangatbirudiasia",
    "champions league",
    "liga champions",
    "zhejiang",
    "port fc",
    "lion city",

    # betting / taruhan
    "odds",
    "parlay",
    "value bet",
    "stake your predictions",

    # historis / umum
    "liga dunhill",
    "mengenang",
    "bangunan bersejarah",
    "kisah cinta terlarang",
    "freepalestine"
]

Gunakan:

def is_noise_final(text):
    text = str(text).lower()
    return any(keyword in text for keyword in final_noise_keywords)

df = df[~df["full_text_clean"].apply(is_noise_final)]

df.to_csv("tweets_final_prelabeling.csv", index=False)