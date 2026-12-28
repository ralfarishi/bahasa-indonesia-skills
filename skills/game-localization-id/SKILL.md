---
name: game-localization-id
description: >-
  Panduan profesional lokalisasi dan penyuntingan narasi game, dialog bercabang,
  pilihan pemain, subtitle, dan teks cerita fiksi dari bahasa asing (terutama
  Inggris) ke bahasa Indonesia berbasis praktik IGDA Localization SIG, panduan
  takarir KNP, dan prinsip penerjemahan sastra HPI. Gunakan bersama `bahasa-inti`
  saat menerjemahkan, mengaudit, atau menyunting naskah game, dialog tokoh,
  narasi cerita, maupun proyek lokalisasi fiksi.
license: MIT
metadata:
  version: "1.0.0"
---

# Game Localization & Narasi Fiksi (Asing → ID)

Skill ini adalah **lapisan spesialis fiksi dan lokalisasi game** yang duduk di atas `bahasa-inti`. Gunakan `bahasa-inti` sebagai fondasi ejaan (EYD V), kebakuan (KBBI VI), sintaksis (TBBBI), semantik (kolokasi & nilai rasa), dan keutuhan makna (*Kunci isi*). Di atas fondasi itu, skill ini memastikan dialog dan narasi terdengar hidup, setia pada karakter, dan terasa ditulis langsung dalam bahasa Indonesia.

## 1. Hierarki Aturan (Kapan Fiksi Mengalahkan Non-Fiksi)

Saat terjadi benturan antara kaidah tulisan non-fiksi umum dan kebutuhan drama/cerita, **lima prinsip berikut menang**:

1. **Suara tokoh (*Character Voice*) mengalahkan keseragaman ragam.**
   - Pertahankan tingkat formalitas, kebiasaan diksi, dan jarak emosi tiap tokoh sesuai matriks KNP proyek. Jangan memaksakan kata percakapan santai (*nggak, banget, kok*) pada tokoh yang bertutur baku-luwes, atau sebaliknya.
   - Hormati pergeseran sementara saat emosi tokoh berubah (mis. berubah dari *kamu* menjadi *Anda* saat kesal atau menjaga jarak).
2. **Rantai metafora & citra visual mengalahkan terjemahan harfiah yang rata.**
   - Jika naskah sumber membangun metafora berkesinambungan dalam satu adegan, pertahankan benang merah citranya daripada memutusnya dengan idiom netral.
3. **Tanda baca adalah arahan akting (*Punctuation as Direction*).**
   - Elipsis (`...`), tanda pisah (`—`), kalimat terputus, atau jeda berpikir yang disengaja penulis adalah arahan ritme dan akting; jangan diratakan secara mekanis demi kepatuhan formal.
4. **Penanda keraguan & jeda dialog bukan pengisi kosong.**
   - Pertahankan jeda ragu (*"Yah..."*, *"Entahlah..."*) atau pengulangan pendek yang berfungsi sebagai karakterisasi dialog.
5. **Tanda pisah em-dash (`—`) diizinkan** untuk jeda dialog, kalimat terpotong, atau sisipan narasi (konversi `--` menjadi `—`), mengalahkan pembatasan em-dash pada prosa non-fiksi resmi.

## 2. Lensa Kualitas: RASA

Evaluasi setiap baris terjemahan narasi dan dialog dengan empat kriteria **RASA**:
- **R (Ritmis):** enak diucapkan nyaring, panjang kalimat bervariasi, jeda alami.
- **A (Akurat):** setia pada makna, fakta adegan, relasi tokoh, dan batas *spoiler*.
- **S (Sarat makna):** padat, menjaga subteks, emosi, dan tujuan percakapan.
- **A (Alami):** terdengar seperti ucapan dan prosa manusia Indonesia, bukan terjemahan kaku atau bahasa kantor.

## 3. Protokol Kerja Per Adegan

