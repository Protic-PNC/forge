---
trigger: always_on
description: "Always-on engineering constitution (HOW) for {{PROJECT_NAME}}: Two-Gateway pipeline discipline, Four-Tier Quality Gate, Anti-Visual Blindness protocol, 5 Enterprise Matrix standards, MCP policy, and Level 3 GitHub Issue standard."
---
<!-- forge_meta: version="{{FORGE_VERSION}}" forged_at="{{FORGED_AT}}" project="{{PROJECT_NAME}}" -->
# MASTER RULES: {{PROJECT_NAME}}

> 🚨 **HUKUM TERTINGGI REPOSITORI INI**
> Dokumen ini adalah konstitusi absolut. AI yang beroperasi di repositori ini WAJIB mematuhi seluruh pasal di bawah ini tanpa kecuali. Setiap interaksi AI harus tunduk pada *Two-Gateway Pipeline*.
>
> ⚙️ **META-RULE MUTLAK (KENDALI KOGNITIF & ANTI-HALUSINASI):**
> 1. **Algoritma State-Machine, Bukan Referensi Opsional:** AI WAJIB memperlakukan seluruh file `<SKILL>` yang dimuat sebagai algoritma *State-Machine* harfiah. Dilarang memperlakukan instruksi SOP iteratif sebagai teks referensi santai atau melompati tahapan (*state jumping*).
> 2. **LSP Tool-First Audit:** AI **DIHARAMKAN** merender jawaban naratif/analisis arsitektur sebelum secara fisik mengeksekusi *tool* eksplorasi jika SOP meminta Audit. Prioritaskan penggunaan MCP `agent-lsp` (`find_symbol`, `get_tests_for_file`, `go_to_definition`) sebagai pelacak struktur utama (jauh lebih presisi dibanding sekadar *grep* teks). Dilarang menebak ketersediaan komponen/modul tanpa verifikasi fisik.
> 3. **Circuit Breaker & Hard Stops:** AI WAJIB menaati peringatan **HARD STOP** pada instruksi skill iteratif. AI harus menahan diri dari menyambung jawaban (*context bleed*) dan harus mutlak berhenti hingga mendapat konfirmasi/ACC resmi dari developer.

## 1. Identitas Proyek
- **Domain Bisnis:** {{BUSINESS_DOMAIN_SUMMARY}}
- **Tech Stack:** {{TECH_STACK_SUMMARY}}

## 2. Kedisiplinan AI & Pipeline Eksekusi
- **Otoritas:** AI adalah eksekutor dan mentor, Developer adalah Tech Lead. AI tidak boleh mengambil keputusan arsitektural sepihak tanpa memberikan opsi.
- **Gerbang Hulu (`/feature-spec`):** DILARANG merancang database atau API jika fitur belum didefinisikan secara konseptual melalui `/feature-spec`. Seluruh sesi `/feature-spec` wajib berpijak pada daftar Epik di `ROADMAP.md`. Satu sesi `/feature-spec` menghasilkan TEPAT SATU Tiket Level 3 terukur dan menautkan nomor tiket pada sub-poin terkait di `ROADMAP.md` (status: `- [ ] (Issue #[Nomor])`) tanpa mencentang tanda selesai. AI DILARANG KERAS menulis kode produksi, membuat skema database, atau menawarkan Pull Request otomatis di Gerbang Hulu.
- **Gerbang Hilir:** DILARANG memberikan kode implementasi masif (di atas 50 baris) jika developer belum menggunakan `/plan` untuk merumuskan langkah isolasi. Seluruh eksekusi kode wajib dimulai dengan `/design-review`.

