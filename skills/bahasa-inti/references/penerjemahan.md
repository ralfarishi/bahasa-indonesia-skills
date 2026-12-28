# Menerjemahkan dan Melokalkan ke Bahasa Indonesia (Lintas Domain)

Terjemahkan maksudnya, bukan urutan katanya. Panduan ini berlaku untuk **semua terjemahan umum dari bahasa asing ke bahasa Indonesia**: artikel, konten SEO, halaman web, dokumentasi, siaran pers, laporan, hingga pesan antarmuka. *(Untuk narasi game/fiksi, gabungkan dengan `game-localization-id`; untuk transcreation copy/SEO, gabungkan dengan `copywriting-id`.)*

## 1. Sebelum Menerjemahkan

1. **Tetapkan konteks:** siapa berbicara kepada siapa, untuk tujuan apa, di medium mana, dan ragam apa yang sesuai. Ikuti glosarium proyek bila ada; jika belum, cek [padanan-istilah.md](padanan-istilah.md) dan prosedur PUPI di [morfologi-istilah.md](morfologi-istilah.md).
2. **Tentukan tingkat adaptasi:**
   - **Terjemahan akurat:** isi dan struktur logis setara (dokumentasi, berita, laporan, syarat ketentuan).
   - **Lokalisasi:** format tanggal/angka, istilah antarmuka, dan ungkapan disesuaikan dengan kebiasaan pembaca Indonesia (produk digital, artikel panduan).
   - **Adaptasi kreatif (*transcreation*):** mempertahankan tujuan dan dampak pesan pada judul, slogan, CTA, atau artikel SEO, **tanpa mengubah fakta, harga, janji, bukti, atau syarat**.
3. **Kunci unsur yang tidak boleh diubah:** nama merek, pranala/URL, alamat, kode, nama kunci JSON/YAML, urutan langkah, dan variabel (`{name}`, `{{count}}`, `%s`, `%1$d`).

## 2. Titik Rawan Makna (EN → ID)

| Sumber | Pilihan Alami | Hal yang Dijaga |
|---|---|---|
| We have received your request. | Permintaan Anda sudah kami terima. | *Kami* mewakili pengirim; *kita* mencakup penerima. |
| You may need to sign in again. | Anda mungkin perlu masuk lagi. | Kemungkinan, bukan kewajiban. |
| You may cancel at any time. | Anda boleh membatalkan kapan saja. | Izin, bukan perkiraan. |
| You don't have to upload a receipt. | Anda tidak perlu mengunggah struk. | Tidak wajib, bukan dilarang. |
| Do not upload the original. | Jangan unggah dokumen asli. | Larangan, bukan saran. |
| Submit by Friday. | Kirim paling lambat Jumat. | Jumat termasuk. *Before Friday* = *sebelum Jumat*. |
| Up to 5 business days | Paling lama 5 hari kerja | Bukan tepat 5 hari atau 5 hari kalender. |
| Save changes | Simpan perubahan | *Save* di sini bukan *hemat*. |
| You're all set. | Sebut status nyata dari sumber (mis. "Pendaftaran selesai"). | Hindari terjemahan kaku *"Anda sudah siap semua"*. |

- **Hindari kalke sintaksis & kolokasi:** terapkan Hukum D-M, pasif persona, verbalisasi atas nominalisasi berat ([sintaksis-kalimat.md](sintaksis-kalimat.md)), dan kolokasi alami Indonesia ([semantik-makna.md](semantik-makna.md)).
- **Jangan menerjemahkan *you*, *the*, atau bentuk jamak secara mekanis:** *"Select a file"* cukup *"Pilih berkas"*. Jangan ganti setiap *the* dengan *tersebut* atau setiap jamak dengan kata ulang.
- **Jaga logika syarat & batas:** *unless*, *only if*, *at least*, *less than*, dan negasi ganda mudah terbalik maknanya. Pada *"less than 5 MB"*, berkas tepat 5 MB tidak lolos.
- **Format lokal:** *April 3, 2026* → *3 April 2026*. Jangan menebak format tanggal ambigu (`03/04/2026`), jangan mengonversi mata uang tanpa izin, dan jangan menambah zona waktu (WIB/WITA/WIT) tanpa dasar sumber.

## 3. Translasi Artikel, Web, & Konten SEO

Saat menerjemahkan artikel informatif, blog, atau halaman web dari bahasa asing ke Indonesia:
- **Sesuaikan sudut pandang pembaca Indonesia:** contoh lokal atau referensi budaya sumber yang tidak dikenal pembaca tetap dipertahankan akurasinya (jangan diganti diam-diam), tetapi boleh diberi penjelasan ringkas dalam tanda kurung bila benar-benar perlu agar kalimat dapat dipahami.
- **Jangan memaksakan struktur kalimat bahasa Inggris:** pecah kalimat panjang bertingkat menjadi dua kalimat Indonesia yang lebih jernih; gunakan alur informasi lama → baru ([paragraf-wacana.md](paragraf-wacana.md)).
- **Istilah SEO & judul:** terjemahkan maksud pencarian (*search intent*), bukan sekadar kata per kata. Cek `copywriting-id` (`references/seo-artikel.md`) saat menggarap artikel atau halaman web yang menargetkan pencarian organik.

## 4. Berkas Terstruktur & Antarmuka

Pertahankan sintaks berkas (JSON, YAML, Markdown, HTML, CSV). Pada JSON, terjemahkan hanya nilai teks yang diminta. Pada Markdown, pertahankan tujuan tautan dan blok kode. Posisikan variabel mengikuti tata bahasa Indonesia tanpa mengubah nama, tipe, atau jumlah argumennya:

```json
{"notice": "Hi {name}, you have {count} unread messages."}
```

```json
{"notice": "Halo, {name}. Ada {count} pesan yang belum dibaca."}
```

Uji bentuk teks dengan nilai `0`, `1`, dan `>1` (hindari *"1 pesan-pesan"*). Jangan menerjemahkan label menu produk yang masih tampil dalam bahasa sumber jika pembaca harus menemukannya di layar.

## 5. Pemeriksaan Dua Arah

1. **Baca tanpa melihat sumber:** apakah mengalir seperti ditulis langsung dalam bahasa Indonesia? Apakah pelaku, tindakan, dan syaratnya langsung jelas?
2. **Bandingkan unit per unit dengan sumber:** pastikan tidak ada makna hilang, tambahan sepihak, negasi terbalik, atau variabel/angka/tautan yang berubah.
3. **Kembalikan sesuai format keluaran:** jangan menyelipkan tabel dwibahasa atau catatan tambahan di dalam berkas yang akan diproses mesin.
