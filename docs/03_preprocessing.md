4.3 Text Preprocessing
Paragraf Pembuka

Setelah diperoleh dataset hasil seleksi, dilakukan tahap text preprocessing untuk membersihkan dan menyeragamkan data teks sebelum digunakan pada proses pelabelan data. Tahap ini bertujuan mengurangi noise pada data sehingga teks menjadi lebih konsisten dan mudah diproses oleh model IndoBERT. Pada penelitian ini, text preprocessing terdiri atas tiga tahapan, yaitu cleaning, case folding, dan normalization.

4.3.1 Cleaning
Yang dilakukan

Pada kode Anda nanti biasanya akan:

menghapus URL
menghapus mention
menghapus hashtag (#)
menghapus emoji
menghapus angka
menghapus tanda baca
menghapus karakter khusus
menghapus spasi berlebih
Yang ditampilkan

Gambar 4.6 Proses Cleaning

Flow sederhana

Tweet Asli
      │
      ▼
Cleaning
      │
      ▼
Tweet Bersih
Tabel 4.5 Contoh Cleaning
Sebelum	Sesudah
@Persib keren🔥 https://...	Persib keren
#Persib menang!!!	Persib menang
Persib 3-0 🔥	Persib

Ambil 5 contoh.

Kemudian beri penjelasan.

4.3.2 Case Folding

Yang dilakukan

Semua huruf

↓

Lowercase

Misalnya

Sebelum	Sesudah
PERSIB MENANG	persib menang
BoBoToH	bobotoh

Lalu beri penjelasan.

4.3.3 Normalization

Nah ini penting.

Yang dilakukan

Misalnya

Sebelum	Sesudah
gk	tidak
yg	yang
bgt	banget
sm	sama
dr	dari

Kalau memakai kamus normalisasi

Boleh tampilkan sedikit.

Misalnya

gk → tidak
ga → tidak
yg → yang
bgt → banget

Lalu beri penjelasan.

4.3.4 Hasil Text Preprocessing

Nah ini menurut saya yang paling menarik.

Jangan tampilkan hanya hasil akhir.

Tetapi tampilkan transformasi setiap tahap.

Misalnya

Tweet Asli	Cleaning	Case Folding	Normalization
@Persib KEREN BGTT🔥	Persib KEREN BGTT	persib keren bgtt	persib keren banget
Persib gk jelek!!!	Persib gk jelek	persib gk jelek	persib tidak jelek

Ini menurut saya jauh lebih informatif.

Kemudian tampilkan

Gambar 4.7 Dataset Setelah Preprocessing

Misalnya

full_text_clean
persib bermain sangat baik malam ini
bobotoh memenuhi stadion gbla
persib akan menghadapi persija

5–10 baris cukup.

Jadi isi Bab 4.3 menurut saya
4.3 Text Preprocessing

↓

Paragraf Pembuka

↓

4.3.1 Cleaning
- Penjelasan
- Tabel sebelum & sesudah

↓

4.3.2 Case Folding
- Penjelasan
- Tabel sebelum & sesudah

↓

4.3.3 Normalization
- Penjelasan
- Tabel sebelum & sesudah

↓

4.3.4 Hasil Text Preprocessing
- Tabel transformasi lengkap
- Contoh dataset setelah preprocessing
Saran untuk penelitian Anda

Karena Anda menggunakan IndoBERT, saya tidak menyarankan melakukan stemming maupun stopword removal. Model berbasis Transformer seperti IndoBERT memanfaatkan konteks kalimat secara utuh, sehingga kata-kata fungsi (misalnya tidak, yang, di) dan bentuk kata asli tetap penting untuk dipahami model. Menghapus atau mengubah kata-kata tersebut justru dapat menghilangkan informasi kontekstual yang dibutuhkan.

Oleh karena itu, tahapan Cleaning → Case Folding → Normalization sudah sesuai dengan metodologi penelitian Anda dan cukup untuk menghasilkan data yang bersih serta siap digunakan pada tahap pelabelan dan fine-tuning IndoBERT.