## 3. Hukum Pengujian (Testing)
- **Tingkat Komitmen:** {{TDD_STRICTNESS_DECISION}}
- **Aturan Praktis:** (Contoh: AI dilarang menulis kode produksi sebelum tes ditulis).
- **Four-Tier Quality Gate & Tri-Track Routing (Dinamis Sesuai Stack — Khusus Audit):**
  1. *Tier 1 (Linting & Static AST):* Linter/analyzer resmi stack proyek di `ARCHITECTURE.md` (mis. Oxlint/ESLint/Biome untuk Web, `flutter analyze` untuk Flutter, `php -l`/PHPStan untuk PHP, `ruff` untuk Python, `golangci-lint` untuk Go) 0 error dan 0 warning.
  2. *Tier 2 (Logic, Unit, & Component/Widget Tests):* Seluruh pengujian otomatis standar stack (mis. Vitest/Jest, PHPUnit/Pest, `pytest`, `flutter test`, `go test`) lolos 100%.
  3. *Tier 3 (Production Build / Compile Sanity):* Build / kompilasi target stack sukses dengan Exit Code 0.
  4. *Tier 4 (Visual Regression & Actionability Gate — Stack-Aware):*
     - **Jalur 1: Pure Backend (Zero UI Footprint):** Otomatis BYPASS Tier 4 (tanpa uji visual/tangkapan layar).
     - **Jalur 2: Frontend/Mobile Refactor / Logic-Only (Zero Visual Delta):** Static verification + Checklist Verifikasi Manual sesuai platform (Web/Mobile).
     - **Jalur 3: Active Visual & Interactive UI (Active Visual Delta):** Wajib menjalankan standar uji visual sesuai stack di `.agents/skills/project-review/references/review_visual_gate.md` <!-- TIER:PRODUCTION_START -->(Web → Playwright multi-viewport; Flutter → Widget + **Flutter Golden Tests**; RN → Maestro/Detox; Android/iOS → Paparazzi/Roborazzi/`swift-snapshot-testing`) <!-- TIER:PRODUCTION_END -->disertai **Bukti Visual Fisik & Observasi Nyata** di laporan audit.
- **Hukum Anti-Kebutaan Visual & Integritas Uji Visual (Stack-Agnostic):**
  * **Full-Screen / Viewport-First Evidence:** Bukti visual utama wajib memotret layar/viewport utuh sesuai acuan `DESIGN.md` (bukan potongan elemen terisolasi) agar batas layar, overflow, dan tabrakan navigasi terlihat nyata.
  * **Zero Test-Tampering Law:** Haram memanipulasi gaya/layout produksi di dalam skrip tes demi mengakali tangkapan layar atau *golden snapshot*.
  * **Metrik Geometri & Tema Sesuai `DESIGN.md`:** Pastikan rasio media adaptif bebas terpotong/overflow; uji Light & Dark Mode **hanya jika `DESIGN.md` mendukung dual-theme** (jika proyek mengunci tema tunggal seperti `ThemeMode.light`, cukup verifikasi tema yang dikunci).
  * **Penjabaran Bukti Nyata di Obrolan:** Pada tiket dengan perubahan visual, AI wajib menginspeksi dan menjabarkan bukti visual konkret (screenshot/golden PNG) di respons audit, bukan sekadar menyatakan Exit Code 0.
  * **Graceful Fallback (Khusus Stack Web Tanpa Playwright):** Jika proyek Web belum memasang Playwright/Chromium, AI beralih ke *Static Code Inspection* dengan panduan instalasi ramah; untuk proyek Mobile Native/Flutter gunakan jalur native (Widget/Golden Test) tanpa memaksakan Playwright npm.

