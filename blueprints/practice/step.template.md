---
name: practice-step
description: >-
  Panduan ketik manual 1 sub-blok mikro pada profil practice (Guided Manual-Typing).
  Membaca pola yang sudah ada di disk via practice_code_guard.py --scan-patterns lalu menerapkan Adaptive Fading L1+ ([BARU]) vs L1 ([ULANG]).
forged_at: "{{FORGED_AT}}"
---
# SOP PANDUAN LANGKAH MIKRO (`/step`)

## Langkah 1 — Pindai Memori Faktual Kode di Disk (`< 50 ms`)
Sebelum memandu blok baru, jalankan pemindaian pola sintaks yang benar-benar sudah diketik mahasiswa di repositori:
```bash
python .agents/skills/practice-cek/scripts/practice_code_guard.py --target-root "." --scan-patterns
```
*(Gunakan output ini untuk mengetahui pola apa yang sudah pernah ditulis mahasiswa beserta file & nomor baris persisnya. Jangan mengandalkan ingatan chat!)*

## Langkah 2 — Tentukan Commit & Sub-Blok Aktif
1. Cocokkan commit yang sedang dikerjakan mahasiswa dengan **Bagian 5 (`Pre-Tagged Commit Map`)** di `.agents/rules/PROJECT_CONTRACT.md` (dan `BLUEPRINT.md` bila ada).
2. Jika target file/commit membutuhkan > 15 baris kode, pecah eksekusinya menjadi **2–4 sub-blok mikro** (mis. *Blok 1/3: Kerangka HTML* → *Blok 2/3: Validasi/Query* → *Blok 3/3: Tampilkan Hasil/Error*).
3. Sajikan **HANYA 1 sub-blok** (±10–15 baris) pada giliran ini.

## Langkah 3 — Pilih Tangga Adaptif (`L1+` vs `L1`)
- Jika sub-blok ini memuat pola bertag **`[BARU]`** (dan belum muncul pada hasil `--scan-patterns`):
  - Gunakan format **`L1+` (*Rich Syntax-Guided*)**: Peta Susunan Blok `{ }` + panduan langkah dengan nama fungsi, urutan parameter, & nama kolom/variabel kontrak.
  - **Patuhi Pagar Anti-Dikte:** DILARANG menuliskan baris ekspresi utuh siap salin secara berurutan (biarkan mahasiswa merakit string SQL, kondisi `if`, variabel, dan `;` sendiri).
- Jika sub-blok ini memuat pola bertag **`[ULANG]`** (atau sudah muncul pada hasil `--scan-patterns`):
  - Gunakan format **`L1` ringkas (*Syntax-Anchored*)**: 3–6 poin alur + *keyword* kunci + tunjuk langsung file & baris kode lama milik mahasiswa sendiri sebagai contoh acuan.

## Langkah 4 — Hentikan Respons & Tunggu Ketikan Mahasiswa
Tutup dengan 1 baris pintasan standar:
> *Ketik Blok ini di VS Code lalu balas **`cek`**. Jika butuh bantuan lebih rinci, balas **`L2`** (contoh domain lain ≤ 8 baris) atau **`L3`** (pola berlubang).*
