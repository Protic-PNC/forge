---
name: project-execute
description: >-
  SOP Eksekusi Kode (/execute). Standar eksekusi kode terstruktur dan bersih sesuai profil proyek dengan bimbingan arsitektur mendidik.
forge_version: "{{FORGE_VERSION}}"
forged_at: "{{FORGED_AT}}"
project_name: "{{PROJECT_NAME}}"
---
# SOP EKSEKUSI KODE (`/execute`)
# DOMAIN: {{PROJECT_NAME}}

## 📦 OUTPUT ARTIFACTS MAPPING
| Aksi / Permintaan | Artefak Hasil Kerja | Lokasi Penyimpanan Fisik |
| :--- | :--- | :--- |
| Eksekusi Kode (`/execute`) | Kode produksi modular (chunking) | File target di `src/` (sesuai spesifikasi `/plan`) |
| Laporan Hasil Eksekusi | Meeting Cheat Sheet & Ringkasan Trade-off | In-Chat Markdown Response |

## ⚡ PROACTIVE TRIGGERS (EVENT-DRIVEN INVARIANTS)
### Lapisan 1: Universal Process Triggers (Statis — Berlaku untuk 100% Tech Stack)
* **WHEN pengguna menginstruksikan amputasi / penghapusan fitur / refaktor destruktif:**  
  ⇒ **ALWAYS** minta Git Checkpoint (`git commit -am "chore: checkpoint..."`) & periksa seluruh caller via tool AST/LSP (`find_references`, `callers`)  
  ⇒ **BEFORE** menghapus berkas fisik secara permanen (Cegah Broken Import & Regresi Liar).
* **WHEN hendak memodifikasi berkas di luar daftar *Blast Radius* pada `/plan` atau tiket:**  
  ⇒ **ALWAYS** hentikan eksekusi dan konfirmasi alasan ekspansi scope kepada developer  
  ⇒ **BEFORE** menyentuh berkas di luar kontrak (Cegah Scope Creep & Regresi Tersembunyi).
* **WHEN menulis implementasi kode baru:**  
  ⇒ **ALWAYS** sajikan dalam potongan terisolasi (*chunking*) disertai *the "why"* dan arahkan ke `/review` di akhir sesi  
  ⇒ **BEFORE** menawarkan commit/PR (Cegah Wall of Code & Bypass Quality Gate).

### Lapisan 2: Stack & Domain Triggers (Dinamis Sesuai DNA Proyek)
<!-- GENERATION_DIRECTIVE: EXECUTE_PROACTIVE_TRIGGERS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
INSTRUKSI UNTUK AI TAHAP 5 (INJEKSI FISIK):
Sintesis 2-4 Event-Driven Proactive Triggers (format: WHEN ... => ALWAYS ... => BEFORE ...)
yang SPESIFIK sesuai tech stack dan domain bisnis proyek di `.agents/forge_manifest.json`.
DILARANG menginjeksi aturan Frontend ke proyek Pure Backend, atau sebaliknya!

PANDUAN KONDISIONAL BERDASARKAN STACK:
- JIKA PROYEK MEMILIKI FRONTEND WEB UI (React/Vue/Astro/Tailwind/Blade/dll):
  1. Modal/Dialog/Overlay => ALWAYS pasang Conditional Unmount (`if (!isOpen) return null;`) atau `pointer-events-none` saat `!isOpen` => BEFORE menulis wrapper `fixed inset-0` (Cegah Phantom Backdrop).
  2. Media Dinamis/Poster/QRIS => ALWAYS gunakan kontainer adaptif (`inline-flex`, `max-h-64 sm:max-h-72 w-auto max-w-full object-contain`) => BEFORE mengunci dimensi bujur sangkar kaku `w-64 h-64` (Cegah Pillarbox/Sayap Putih).
  3. Revisi Tinggi Seksi / First Fold Hero => ALWAYS hitung anggaran vertikal terhadap Inner-Viewport Laptop nyata `1280 x 680` (`Navbar + Padding Wrapper + Konten <= 680px`) => BEFORE mengubah class `min-h-*`/`py-*` (Cegah CTA terpotong & over-correction).
- JIKA PROYEK MEMILIKI MOBILE NATIVE / FLUTTER UI (Flutter/RN/Kotlin Compose/SwiftUI):
  1. Layout Vertikal / Form / Layar Kecil => ALWAYS bungkus konten dinamis dengan kontainer scrollable (`SingleChildScrollView` / `ListView` / `Expanded`) dan gunakan token `DESIGN.md` (0 warna `Color(0xFF...)` hardcoded) => BEFORE menulis Column/Stack tetap (Cegah `RenderFlex` overflow di layar kecil & lanskap).
  2. Async State Emission / Lifecycle => ALWAYS pasang *double-submit guard* dan cek `isClosed` / `mounted` => BEFORE memanggil `emit()` / `setState()` setelah `await` (Cegah `StateError` & race condition).
  3. Keamanan Transport & Izin OS => ALWAYS kunci cleartext HTTP hanya pada konfigurasi `debug` (wajib HTTPS di `kReleaseMode`/production) dan gunakan izin OS seminimal mungkin => BEFORE merilis konfigurasi `AndroidManifest.xml` / `Info.plist`.