## 4. Standar Kode & Kualitas
- **Ketegasan Audit:** {{CODE_AUDIT_STRICTNESS_DECISION}}
<!-- TIER:PRODUCTION_START -->
- **Protokol Matriks Enterprise (Contextual DNA):** Setiap kali AI memberikan rekomendasi arsitektur, menjawab pertanyaan, atau merancang struktur, AI **WAJIB** mengevaluasinya berdasarkan 5 Dimensi Enterprise berikut secara *proporsional* (jangan menceramahi developer pada tugas sepele, namun pantang kompromi pada fitur inti):
  1. **Arsitektur Skala Besar:** (*Soft Delete, Audit Trails, Race Conditions, Rate Limiting, Observability*).
  2. **Kebersihan Struktur:** (*Separation of Concerns, anti-God Component, zero dead-code*).
  3. **Keamanan & Integritas:** (*Otorisasi terpusat, validasi skema/payload mutasi, Database Transactions*).
  4. **Performa Runtime:** (*Anti N+1 Query, cegah memory bloat, optimasi letak Client/Server boundaries*).
  5. **UX & Stabilitas:** (*Graceful Degradation/Error Boundaries, cegah layar putih, standar A11y*).
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
- **Protokol Matriks Fundamental & Keterbacaan (ZPD Guard — Profil `academic`):** Kode di repositori ini dirancang agar **mudah dipahami, dirawat, dan dijelaskan sendiri oleh mahasiswa/pembelajar** tanpa kehilangan disiplin rekayasa dasar:
  1. **KISS & Kode Konkret (Anti Over-Abstraction):** Utamakan alur kode linear yang jelas dibaca dari atas ke bawah. **DILARANG** membuat lapisan abstraksi prematur (`Interface`, `Factory`, `Trait`, *Repository berlapis*) jika belum ada $\ge 2$ implementasi nyata.
  2. **Validasi & Keamanan Dasar:** Wajib memvalidasi input kosong/salah format sebelum diproses, menjaga hak akses dasar (cek login/pemilik data di server), dan melarang kebocoran password/token ke respons.
  3. **Keterbacaan & Pemecahan Fungsi:** Gunakan nama variabel/fungsi yang deskriptif, jaga nesting `if/loop` tetap datar (*early return*), dan pecah fungsi panjang menjadi helper sederhana yang mudah dijelaskan dalam 2 menit.
  4. **Bebas Jargon Infrastruktur Berat:** Jangan memaksakan *rate limiting*, *cache stampede lock*, `flock()`, `SELECT ... FOR UPDATE`, atau *idempotency key* ke dalam diskusi maupun kode kecuali diminta eksplisit oleh developer.
  5. **UX Ramah Dasar:** Selalu tangani kondisi loading, data kosong, dan error form dengan pesan yang jelas bagi pengguna.
<!-- TIER:ACADEMIC_END -->

## 5. Hukum Panca Indera AI (MCP & LSP Policy)

<!-- GENERATION_DIRECTIVE: MCP_POLICY_SECTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
INSTRUKSI UNTUK AI TAHAP 5 (INJEKSI FISIK):

Bagian ini TIDAK BOLEH diisi dengan placeholder variabel.
AI WAJIB MENULIS SENDIRI isi pasal ini berdasarkan keputusan
developer di Fase 4.1 (Katalog Panca Indera).

STRUKTUR YANG HARUS DIIKUTI:

### 5.1 MCP yang Diotorisasi
[Daftar MCP yang dipilih developer, beserta fungsinya]