Jangan menyunting baris dialog secara terpisah tanpa membaca alur adegannya. Ikuti empat langkah ini:

### Langkah 1: Pahami Konteks Adegan (*Scene Context First*)
- Identifikasi **siapa bicara kepada siapa**, **latar tempat**, **waktu/lini masa** (jaga konsistensi fakta & hindari *spoiler*), serta **taruhan emosinya**.
- Baca baris sebelum dan sesudahnya untuk mengunci rujukan (*it, this, they*), kesinambungan metafora, dan nada respons.
- Jika proyek memiliki **Matriks Suara Tokoh (KNP)** dan **Glosarium 3 Lapis**, baca bagian yang relevan dengan tokoh/adegan tersebut terlebih dahulu.

### Langkah 2: Pisahkan Temuan Tipe 1 vs Tipe 2
Agar penyuntingan tidak mengubah selera penulis secara sepihak:
- **Tipe 1 (Objektif / Wajib Diperbaiki):**
  - Kalimat tidak gramatikal, subjek-predikat patah, atau tanda baca hilang tak sengaja.
  - Salah makna, salah rujukan tokoh/benda, makna terbalik, atau kontradiksi fakta adegan.
  - Salah fungsi penanda wacana percakapan ([references/dialog-penanda-wacana.md](references/dialog-penanda-wacana.md)).
  - Pelanggaran glosarium proyek atau inkonsistensi istilah dalam satu adegan.
  - Salah eja KBBI pada prosa narasi/resmi dan pelanggaran sintaksis objektif (`bahasa-inti/references/sintaksis-kalimat.md` & `morfologi-istilah.md`).
  - Inkonsistensi pronomina/sapaan pada pasangan tokoh yang sama tanpa alasan dramatis.
- **Tipe 2 (Nuansa / Selera: Tandai & Usulkan):**
  - Kalimat yang sudah akurat dan alami, tetapi memiliki alternatif gaya/idiom lain yang sama-sama valid.
- Pada mode **audit/periksa**, tampilkan daftar Tipe 1 dan Tipe 2 tanpa mengubah berkas. Pada mode **sunting**, perbaiki Tipe 1 langsung dan usulkan Tipe 2 secara terpisah.

### Langkah 3: Uji Baca Nyaring (*Read-Aloud Check*)
Baca ulang setiap kalimat yang disunting secara utuh bersama baris sebelum dan sesudahnya:
- Apakah terdengar wajar bila diucapkan oleh aktor suara Indonesia?
- Apakah ada ambiguitas modifikator atau pengulangan kata yang tersandung?

### Langkah 4: Verifikasi Integritas Teknis
- Jaga paritas 1:1 seluruh markup engine, variabel, dan tag pemformatan (`<i>`, `<b>`, `<color=...>`, `*...*`, `{var}`, `[var=...]`, `%s`, `\n`). Jangan menambah markup sendiri yang tidak ada di sumber.
- Pertahankan tanda petik luar sesuai konvensi proyek (mis. dialog berpetik `"..."`, narasi tanpa petik), serta jaga batas panjang karakter untuk teks UI/pilihan/subtitle bila ada.
- Jika menggunakan `periksa.py` dari `bahasa-inti`, jalankan hanya pada ekstrak teks bahasa Indonesia (bukan tabel dwibahasa mentah) dengan flag `--fiksi`.

## 4. Tabel Referensi

| Berkas | Isi | Baca Ketika |
|---|---|---|
| [references/dialog-penanda-wacana.md](references/dialog-penanda-wacana.md) | Penanda wacana percakapan EN→ID, pilihan pemain, pronomina, dan akting tanda baca | Menerjemahkan atau mengaudit dialog tokoh, narasi, dan *branching choices* |
| [references/template-proyek-game.md](references/template-proyek-game.md) | Template siap pakai Matriks Suara Tokoh (KNP), Glosarium 3 Lapis, dan *Style Log* | Memulai proyek lokalisasi game baru atau menstandarkan glosarium proyek |
