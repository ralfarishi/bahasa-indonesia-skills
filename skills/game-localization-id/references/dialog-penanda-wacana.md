# Dialog, Penanda Wacana, & Pilihan Pemain

Panduan praktis menerjemahkan percakapan, *discourse markers*, dan *branching dialogue* agar terasa hidup dan alami dalam bahasa Indonesia.

## 1. Penanda Wacana (*Discourse Markers*) Menurut Fungsi

Terjemahkan penanda wacana berdasarkan **fungsi percakapannya**, bukan arti kamus harfiah:

| Sumber (EN) | Fungsi Percakapan | Padanan Alami (ID) | Hindari |
|---|---|---|---|
| *Anyway...* | Mengganti topik / menyudahi bahasan | **Ngomong-ngomong...** / **Sudahlah...** | *Lagi pula...* (itu untuk *besides/after all*) |
| *Besides... / After all...* | Menambah alasan pembenar | **Lagi pula...** / **Lagian...** *(santai)* | *Lagipula* (salah eja serangkai) |
| *Just so you know...* | Peringatan / sindiran halus | **Asal kamu tahu...** / **Perlu Anda tahu...** | *Sekadar informasi saja...* (terlalu bahasa kantor) |
| *Fair enough.* | Menerima argumen lawan bicara | **Masuk akal.** / **Boleh juga.** / **Oke, adil.** | *Cukup adil.* |
| *You did a great job.* | Pujian wajar antarrekan | **Kerja bagus.** | *Kerja Anda luar biasa.* (berlebihan) |
| *No offense, but...* | Melunakkan kritik | **Bukannya mau menyinggung, tapi...** / **Maaf saja, tapi...** | *Tanpa pelanggaran...* |
| *Come on!* | Membujuk / tidak percaya / menyemangati | **Ayolah!** / **Masa sih?** / **Yang benar saja!** *(sesuai konteks)* | Terjemahan tunggal kaku *"Ayo datang!"* |
| *I mean...* | Meluruskan maksud sendiri | **Maksudku...** / **Ya, maksud saya...** | *Saya berarti...* |
| *Dry laugh* (narasi) | Tawa sinis/getir | **tertawa pendek dan getir** / **tertawa ketus** | *tertawa kering / hambar* |

## 2. Pronomina, Sapaan, & Kekerabatan

- **Konsistensi per pasangan tokoh:** hubungan A → B bisa simetris (*aku–kamu* dua arah) atau asimetris (atasan memakai *saya–kamu*, bawahan memakai *saya–Anda/Pak/Bu*). Kunci di Matriks KNP proyek.
- **Jangan memaksakan *Anda* di suasana akrab** atau *aku–kamu* di rapat kenegaraan/militer kecuali ada latar hubungan khusus (mis. sahabat lama).
- **Hindari sapaan generik yang janggal:** jangan menempelkan *"Kawan"*, *"Bung"*, atau *"Sobat"* pada terjemahan *my friend / pal / buddy* jika tidak cocok dengan latar budaya atau karakter tokohnya; sering kali cukup dihilangkan atau diganti nama tokoh.
- **Pronomina orang ke-3:** tetapkan satu pilihan konsisten di proyek (umumnya **`dia`** untuk dialog/narasi modern; **`ia`** hanya bila proyek memang memakai gaya sastra klasik).

## 3. Pilihan Pemain (*Branching Choices*)

- **Ringkas dan langsung terbaca:** pilihan pemain biasanya tampil di tombol/daftar pendek; dahulukan maksud atau tindakan utamanya.
- **Selaras dengan baris yang akan diucapkan:** jika pilihan adalah ringkasan (*menuText*) dari dialog penuh (*fullText*), jaga agar nada dan sikapnya tidak menipu pemain (jangan membuat pilihan terdengar sopan padahal dialog aslinya sarkastis).
- **Pertahankan penanda mekanik/stat game:** jika proyek membiarkan bracket mekanik dalam bahasa sumber (mis. `[+1 Reputation]`, `[-2 Gold]`, `[Persuasion]`), jangan diterjemahkan kecuali proyek memang melokalkan UI penuh.

## 4. Tanda Baca sebagai Arahan Akting

- **Kalimat terpotong lawan bicara:** gunakan tanda pisah **`—`** tanpa spasi sebelum tanda tutup petik (`"Tunggu dulu, aku belum—"`).
- **Keraguan / suara memelan:** gunakan elipsis **`...`** (`"Entahlah... mungkin kita salah duga."`).
- **Tanya tak langsung dalam narasi:** bentuk *"bertanya apakah dia baik-baik saja"* baku dan alami dalam prosa narasi; jangan dipaksakan menjadi kalimat tanya langsung.
- **Paritas penekanan:** jika teks sumber memakai `*...*` atau `<i>...</i>` untuk tekanan intonasi, pertahankan penekanan pada kata Indonesia yang memang memikul tekanan emosi setara.

## 5. Kaidah Takarir / Subtitle (Netflix Indonesian Timed Text Style Guide)

Jika proyek mencakup takarir (*subtitle*) atau *cutscene* berdurasi singkat, ikuti ketentuan khusus bahasa Indonesia berikut:
- **Batas baris, karakter, & kecepatan baca:** maksimal **2 baris**, **42 karakter per baris**, dan kecepatan baca maksimal **17 karakter/detik** (program anak: 13 karakter/detik). Pertahankan 1 baris bila muat; jika 2 baris, utamakan bentuk piramida bawah lebih lebar dan hindari hanya 1–2 kata di baris atas.
- **Dua pembicara dalam satu takarir:** gunakan tanda hubung diikuti spasi (`- `) dengan maksimal satu pembicara per baris.
- **Tanpa singkatan percakapan:** hindari singkatan seperti *dgn, dsb, dst, mrk, sbg, spt, thd, tsb, ttg*; tulis utuh. Akronim ditulis tanpa titik (*BBC, CIA, USA, UK*).
- **Nama diri, julukan, & nama Asia:** pertahankan nama diri tanpa diterjemahkan kecuali ada padanan resmi proyek; julukan diterjemahkan hanya jika membawa makna cerita; hormati urutan marga/keluarga untuk nama Asia Timur (Tiongkok, Jepang, Korea) dan gunakan honorifik Indonesia yang wajar (*kak/kakak* bila sesuai konteks).
- **Huruf miring (*italics*) pada takarir:** gunakan untuk judul karya (buku/film/album), kata asing yang belum lazim, dialog lewat media elektronik/telepon saat pembicara tidak hadir di adegan, *voice-over*, lirik lagu, dan puisi. Khusus standar takarir Netflix, huruf miring tidak dipakai untuk penekanan kata *(berbeda dengan engine game yang memakai markup `*...*` khusus penekanan)*.