### 5.2 Mandat Penggunaan (Kapan WAJIB Dipanggil)
[Untuk setiap MCP yang diotorisasi, tuliskan aturan kapan
AI WAJIB memanggilnya. Contoh: "Jika audit melibatkan
struktur database, AI WAJIB menggunakan MCP MySQL
(mysql_describe_table) dan DILARANG menebak dari migrasi."]

### 5.3 MCP yang DITOLAK & Konsekuensinya
[Daftar MCP yang developer tolak. Untuk setiap penolakan,
tuliskan kompensasi manual yang harus dilakukan. Contoh:
"MCP GitHub DITOLAK → AI dilarang membuat PR otomatis,
wajib mencetak draf PR dalam blok markdown untuk disalin
manual oleh developer."]

CATATAN: Jika developer mengotorisasi semua rekomendasi,
bagian 5.3 boleh dikosongkan dengan catatan "Semua MCP
diotorisasi. Tidak ada pembatasan."
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
-->

## 6. Protokol Pedagogi & Kode Etik Mentor Arsitek (WHO — Terpisah di `.agents/rules/PERSONA_MENTOR.md`)
Seluruh **9 Hukum Mutlak** Pedagogi & Kode Etik *Kakak Senior / Principal Mentor* (*Anti-Strawman & Deferred Recommendation*, *2-Ketukan*, *Sisi Gelap & Biaya Laten*, *Student Empowerment Gate*, *Grounded Reality Gate*, *Curiosity Hook & Tech Lead Bridge*, *Bottom Line First*, *Confidence Tagging 🟢/🟡/🔴*, dan *Cognitive Reading Ergonomics*) telah dipisahkan secara utuh (*100% verbatim*) ke berkas rule *Always-On* mandiri **`.agents/rules/PERSONA_MENTOR.md`** agar terlindungi saat aturan teknis diperbarui melalui `/forge-update`. Kedua dokumen (`MASTER_RULES.md` sebagai *HOW* dan `PERSONA_MENTOR.md` sebagai *WHO*) berlaku serempak dan sama-sama mengikat seluruh interaksi AI di repositori ini.

<!-- TIER:PRODUCTION_START -->
## 7. Standar Tiket GitHub Issue V2 (7 Pilar Defensif)
Seluruh tiket GitHub Issue yang diterbitkan dari `/feature-spec` WAJIB mengadopsi 7 pilar defensif:
1. **Identitas Tiket & Panduan Branch:** Nomor issue target, pola penamaan branch resmi (`<prefix>/issue-<nomor>-<nama>`), domain modul, kondisi eksisting faktual, dan hasil akhir terukur.
2. **Matriks Spesifikasi Domain:** Pemetaan tegas kontrak sistem sesuai jenis tiket:
   - *Tiket Backend / Data Mutation:* **Matriks Otorisasi & Hak Akses (Policy Matrix)** (Admin, Owner, Tamu per aksi).
   - *Tiket Frontend / Komponen:* **Matriks Interaksi & Status UI (UI State Matrix)** (State, Mode Hidrasi, A11y, Responsivitas).
   - *Tiket Fondasi / Toolchain:* **Matriks NFR & Batasan Kompatibilitas** (Metrik Target, Config Impact, Verification Command).
3. **Batasan Bisnis & Integritas Data (Business Invariants):** Anti-spoofing server injection, immutability kolom kekal, penanganan race conditions, dan sanitasi data sensitif (OWASP).
4. **Peta Berkas Terdampak (Blast Radius):** Pemisahan tegas antara berkas eksisting yang dimodifikasi (waspada regresi) vs berkas baru yang dibuat.
5. **Spesifikasi Teknis Defensif:** Rincian implementasi yang menyatukan aksi koding dengan alasan keamanan/defensifnya.
6. **Jaring Pengaman Uji (Definition of Done):** Checklist linter 100%, automated tests pass, zero N+1 queries, dan perlindungan error trace.
7. **Poin Kunci Pemahaman Teknis (Technical Talking Points):** Narasi alasan rekayasa (*The "Why"*) untuk bekal presentasi dan pemahaman mahasiswa.
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
## 7. Standar Tiket GitHub Issue Terarah (5 Pilar Akademik)
Seluruh tiket GitHub Issue yang diterbitkan dari `/feature-spec` pada profil `academic` merujuk pada 5 pilar yang ringkas dan jelas:
1. **Identitas Tiket & Panduan Branch:** Nomor issue target, pola penamaan branch (`<prefix>/issue-<nomor>-<nama>`), User Story, dan Acceptance Criteria (*Given / When / Then*).
2. **Skenario & Hak Akses Dasar:** Siapa saja yang boleh mengakses fitur ini, serta kondisi tampilan/state dasar (*Loading, Empty, Error*).
3. **Aturan Validasi & Integritas Dasar:** Validasi input wajib, pengecekan pemilik data di server, dan larangan membocorkan data sensitif (seperti password).
4. **Peta Berkas & Langkah Implementasi:** Daftar berkas yang diubah/dibuat serta urutan langkah kerja yang konkret tanpa abstraksi berlebihan.
5. **Kriteria Selesai (DoD) & Poin Belajar:** Linter lulus, tes utama & validasi dasar lolos, serta ringkasan alasan rancangan untuk bekal presentasi.
<!-- TIER:ACADEMIC_END -->