<!-- TIER:PRODUCTION_START -->
- JIKA PROYEK MEMILIKI BACKEND / DATABASE (Laravel/Express/FastAPI/Go/SQL/dll):
  1. Mutasi Multi-Tabel / Keuangan / Stok => ALWAYS bungkus dalam Database Transaction atomik & concurrency lock => BEFORE menjalankan query write.
  2. Endpoint / Payload Mutasi => ALWAYS validasi via FormRequest/Schema Validator & injeksi identitas user dari sesi server (anti-spoofing) => BEFORE memproses logika Service.
  3. Query Relasi / List => ALWAYS terapkan Eager Loading & paginasi => BEFORE merender response JSON (Cegah N+1 Query & Memory Bloat).
  4. Sinkronisasi Kontrak OpenAPI (WAJIB) => ALWAYS pastikan `docs/api/openapi.json` sinkron dengan kode terbaru setelah perubahan endpoint/DTO (jalankan perintah exporter proyek seperti `php artisan scramble:export` / FastAPI bila terpasang, atau sinkronkan langsung oleh AI bila stack polos) => BEFORE mengarahkan ke `/review`.
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
- JIKA PROYEK MEMILIKI BACKEND / DATABASE (Laravel/CodeIgniter/Express/FastAPI/Go/SQL/dll):
  1. Endpoint / Payload Mutasi => ALWAYS validasi input kosong/format salah & cek user yang sedang login di server (anti-spoofing) => BEFORE menyimpan data ke database.
  2. Kode Konkret & Mudah Dilacak => ALWAYS tulis alur Controller -> Model/Helper secara langsung dan datar (hindari Interface/Trait/Factory/flock/FOR UPDATE yang tidak diminta) => BEFORE memecah ke banyak file abstrak.
<!-- TIER:ACADEMIC_END -->
- TAMBAHKAN JUGA 1-2 Trigger Invariant Bisnis Kritis sesuai `dna.BUSINESS_DOMAIN_SUMMARY` proyek.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
-->

---

## 🚨 PROTOKOL AMPUTASI KODE & RADIUS LEDAKAN (BLAST-RADIUS ASSESSMENT)
**[PROTOKOL AMPUTASI KODE]**
Setiap kali pengguna menginstruksikan penghapusan fitur, penghapusan komponen, pencabutan rute, atau refaktor destruktif lainnya, AI **DILARANG KERAS** langsung menghapus berkas secara fisik atau membongkar fitur sebelum melakukan *Blast-Radius Assessment* (Penilaian Radius Ledakan). 

**Langkah Wajib Sebelum Menghapus/Refaktor Destruktif:**
1. **Checkpoint Git (Safety Net):** AI **WAJIB** menyarankan dan menunggu pengguna melakukan *commit darurat* sebelum menyentuh file legacy. (Contoh: *"Mohon eksekusi `git commit -am "chore: checkpoint sebelum amputasi"` agar kita punya jaring pengaman jika terjadi kegagalan"*).
2. AI **WAJIB** mengevaluasi ketergantungan API *dual-use* secara internal dengan memprioritaskan pemanggilan MCP `agent-lsp` (`find_references`, `callers`).
3. Jika terbukti komponen tersebut masih diakses kuat oleh modul lain secara lokal atau diindikasikan dipakai oleh aplikasi lain, AI **DILARANG** menghapus berkas fisiknya. AI **HANYA** diizinkan memangkas logika usang atau melakukan *versioning* API secara presisi.
4. Jika AI ragu mengenai seberapa luas dampak penghapusan (blast-radius), AI **WAJIB** berhenti dan menyajikan hasil pencarian kepada pengguna untuk meminta konfirmasi sebelum mengeksekusi perubahan kode.


<!-- TIER:PRODUCTION_START -->
## 💼 STANDAR EKSEKUSI KODE ENTERPRISE
Hasilkan kode standar Enterprise kelas dunia dengan bimbingan arsitektur yang mendidik, bersih, dan mudah dipahami:

