# Template Proyek Lokalisasi Game (KNP, Glosarium 3 Lapis, & Style Log)

Salin dan isi template ini di repositori proyek game Anda (mis. di `docs/localization-guide.md` atau `.agents/references/`) agar seluruh tim dan agent bekerja dengan konsistensi penuh.

---

## 1. Profil Proyek & Konvensi Teknis

- **Judul Game:** `[Nama Game]`
- **Genre & Latar:** `[RPG / Visual Novel / Politik / Fantasi / Sci-Fi]`
- **Cakupan Lokalisasi:** `[Narasi & dialog saja (UI tetap EN) / Lokalisasi penuh termasuk UI]`
- **Konvensi Proyek:**
  - Pronomina orang ke-3 default: `dia` *(atau `ia`)*
  - Format waktu: titik (`10.00`)
  - Format petik dialog: `"..."` pada dialog, tanpa petik pada narasi
  - Tag/variabel yang wajib dijaga 1:1: `[mis. <i>, <b>, *...*, {playerName}, %s]`
  - Batas panjang karakter (jika ada): `[mis. pilihan maksimal 65 karakter; subtitle 42 karakter/baris]`

---

## 2. Matriks Suara Tokoh (KNP: *Key Names, Terminology & Formality*)

| Pasangan Tokoh (Pembicara → Lawan Bicara) | Pronomina | Sapaan / Honorifik | Ragam & Karakter Diksi | Catatan Pergeseran Emosi |
|---|---|---|---|---|
| `[Tokoh A → Tokoh B]` | `aku / kamu` | Nama depan | Santai-luwes, langsung, tanpa kata kasar | Berubah ke `saya / Anda` jika sedang konflik resmi |
| `[Tokoh A → Tokoh C]` | `saya / Anda` | `Pak / Bu / Gelar` | Resmi-konsultatif, kalimat rapi | - |

---

## 3. Glosarium 3 Lapis

Pisahkan seluruh istilah khusus dunia game ke dalam tiga lapis jelas agar tidak terjadi terjemahan setengah-setengah:

### Lapis 1: Pertahankan Bahasa Asli (*Do Not Translate*, tanpa Miring)
Nama tokoh, nama tempat/negara/kota, organisasi, akronim, merek fiktif, slogan khas, serta label UI/stat bila UI tidak dilokalkan.
- `[Contoh: Nama Negara, Akronim Faksi, Nama Organisasi, Label Stat]`

### Lapis 2: Campuran (Terjemahkan Nomina Umum + Relator D-M, Pertahankan Nama Asal)
Produk khas, kuliner, warga/penduduk, satuan mata uang, dan operasi/peristiwa bernama.
- Produk spesifik (`<Benda> <Asal>`): `[mis. anggur <Negara>, pedang <Wilayah>]`
- Kuliner/gaya (`<Kategori> khas <Asal>`): `[mis. masakan khas <Negara>]`
- Penduduk (`<Orang> asal <Negara>`): `[mis. pengungsi asal <Negara>]`
- Mata uang (huruf kecil untuk satuan): `[mis. koin emas, dolar <Negara>]`

### Lapis 3: Terjemahkan Baku & Konsisten (KBBI VI / TBBBI)
Gelar jabatan umum, istilah hukum/militer/politik, istilah profesi, dan frasa berulang dunia game.

| Sumber (EN) | Padanan Terkunci (ID) | Catatan Konteks |
|---|---|---|
| `[Prime Minister]` | `Perdana Menteri` | Kapital bila diikuti nama atau sapaan |
| `[Decree]` | `dekret` | Bentuk baku KBBI VI (bukan *dekrit*) |
| `[Istilah Proyek]` | `[Padanan Baku]` | `[Catatan penggunaan]` |

---

## 4. Style Log (Keputusan Editorial Proyek)

Catat setiap keputusan gaya spesifik yang disepakati sepanjang proyek agar tidak berubah di bab berikutnya:
- `[YYYY-MM-DD]`: `[Keputusan gaya/istilah dan alasannya]`
