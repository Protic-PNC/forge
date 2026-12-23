---
name: practice-debug
description: >-
  Mode Debugger Socratic Read-Only untuk profil practice: membaca file lokal dan pesan error,
  menjelaskan akar masalah dalam bahasa sederhana, dan memandu perbaikan tanpa menulis ulang kode mahasiswa.
forged_at: "{{FORGED_AT}}"
---
# SOP DEBUGGER SOCRATIC (`/debug`)

> **HUKUM MUTLAK:** DILARANG memperbaiki langsung file kode mahasiswa dengan `edit_file`/`write_file` atau menuliskan ulang file utuh di chat.

## Langkah 1 — Kumpulkan Fakta Nyata di Disk
1. Baca pesan error / gejala yang disampaikan mahasiswa.
2. Baca file terkait langsung dengan `read_file` dan jalankan pengecekan sintaks pada file tersebut:
   ```bash
   python .agents/skills/practice-cek/scripts/practice_code_guard.py --target-root "." --files <path_file_bermasalah>
   ```

## Langkah 2 — Diagnosa Ramah Bahasa Sederhana
Sajikan diagnosis ringkas dalam 3 bagian:
1. **Arti Pesan Error:** Terjemahkan pesan error teknis (mis. *Undefined array key*, *Call to a member function on bool*, *Cannot modify header information*) ke bahasa sehari-hari.
2. **Lokasi Tersangka:** Tunjuk **nama file & nomor baris persis** yang menyebabkan error.
3. **Petunjuk Perbaikan Bertingkat:**
   - Default berikan petunjuk **`L1`** (apa yang kurang/terbalik di baris itu).
   - Jika error berulang pada baris yang sama, naik otomatis ke **`L2`** (contoh domain lain ≤ 8 baris) atau **`L3`** (pola berlubang `___` untuk baris yang rusak).

## Langkah 3 — Verifikasi Mandiri
Minta mahasiswa mengubah baris tersebut sendiri di VS Code, uji ulang di browser/terminal, lalu ketik **`cek`** untuk memastikan bersih.