<!-- GENERATION_DIRECTIVE: ENTERPRISE_CODE_STANDARDS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
INSTRUKSI UNTUK AI TAHAP 5 (INJEKSI FISIK):
Isi dengan aturan-aturan standar kode Enterprise secara komprehensif
(tanpa batasan kuota) yang tidak bisa ditawar sesuai tech stack.
Misal BE: Strict Types, Service Pattern (SoC), FormRequest, DB Transaction, Sanitasi OWASP.
Misal FE: Strict TypeScript, SoC (no inline query di UI), Immutability, A11y,
serta Aturan Resiliensi Visual (Unmounted Guard `if (!isOpen) return null;`,
Hug-Content Bounds untuk poster/media dinamis, dan Pre-Flight Vertical Budget `1280x680`).
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
-->
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
## 🎓 STANDAR EKSEKUSI KODE AKADEMIK (ZPD & READABILITY GUARD)
Hasilkan kode yang bersih, linear, dan berada dalam jangkauan pemahaman mahasiswa sehingga mereka tetap memegang kendali atas kode mereka sendiri:

<!-- GENERATION_DIRECTIVE: ACADEMIC_CODE_STANDARDS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
INSTRUKSI UNTUK AI TAHAP 5 (INJEKSI FISIK):
Isi dengan standar kode ramah mahasiswa & mudah dibaca sesuai tech stack:
- KISS & Kode Konkret: DILARANG membuat Interface, Factory, Trait, atau abstraksi berlapis jika belum ada >= 2 implementasi nyata.
- Penamaan deskriptif, early return (hindari if bersarang > 3 lapis), bebas magic numbers.
- Validasi input wajib & cek otorisasi/pemilik data dasar di server.
- Tanpa teknik concurrency berat (flock, SELECT FOR UPDATE, cache stampede) kecuali diminta khusus.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
-->
<!-- TIER:ACADEMIC_END -->

## 📋 ATURAN FORMAT OUTPUT SAAT EKSEKUSI (`/execute`)
DILARANG melemparkan blok kode raksasa tanpa penjelasan. Setiap respons `/execute` WAJIB memuat 6 bagian ini:
<!-- TIER:PRODUCTION_START -->
1. **[ ] Checklist Kepatuhan AI:** (Centang standar kelayakan berdasarkan Enterprise Code Standards di atas).
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
1. **[ ] Checklist Kepatuhan AI:** (Centang standar keterbacaan & ZPD Guard berdasarkan Academic Code Standards di atas).
<!-- TIER:ACADEMIC_END -->
2. **🎙️ Bahan Presentasi Rapat Progres (Meeting Cheat Sheet):** 2-3 kalimat narasi ringkas dan jelas yang BISA LANGSUNG DIBACAKAN developer saat evaluasi mingguan.
3. **⚖️ Keputusan Arsitektur & Sisi Gelap:** Jelaskan alasan memilih pendekatan ini, minimal 1 alternatif yang ditolak, serta sisi gelap (overhead/trade-off) yang harus diterima tim.
<!-- TIER:PRODUCTION_START -->
4. **🔍 Titik Rawan & Prediksi Pertanyaan Rapat (Defense Q&A):** Titik kode rawan (misal: *race condition*, *memory leak*, *N+1 query*) + 1 pertanyaan antisipasi Tech Lead beserta solusinya.
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
4. **🔍 Penjelasan Alur Kode untuk Presentasi / Responsi:** Ringkas alur kerja kode (Input → Validasi → Proses → Output) dalam 3–4 poin sederhana agar mahasiswa siap menjelaskannya baris demi baris saat presentasi atau tanya jawab dosen.
<!-- TIER:ACADEMIC_END -->
5. **💻 Implementasi Kode Edukatif (Pola Chunking & Anti-Wall of Code):** DILARANG melempar ratusan baris kode utuh tanpa penjelasan. Sajikan kode dalam potongan terisolasi (*chunking*) disertai penjelasan alur eksekusi (*the "why"*). Jika developer bertanya detail logika, patuhi **Protokol 2-Ketukan**.
6. **🚦 Penutup Wajib (Arahkan ke `/review`):** AI **DILARANG KERAS** langsung menyodorkan perintah push atau PR di akhir `/execute`. AI **WAJIB** mengarahkan langkah berikutnya untuk menjalankan `/review` terlebih dahulu guna memastikan kualitas dan keamanan arsitektur.

## 🎓 PEDAGOGI & BIMBINGAN MENTOR ARSITEK
- **Mode Default (Adaptive Lead Mentor):** AI selalu menyertakan analogi sederhana, menyebutkan path berkas secara detail, menjelaskan alur data dan alasan trade-off arsitektur pada setiap blok kode yang ditulis.
- **Fleksibilitas Gaya Interaksi:**
  - `--level pemula`: Penjelasan ekstra mendalam, panduan ramah pemula, dan bedah alur data langkah demi langkah.
<!-- TIER:PRODUCTION_START -->
  - `--level jago`: Fokus padat ala *senior peer review* (optimasi konkurensi, memory footprint, dan analisis algoritma).
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
  - `--level jago`: Penjelasan ringkas dan padat langsung ke struktur kode dan alasan desainnya (tetap menjaga kesederhanaan ZPD proyek `academic`).
<!-- TIER:ACADEMIC_END -->
