# Bahasa Indonesia Skills

Kumpulan **Agent Skills** standar terbuka ([agentskills.io](https://agentskills.io/)) untuk penulisan, penyuntingan, penerjemahan lintas domain, copywriting (website, SEO, iklan), dan lokalisasi game dalam bahasa Indonesia.

Seluruh kaidah kebahasaan disusun merujuk pada sumber terverifikasi: **EYD Edisi V**, **KBBI VI**, **Tata Bahasa Baku Bahasa Indonesia (TBBBI) Edisi Keempat**, **Pedoman Umum Pembentukan Istilah (PUPI)**, *Seri Penyuluhan Bahasa Indonesia* (Badan Bahasa), kajian **Semantik Bahasa Indonesia (Abdul Chaer)**, serta praktik lokalisasi profesional (IGDA Localization SIG & HPI).

---

## Arsitektur Skills (1 Fondasi + 2 Spesialis)

Repositori ini menggunakan arsitektur berlapis berbasis **progressive disclosure** agar ringkas, bebas duplikasi, dan hemat konteks:

```text
bahasa-indonesia-skills/
├── LICENSE
├── README.md
├── docs/
│   └── REFERENSI.md                  # Daftar lengkap sumber primer & pemetaan kaidah
├── evals/
│   ├── evals.json                    # Suite uji trigger (12 kasus) & outcome (5 sumber nyata)
│   ├── validate_skills.py            # Validator struktur skill, tautan, & smoke test periksa.py
│   ├── fixtures/                     # 5 kutipan sumber nyata dari web (beserta URL rujukan)
│   └── sample-outputs/               # 5 hasil uji Before-After & Side-by-Side (E01-E05)
└── skills/
    ├── bahasa-inti/                  # [FONDASI] 6 pilar linguistik + translasi umum + linter
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── ejaan-eyd.md          # Pilar 1: EYD Edisi V
    │   │   ├── kata-baku.md          # Pilar 2: KBBI VI
    │   │   ├── morfologi-istilah.md  # Pilar 3: K-P-T-S, -kan vs -i, afiksasi, PUPI
    │   │   ├── sintaksis-kalimat.md  # Pilar 4: TBBBI, Frasa/Klausa, S-P-O-Pel-K, D-M, Pasif, Kalimat Efektif
    │   │   ├── semantik-makna.md     # Pilar 5: Relasi makna, kolokasi, medan makna, denotasi/konotasi, ambiguitas
    │   │   ├── paragraf-wacana.md    # Pilar 6: Kesatuan, kepaduan, kohesi, pola pengembangan paragraf
    │   │   ├── penerjemahan.md       # Translasi & lokalisasi lintas domain (artikel, web, SEO, dokumen, UI)
    │   │   ├── padanan-istilah.md    # Kamus padanan praktis (LAZIM / TUMBUH / KHUSUS)
    │   │   ├── frasa-klise.md        # Daftar frasa klise & pola kalimat mekanis
    │   │   ├── penyuntingan.md       # Protokol menyunting, meringkas, dan mengaudit naskah
    │   │   └── komunikasi-kerja.md   # Email, surat, pengumuman, notulen, dan petunjuk
    │   └── scripts/
    │       └── periksa.py            # Skrip pemeriksa otomatis (Python 3, tanpa dependensi eksternal)
    │
    ├── copywriting-id/               # [SPESIALIS 1] Website, SEO, Ads, & Transcreation
    │   ├── SKILL.md
    │   └── references/
    │       ├── website-landing.md    # Landing page, hero, proposisi nilai, UX microcopy, CTA
    │       ├── seo-artikel.md        # Search intent, H1-H3, meta, lokalisasi artikel SEO
    │       └── ads-sosmed.md         # Google Ads, Meta/TikTok Ads, variasi angle, batas klaim
    │
    └── game-localization-id/         # [SPESIALIS 2] Lokalisasi Game & Narasi Fiksi
        ├── SKILL.md
        └── references/
            ├── dialog-penanda-wacana.md  # Penanda wacana EN→ID, pronomina, branching choices, tanda baca akting
            └── template-proyek-game.md   # Template Matriks Suara Tokoh (KNP), Glosarium 3 Lapis, & Style Log
```

---

## Pilih Skill Sesuai Kebutuhan

| Kebutuhan | Skill yang Dipakai | Contoh Prompt Nyata |
|---|---|---|
| Menulis, menyunting, meringkas, atau menerjemahkan teks umum | `bahasa-inti` | *"Cek ejaan dan tata bahasa siaran pers ini tanpa mengubah kutipan narasumber."* / *"Terjemahkan artikel teknis bahasa Inggris ini ke bahasa Indonesia ragam konsultatif."* |
| Website, landing page, SEO, UX microcopy, dan iklan berbayar | `copywriting-id` + `bahasa-inti` | *"Optimasi SEO halaman layanan NIB situs Pemda ini agar jelas dan sesuai kaidah."* / *"Buat 3 variasi Meta Ads dan Google Search Ads dari brief produk ini."* |
| Lokalisasi game, dialog bercabang, subtitle, dan cerita fiksi | `game-localization-id` + `bahasa-inti` | *"Terjemahkan adegan dialog RPG ini mengikuti matriks suara tokoh dan glosarium 3 lapis."* / *"Audit terjemahan bab 2 dan pisahkan kesalahan objektif dari saran gaya."* |

---

## Ringkasan Tiap Skill

### 1. `bahasa-inti` (Fondasi)
Dipakai untuk semua kebutuhan bahasa Indonesia umum maupun sebagai fondasi dua skill spesialis:
- Menulis, menyunting, meringkas, dan memeriksa/mengaudit naskah.
- **Translasi & lokalisasi lintas domain** (artikel, konten web, dokumen teknis, berita, laporan, antarmuka) dari bahasa asing ke Indonesia.
- Mencakup 6 pilar kebahasaan (Ejaan, KBBI, Morfologi/PUPI, Sintaksis/TBBBI, Semantik, Paragraf/Wacana) beserta pemeriksa otomatis `scripts/periksa.py`.

### 2. `copywriting-id` (Spesialis Pemasaran, Web, SEO, & Iklan)
Duduk di atas `bahasa-inti` untuk:
- Website, landing page, halaman produk, dan UX microcopy.
- Artikel dan konten SEO (termasuk **adaptasi/translasi artikel SEO** dari bahasa asing agar sesuai *search intent* pembaca Indonesia).
- Naskah iklan berbayar (Google Ads, Meta Ads, TikTok) dan caption media sosial.

### 3. `game-localization-id` (Spesialis Game & Fiksi)
Duduk di atas `bahasa-inti` untuk lokalisasi narasi game, dialog bercabang, pilihan pemain, subtitle, dan cerita fiksi:
- Hierarki aturan kapan kebutuhan drama/fiksi mengalahkan kaidah non-fiksi umum.
- Kriteria kualitas **RASA** (*Ritmis, Akurat, Sarat Makna, Alami*) dan protokol kerja 4 langkah per adegan (termasuk pemisahan temuan Tipe 1 vs Tipe 2 dan uji baca nyaring).
- Menyertakan template kosong **Matriks Suara Tokoh (KNP)** dan **Glosarium 3 Lapis** yang bisa disalin ke proyek game spesifik mana pun.

---

## Cara Memasang

Struktur `skills/<nama-skill>/SKILL.md` mengikuti standar terbuka [agentskills.io](https://agentskills.io/) dan kompatibel dengan **Antigravity**, **Claude Code**, **OpenAI Codex**, dan **Cursor**.

### 1. Instalasi via CLI (`npx skills`) (Direkomendasikan)

Pasang langsung dari repositori GitHub tanpa perlu konfigurasi manual:

```bash
# Pasang semua skill di repositori ini
npx skills add ralfarishi/bahasa-indonesia-skills

# Pasang skill tertentu saja
npx skills add ralfarishi/bahasa-indonesia-skills --skill bahasa-inti
npx skills add ralfarishi/bahasa-indonesia-skills --skill copywriting-id
npx skills add ralfarishi/bahasa-indonesia-skills --skill game-localization-id
```

> **Catatan:** Jika Anda memilih `copywriting-id` atau `game-localization-id`, pasang juga `bahasa-inti` sebagai fondasi kaidah kebahasaan.

### 2. Instalasi Manual (Global atau Per Proyek)

- **Global (aktif di semua workspace):** salin folder di dalam `skills/` ke `~/.gemini/config/skills/` (Antigravity), `~/.agents/skills/`, atau `~/.claude/skills/` (Claude Code).
- **Per proyek:** salin skill yang dibutuhkan ke `.agents/skills/` di akar repositori proyek Anda. Untuk proyek game, simpan **Matriks Suara Tokoh (KNP)** dan **Glosarium 3 Lapis** khusus proyek di repositori game tersebut menggunakan [template-proyek-game.md](skills/game-localization-id/references/template-proyek-game.md).

---

## Pengujian & Evaluasi (`evals/`)

Repositori ini menyediakan paket pengujian di folder `evals/` untuk memverifikasi struktur skill, ketepatan pemicu (*trigger*), serta mutu keluaran pada kasus nyata yang beragam (artikel berbahasa Inggris panjang, audit SEO situs layanan publik/pemerintah, landing page B2B, naskah iklan, siaran pers, hingga dialog game bercabang):

- `evals/validate_skills.py`: memvalidasi frontmatter YAML, batas panjang `SKILL.md`, keutuhan tautan relatif `references/`, dan kelengkapan skenario uji.
- `evals/evals.json`: daftar kasus uji terstruktur (uji *trigger* positif/negatif dan uji *outcome* dengan rubrik penilaian).
- `evals/fixtures/`: berkas naskah uji penuh lintas domain.

Jalankan validasi struktur dan verifikasi hasil uji secara lokal:

```bash
python evals/validate_skills.py
```

### Hasil Pengujian pada Sumber Nyata

Seluruh skenario uji menggunakan kutipan verbatim dari sumber publik di internet dan diverifikasi otomatis lewat `periksa.py` (target 0 temuan `KERAS`):

| ID | Domain & Sumber Asli | Format Uji | Hasil Uji | Ringkasan Verifikasi |
|---|---|---|---|---|
| **E01** | Artikel teknis EN: Google `web.dev`, [*Web Vitals*](https://web.dev/articles/vitals) (CC BY 4.0) | Side-by-Side (EN vs ID) | [E01_webdev_vitals_side_by_side.md](evals/sample-outputs/E01_webdev_vitals_side_by_side.md) | 0 `KERAS`; korelatif baku, desimal koma, istilah teknis konsisten |
| **E02** | SEO situs pemerintah: Dinas Dukcapil Kota Yogyakarta, [*Titik Lokasi ADM*](https://dindukcapil.jogjakota.go.id/detail/index/39677) | Before vs After | [E02_jogjakota_adm_before_after.md](evals/sample-outputs/E02_jogjakota_adm_before_after.md) | 0 `KERAS` (`--seo`); 8 lokasi & 6 dokumen utuh; ejaan baku, Title 56 karakter, Meta 148 karakter |
| **E03** | Transcreation landing page B2B: Stripe, [*Stripe Billing*](https://stripe.com/billing) | Side-by-Side (EN vs ID) | [E03_stripe_billing_landing_side_by_side.md](evals/sample-outputs/E03_stripe_billing_landing_side_by_side.md) | 0 `KERAS`; kolokasi & modulasi alami tanpa menambah klaim di luar sumber |
| **E04** | Audit objektif siaran pers resmi: Badan Bahasa, [*Siaran Pers 1054/2026*](https://badanbahasa.kemendikdasmen.go.id/berita-detail/5047/hari-pantun-nasional-kemendikdasmen-dorong-pelestarian-pantun-melalui-bidang-pendidikan) | Before vs After Selektif | [E04_badanbahasa_sipers_before_after.md](evals/sample-outputs/E04_badanbahasa_sipers_before_after.md) | Lebih dari 90% teks & kutipan narasumber dipertahankan utuh; 3 perbaikan objektif + 1 tanda konfirmasi tanggal |
| **E05** | Lokalisasi dialog game: *Disco Elysium* ([Arsip Scribe](https://disco-elysium-scribe.pages.dev/)) | Side-by-Side (EN vs ID) | [E05_disco_elysium_side_by_side.md](evals/sample-outputs/E05_disco_elysium_side_by_side.md) | 0 `KERAS` (`--fiksi`); suara tokoh, penanda wacana, `*...*`, dan `—` terjaga |

---

## Pemeriksa Otomatis (`periksa.py`)

`bahasa-inti` menyertakan skrip Python 3 tanpa dependensi eksternal untuk memindai ejaan baku, bentuk kata, dan pola klise:

```bash
python skills/bahasa-inti/scripts/periksa.py --ragam konsultatif -- path/ke/naskah.md
```

Opsi berguna:
- `--ragam {beku,resmi,konsultatif,santai,akrab}`: sesuaikan dengan ragam naskah.
- `--seo`: tambahkan pemeriksaan kapitalisasi judul artikel.
- `--fiksi`: mode lokalisasi fiksi/narasi game (mengizinkan em-dash dialog dan penyesuaian prosa fiksi).
- `--kamus path/ke/kamus.json`: tambahkan daftar kata khusus proyek (`{"tidak_baku": "baku"}`) di luar daftar bawaan.

Untuk kata atau serapan baru yang tidak tercakup di daftar bawaan, `bahasa-inti` mengarahkan agent menerapkan rumus morfologi terlebih dahulu, lalu menandai kata yang masih meragukan di bagian **Perlu Verifikasi KBBI** agar pengguna dapat memastikannya di KBBI VI/PASTI atau menambahkannya ke berkas `--kamus` proyek (tanpa mengambil konten eksternal secara otomatis).

---

## Sumber Rujukan & Atribusi

Detail lengkap seluruh sumber primer (tautan resmi Badan Bahasa, publikasi akademik linguistik & penerjemahan, IGDA Localization SIG, Netflix Indonesian Timed Text Style Guide, Google Search Central, `agentskills.io`, dan atribusi adaptasi dari [alvinindra/bahasa-skills](https://github.com/alvinindra/bahasa-skills)) beserta pemetaannya ke tiap berkas skill terdokumentasi di **[docs/REFERENSI.md](docs/REFERENSI.md)**.

---

## Lisensi

MIT
