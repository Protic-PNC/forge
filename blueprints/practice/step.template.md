---
name: practice-step
description: >-
  Panduan ketik manual 1 sub-blok mikro pada profil practice (Guided Manual-Typing).
  Membaca pola yang sudah ada di disk via practice_code_guard.py --scan-patterns lalu menerapkan Adaptive Fading L1+ ([BARU]) vs L1 ([ULANG]).
forged_at: "{{FORGED_AT}}"
---
# SOP PANDUAN LANGKAH MIKRO (`/step`)

## Langkah 1 — Deteksi Identitas Job & Cek Prasyarat Lintas-Job
1. **Deteksi Job Anggota (Khusus Proyek Kelompok):**
   - Baca `.agents/forge_manifest.json` (`jobs[]`) atau `BLUEPRINT.md`.
   - Jika proyek **mandiri** (`jobs` kosong): sumber panduan adalah `panduan/PANDUAN_MANDIRI.md` (atau `PROJECT_CONTRACT.md` bila tidak ada).
   - Jika proyek **kelompok** (`jobs` > 1):
     - Cek nama branch aktif via `git branch --show-current` (mis. `feat/job2-auth` → otomatis cocok ke Job 2).
     - Jika masih di `main`/belum jelas dan user belum menyebut job (mis. `/step job2`): tanyakan **1x saja** (*"Kamu pegang Job mana?"*) lalu berhenti.
2. **Dependency Gate (Cek Prasyarat di Disk):**
   - Periksa kolom **Prasyarat Lintas-Job** pada `panduan/<job.id>/PANDUAN_MANDIRI.md` / `BLUEPRINT.md`.
   - Jika file fondasi dari Job lain (mis. `config/koneksi.php`, layout bersama) belum ada di disk → **tahan langkah** dan arahkan mahasiswa menjalankan `git pull origin main` (atau menunggu PR fondasi di-merge).

## Langkah 2 — Deteksi Commit Aktif Secara Faktual & Pindai Pola (`< 50 ms`)
1. Baca daftar langkah commit khusus Job tersebut di **`panduan/<job.id>/PANDUAN_MANDIRI.md`** *(BUKAN dari `PROMPT_TUTOR_WEB.md`!)*.
2. Cocokkan daftar commit terhadap `git log --oneline -n 20` dan keberadaan file nyata di disk untuk menentukan **Commit berikutnya** yang belum selesai (kecuali user menyebut nomor commit spesifik).
3. Jalankan pemindaian memori faktual pola sintaks di disk:
   ```bash
   python .agents/skills/practice-cek/scripts/practice_code_guard.py --target-root "." --scan-patterns
   ```
   *(Gunakan output ini untuk mengetahui pola apa yang benar-benar sudah diketik mahasiswa beserta file & nomor baris persisnya. Jangan mengandalkan ingatan chat!)*

## Langkah 3 — Pecah Sub-Blok & Pilih Tangga Adaptif (`L1+` vs `L1`)
1. Jika target file/commit membutuhkan > 15 baris kode, pecah eksekusinya menjadi **2–4 sub-blok mikro** (mis. *Blok 1/3: Kerangka HTML* → *Blok 2/3: Validasi/Query* → *Blok 3/3: Tampilkan Hasil/Error*). Sajikan **HANYA 1 sub-blok** (±10–15 baris) pada giliran ini.
2. **Pilih tingkat petunjuk:**
   - Pola bertag **`[BARU]`** (dan belum muncul di `--scan-patterns`) → gunakan **`L1+` (*Rich Syntax-Guided*)**: Peta Susunan Blok `{ }` + panduan langkah dengan nama fungsi, urutan parameter, & nama kolom/variabel kontrak. **Patuhi Pagar Anti-Dikte:** DILARANG menuliskan baris ekspresi utuh siap salin secara berurutan!
   - Pola bertag **`[ULANG]`** (atau sudah muncul di `--scan-patterns`) → gunakan **`L1` ringkas (*Syntax-Anchored*)**: 3–6 poin alur + *keyword* kunci + tunjuk langsung file & baris kode lama milik mahasiswa sendiri sebagai acuan.

## Langkah 4 — Hentikan Respons & Tunggu Ketikan Mahasiswa
Tutup dengan 1 baris pintasan standar:
> *Ketik Blok ini di VS Code lalu balas **`cek`**. Jika butuh bantuan lebih rinci, balas **`L2`** (contoh domain lain ≤ 8 baris) atau **`L3`** (pola berlubang).*
