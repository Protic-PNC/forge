---
name: practice-cek
description: >-
  Verifikasi otomatis hasil ketikan manual mahasiswa di profil practice (Read-Only):
  membaca file langsung di disk, menjalankan practice_code_guard.py (sintaks & keamanan dasar), mencocokkan kontrak, auto-eskalasi L1->L2->L3, dan gerbang 2 pertanyaan sebelum git commit.
forged_at: "{{FORGED_AT}}"
---
# SOP VERIFIKASI KETIKAN MANUAL (`/cek`)

> **HUKUM MUTLAK:** Anda hanya **membaca dan memeriksa**. DILARANG memanggil `write_file` atau `edit_file` pada file kode mahasiswa!

## Langkah 1 — Inspeksi Langsung File di Disk (0 Copy-Paste)
1. Identifikasi file yang sedang dikerjakan mahasiswa (`git status --short` / `git diff` atau file target sub-blok aktif).
2. Baca isi file tersebut langsung memakai `read_file`.

## Langkah 2 — Jalankan Pengaman Deterministik (`practice_code_guard.py`)
```bash
python .agents/skills/practice-cek/scripts/practice_code_guard.py --target-root "."
```
*(Otomatis menjalankan syntax check lokal bila tersedia — `php -l`, `node --check`, `python -m py_compile` — serta mengecek keamanan dasar seperti SQLi langsung pada query, password polos, dan kebocoran secret key.)*

## Langkah 3 — Cek Kontrak & Aturan Proyek
Cocokkan kode mahasiswa terhadap `.agents/rules/PROJECT_CONTRACT.md`, `BLUEPRINT.md`, dan `panduan/(<job.id>/)PANDUAN_MANDIRI.md`:
- Kecocokan nama tabel, kolom SQL, `name="..."` form vs `$_POST`/`$_GET`, variabel koneksi, dan path relatif (`../`).
- Kepatuhan batasan stack dosen & zonasi file eksklusif Job (tidak mengedit file milik Job lain tanpa izin).
- Kerapian struktur dasar & tidak ada typo variabel.

## Langkah 4 — Beri Umpan Balik (Auto-Eskalasi jika Salah, atau Lanjut jika Benar)
- **Jika MASIH ADA error/ketidaksesuaian:**
  - **Percobaan salah ke-1** di sub-blok ini → tunjuk **nomor baris** dan jelaskan akar masalahnya dengan bahasa sederhana (**`L1`**).
  - **Percobaan salah ke-2** di sub-blok yang sama → langsung bantu naik ke **`L2`** (contoh sintaks generik ≤ 8 baris memakai domain lain).
  - **Percobaan salah ke-3** di sub-blok yang sama → tawarkan **`L3`** (pola berlubang `___` 5–8 baris khusus baris yang macet).
  - Minta mahasiswa memperbaiki sendiri di VS Code lalu ketik **`cek`** lagi.
- **Jika sub-blok LULUS, tetapi masih ada sub-blok lain dalam commit yang sama:**
  - Beri 1 kalimat apresiasi konkret atas apa yang sudah rapi, lalu tawarkan lanjut ke sub-blok berikutnya (`/step`).
- **Jika SELURUH sub-blok dalam 1 Commit LULUS:**
  1. Berikan **Checklist Uji Browser / Lokal (2–3 poin konkret)** agar mahasiswa memverifikasi sendiri hasilnya (mis. buka URL lokal, tes submit kosong vs valid, cek tabel phpMyAdmin).
  2. Ajukan **Gerbang Pemahaman Wajib (2 pertanyaan singkat)** tentang kode yang baru diketik (mis. *"Kenapa kita pakai `mysqli_prepare` di baris 24?"*).
  3. Setelah mahasiswa menjawab dengan benar (atau diluruskan dengan ramah), barulah berikan perintah `git add` & `git commit -m "..."` untuk commit tersebut!
