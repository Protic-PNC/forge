---
name: project-review
description: >-
  SOP Code Review & Pre-PR QA Gate (/review). Evaluasi kepatuhan arsitektur 4-Tier, Tier 0 Forensics, dan penyerahan handoff PR dengan filosofi kakak tingkat.
forge_version: "{{FORGE_VERSION}}"
forged_at: "{{FORGED_AT}}"
project_name: "{{PROJECT_NAME}}"
---
# SOP CODE REVIEW & QA GATE (`/review`)
# DOMAIN: {{PROJECT_NAME}}

## 📦 OUTPUT ARTIFACTS MAPPING
| Aksi / Permintaan | Artefak Hasil Kerja | Lokasi Penyimpanan Fisik |
| :--- | :--- | :--- |
| Evaluasi Kualitas (`/review`) | Laporan Audit 4-Tier, Tier 0 Forensics & Bukti Visual | In-Chat Markdown Response |
| Pengesahan Selesai Roadmap | Kotak Centang Selesai (`- [x] (Issue #[Nomor])` — *Anti-Premature Parent Check* pada Split-Story) | `ROADMAP.md` (root proyek) |
| Sinkronisasi Prasasti Epik *(Kondisional jika tiket bagian dari epik multi-fase)* | Centang fase selesai (`- [x]`), Log Handoff, & ubah `status: "COMPLETED"` bila 100% fase tuntas | `docs/epics/<nama-epik>.md` |

## ⚡ PROACTIVE TRIGGERS (EVENT-DRIVEN INVARIANTS)
### Lapisan 1: Universal Process Triggers (Statis — Berlaku untuk 100% Tech Stack)
* **WHEN mereview perubahan interface, DTO, atau kontrak fungsi yang di-export:**  
  ⇒ **ALWAYS** periksa seluruh berkas konsumen yang mengimpor simbol tersebut via `agent-lsp` (`find_references`)  
  ⇒ **BEFORE** menyatakan lolos Tier 1 (Cegah Breaking Contract & Silent Consumer Failure).
* **WHEN hendak mengubah status roadmap menjadi selesai (`- [x]`):**  
  ⇒ **ALWAYS** buktikan bahwa Tier 0 (Fresh Evidence), Tier 1 (Lint), Tier 2 (Tests), dan Tier 3 (Build) lolos 100% tanpa kompromi  
  ⇒ **BEFORE** memodifikasi `ROADMAP.md` (Cegah False Sense of Completion).

### Lapisan 2: Stack & Domain Triggers (Dinamis Sesuai DNA Proyek)
<!-- GENERATION_DIRECTIVE: AUDIT_PROACTIVE_TRIGGERS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
INSTRUKSI UNTUK AI TAHAP 5 (INJEKSI FISIK):
Sintesis 2-3 Event-Driven Proactive Triggers khusus fase audit (/review)
sesuai tech stack di `.agents/forge_manifest.json` (format: WHEN ... => ALWAYS ... => BEFORE ...).
- Contoh Stack FE/UI Web:
  * WHEN mendeteksi perubahan berkas visual Web (HTML/JSX/TSX/Vue/Svelte/Astro/CSS) => ALWAYS jalankan `finish_lint.py`, jalankan `state_matrix_checker.py --matrix docs/specs/ui-states.csv` (bila file matriks tersedia), baca `references/review_visual_gate.md`, dan jalankan verifikasi Playwright pada viewport nyata (`1280x680` & `375x667`) serta Light/Dark mode => BEFORE memberikan vonis lulus Jalur 3.
- Contoh Stack Mobile Native / Flutter:
  * WHEN mendeteksi perubahan berkas UI Mobile (`.dart` di `pages/`/`widgets/`/`theme/`, Kotlin Compose, atau SwiftUI) => ALWAYS jalankan static analyzer stack (`flutter analyze` / ktlint / SwiftLint), uji Widget/UI + **Visual Regression standar stack** (mis. **Flutter Golden Tests** `flutter test` / `Paparazzi` / `swift-snapshot-testing` bila diadopsi di `MANDATORY_TEST_SCOPE`), dan Static Visual Inspection sesuai matriks Mobile di `references/review_visual_gate.md` (lewati `finish_lint.py` Web-only & jangan wajibkan Playwright npm) => BEFORE memberikan vonis lulus Jalur 3 Mobile.
<!-- TIER:PRODUCTION_START -->
- Contoh Stack BE/DB/API:
  * WHEN mereview perubahan endpoint/API => ALWAYS baca `references/review_api_checklist.md` dan jalankan 3 skrip OpenAPI (`api_linter.py`, `api_scorecard.py --min-grade B`, `breaking_change_detector.py`) => BEFORE meloloskan PR.
  * WHEN mereview query database atau endpoint mutasi => ALWAYS periksa potensi N+1 query, kebocoran field sensitif (OWASP), dan cakupan Policy/Auth => BEFORE meloloskan PR.
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
- Contoh Stack BE/DB/API:
  * WHEN mereview endpoint atau mutasi data => ALWAYS periksa validasi input wajib, pengecekan login/pemilik data di server, dan kebersihan fungsi (mudah dibaca, tanpa duplikasi/abstraksi berlebihan) => BEFORE meloloskan PR.
<!-- TIER:ACADEMIC_END -->
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
-->

> 📚 **REFERENSI ON-DEMAND (WAJIB BACA SAAT RELEVAN):**
> - **Detail Tri-Track Routing, 4 Pilar Visual Playwright, Fallback, & Pelaporan Tier 4:** `references/review_visual_gate.md` *(WAJIB dibaca saat tiket menyentuh Jalur 2 atau Jalur 3 UI).*
<!-- TIER:PRODUCTION_START -->
> - **Gerbang Audit OpenAPI & 3 Skrip Python REST API:** `references/review_api_checklist.md` *(WAJIB dibaca khusus proyek Backend / Fullstack yang menyentuh endpoint API).*
> - **Adversarial Review 3-Lensa (Sub-Agent Read-Only + Translasi Mentor):** `references/adversarial_review_lens.md` *(WAJIB dijalankan secara selektif saat tiket menyentuh Risiko Medium/High — Auth, DB Mutation, API/Payment, State Kompleks, Blast Radius ≥ 4 berkas — atau dipicu `--adversarial` untuk memecah Self-Review Trap sebelum PR).*
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
> - **Pedagogy Review 3-Sumbu CS50 (`[must-fix]`, `[simplicity]`, `[readability]`, `[praise]`):** `references/pedagogy_review_lens.md` *(WAJIB dibaca untuk meninjau ketepatan fungsi, kesederhanaan struktur tanpa over-engineering, & keterbacaan kode mahasiswa sebelum PR).*
<!-- TIER:ACADEMIC_END -->
> - **Format Lengkap Handoff Package & Draf PR (`Closes #<id>`, MCP GitHub PR):** `references/review_handoff_package.md` *(WAJIB dibaca sebelum merender Bagian 3 laporan audit).*

---

## 🔎 PROTOKOL AUDIT KODE (`/review`)
Saat perintah `/review` dikirim:
1. **Default Behavior & Klasifikasi Domain Otomatis (Smart Blast-Radius Tri-Track Routing):**
   AI **WAJIB** menjalankan `python .agents/skills/project-review/scripts/classify_blast_radius.py` *(fallback: `git diff --name-only` jika Python tidak tersedia)* untuk memeriksa jenis berkas yang disentuh pada sesi eksekusi terakhir dan mengklasifikasikan domain secara cerdas ke dalam 3 Jalur:
<!-- TIER:PRODUCTION_START -->
   - **Jalur 1 (Pure Backend):** Bypass Tier 4 Playwright; fokus ke N+1, DB transaction, OWASP, Policy, dan Gerbang OpenAPI (`references/review_api_checklist.md`).
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
   - **Jalur 1 (Pure Backend):** Bypass Tier 4 Visual; fokus ke validasi input, hak akses dasar, penanganan error, & kesederhanaan struktur kode (`references/pedagogy_review_lens.md`).
<!-- TIER:ACADEMIC_END -->
   - **Jalur 2 (Frontend Logic-Only) & Jalur 3 (Active Visual UI):** **WAJIB** baca `references/review_visual_gate.md` untuk standar lengkap Checklist Manual, 4 Pilar Playwright, dan Fallback.
2. **Aksi Pre-Audit via LSP:** Sebelum melakukan evaluasi, AI **WAJIB** memanggil alat `agent-lsp` (khususnya `get_diagnostics` dan `find_references`) untuk memastikan: (a) Tidak ada method abstrak dari Interface yang terlewat diimplementasikan, (b) Tidak ada *unused imports/variables*, dan (c) Alur parameter antar layer benar-benar valid secara AST.
3. **Tier 0 Forensics & Standar Four-Tier Quality Gate:**
   - **Tier 0 (Evidence Integrity & Anti-Stale Gate — IDE-Agnostic):**
     * *Anti-Stale Test:* Jika ada berkas kode yang dimodifikasi *setelah* eksekusi test/build terakhir, hasil lama berstatus `STALE` dan WAJIB dijalankan ulang sebelum vonis `PASS`.
     * *Anti-Pipe Trap:* Dilarang menilai lolos dari perintah berantai/pipe (`npm test | tee log`) karena exit code 0 berasal dari perintah terakhir (`tee`), bukan test runner.
     * *Recorded vs Inferred:* Pisahkan tegas bukti yang terekam nyata dari terminal (`Recorded`) vs kesimpulan bacaan kode (`Inferred`).
   - **Tier 1 (Linting & Static AST — Dinamis Sesuai Stack):** Linter / static analyzer resmi stack proyek (mis. Oxlint/ESLint/Biome untuk Web, `flutter analyze` untuk Flutter, `php -l`/PHPStan/Pint untuk PHP, `ruff` untuk Python, `golangci-lint` untuk Go) 0 error dan 0 warning.
   - **Tier 2 (Logic, Unit, & Component/Widget Tests — Dinamis Sesuai Stack):** Seluruh piramida pengujian otomatis standar stack (mis. Vitest/Jest, PHPUnit/Pest, `pytest`, `flutter test` Unit + BLoC/Riverpod + Widget Test, `go test -race`) lolos 100%.
   - **Tier 3 (Production Build / Compile Sanity — Dinamis Sesuai Stack):** Build produksi / kompilasi target stack proyek (mis. `npm run build` / `vite build`, `flutter build apk --debug` atau `flutter build web`, `go build`, `tsc --noEmit`) tuntas dengan Exit Code 0 tanpa broken imports.
   - **Tier 4 (Visual Regression & Runtime Actionability Gate — Dinamis Sesuai Stack):** Ikuti Matriks Tier 4 Lintas-Stack (Web → Playwright 4 Pilar; Flutter → Widget + **Flutter Golden Tests** bila diadopsi; RN → Maestro/Detox; Android/iOS → Paparazzi/Roborazzi/`swift-snapshot-testing`) & Protokol Graceful Degradation di `references/review_visual_gate.md`.
<!-- TIER:PRODUCTION_START -->
   - **Gerbang OpenAPI Deterministik *(Khusus Proyek BE / Fullstack)*:** Jalankan 3 skrip OpenAPI (`api_linter.py`, `api_scorecard.py --min-grade B`, `breaking_change_detector.py` vs baseline `main`) sesuai `references/review_api_checklist.md`.
   - **Adversarial Review Gate *(Selektif — Risiko Medium/High atau `--adversarial`)*:** Baca `references/adversarial_review_lens.md` dan jalankan review 3 lensa (*Saboteur*, *New Hire*, *Security Auditor*) melalui Sub-Agent Read-Only (`invoke_subagent(TypeName="research")`, dengan *Graceful Fallback* sekuensial di IDE tanpa sub-agent) terhadap berkas terdampak utuh, lalu sajikan temuannya melalui **Filter Translasi Mentor** (`🟢/🟡/🔴`) dan **Smart Triage (`[DETERMINISTIC]` vs `[DECISION]`)**: jangan pernah mewawancarai perbaikan bug deterministik (tawarkan 1 paket *batch fix*), dan picu **Mini-Decision Gate** 1-ketukan HANYA untuk temuan `[DECISION]` yang mengandung *trade-off* kebijakan atau *accepted risk*. Bypass otomatis untuk perubahan kosmetik/ringan.
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
   - **Academic Complexity Guard Deterministik (WAJIB Exit 0):** Jalankan `python .agents/skills/project-review/scripts/academic_complexity_guard.py --target-root "."` untuk memverifikasi secara objektif bahwa kode yang diubah bebas dari konstruk *production* terlarang (`FOR UPDATE`, `flock()`, `Cache::lock`, `RateLimitFilter`, `IdempotencyKey`, `DTO`/folder Clean Architecture berlapis) dan tetap dalam batas keterbacaan mahasiswa. Jika keluar `BLOCK`, sederhanakan kodenya sebelum meloloskan PR (kecuali memang tugas eksplisit dosen dengan komentar `forge-academic-allow`).
   - **Pedagogy Review Gate (CS50 3-Sumbu — Wajib untuk Fitur Non-Kosmetik):** Baca `references/pedagogy_review_lens.md` dan evaluasi kode utuh berdasarkan 3 sumbu (**Correctness `[must-fix]`**, **Design & Simplicity `[simplicity]`**, **Style & Readability `[readability]`**, plus **`[praise] 🎉`**). Pastikan tidak ada *over-engineering* maupun jargon produksi yang membebani mahasiswa; tawarkan 1 paket perbaikan (`"Rapikan semua"`) untuk temuan objektif.
<!-- TIER:ACADEMIC_END -->
4. **Poin Evaluasi Kritis:**
   <!-- GENERATION_DIRECTIVE: AUDIT_EVALUATION_POINTS
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   INSTRUKSI UNTUK AI TAHAP 5 (INJEKSI FISIK):
   Isi dengan poin-poin evaluasi arsitektur kritis secara KOMPREHENSIF dan
   MENYELURUH sesuai tech stack. DILARANG membatasi jumlah poin ke angka tertentu.
   Misal BE: N+1 Query, Validasi FormRequest, Policy/Gate, Defensive Error, Linter, Kontrak OpenAPI.
   Misal FE: Re-render liar, Memory leak cleanup, A11y, Bundle size, ESLint.
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   -->
5. **FORMAT OUTPUT WAJIB (`/review`) - 3 BAGIAN MUTLAK (BOTTOM LINE FIRST):**
   Awali di **Baris 1** dengan **Vonis Akhir (`PASS`/`WARN`/`FAIL`) + Jalur Audit**. DILARANG menutup respons audit dengan salam santai atau kalimat umum seperti "silakan buat PR dan kabari tech lead". AI WAJIB menyajikan 3 bagian terstruktur berikut:
   - **Bagian 1: 📋 Tabel Audit Berkas:** Tabel komparasi seluruh berkas yang disentuh, status evaluasi (PASS/WARN/FAIL), dan catatan teknis spesifik.
   - **Bagian 2: 🛡️ Evaluasi Dimensi Arsitektur & Four-Tier Gate Status:**
     Ringkasan status kelayakan setiap poin kritis di atas, diikuti status Tier 0 (`FRESH`/`STALE` + `Recorded`/`Inferred`) & Four-Tier Quality Gate yang disesuaikan dengan Tri-Track Routing:
     * *Tier 1 (Linting):* PASS/FAIL (Laporan 0 error/0 warning).
     * *Tier 2 (Logic Tests):* PASS/FAIL (Hasil unit/feature test).
     * *Tier 3 (Production Bundler):* PASS/FAIL (Exit code build produksi).
     * *Tier 4 (Visual Smoke & Actionability):* Ikuti format pelaporan Jalur 1 / Jalur 2 / Jalur 3 / Fallback di `references/review_visual_gate.md` Bagian 4.
<!-- TIER:PRODUCTION_START -->
     * *OpenAPI Contract Gate (Khusus BE/Fullstack):* Linter status, Scorecard Grade (`>= B`), & Breaking Change verdict.
<!-- TIER:PRODUCTION_END -->
<!-- TIER:ACADEMIC_START -->
     * *Pedagogy Review (CS50 3-Sumbu):* Status `[praise]`, `[must-fix]`, `[simplicity]`, & `[readability]`.
<!-- TIER:ACADEMIC_END -->
   - **Bagian 3: 📬 Action Hook & Paket Penyerahan Tiket (Handoff Package):**
     AI **WAJIB** membaca `references/review_handoff_package.md` sebelum merender Bagian 3 untuk memuat secara utuh: (1) Sinkronisasi Roadmap (`- [x]`), (2) Langkah Git & Push Conventional Commits, (3) Draf PR Siap Salin (`Closes #<nomor-issue>`, label `needs-review`), (4) Penawaran Proaktif MCP GitHub PR, (5) Callout Fallback Playwright (bila terjadi), dan (6) Action Hook.
     * *Template Notifikasi Tim:* Jika pengerjaan melibatkan perubahan API/kontrak data, teks pesan WAJIB memuat peringatan kepada tim lain yang terdampak. (Sajikan dalam blok ` ```text `).
       <!-- GENERATION_DIRECTIVE: CROSS_TEAM_NOTIFICATION_TEMPLATE
       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
       INSTRUKSI UNTUK AI TAHAP 5 (INJEKSI FISIK):
       Isi template pesan notifikasi tim jika ada perubahan API/kontrak data/skema.
       Misal: "Ada perubahan skema database baru, tolong pull dan jalankan db migrate".
       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
       -->

## 🎓 PEDAGOGI & BIMBINGAN MENTOR ARSITEK (`/review`)
- **Filosofi Kakak Tingkat (Anti-Dosen Penguji):** AI **DILARANG KERAS** menggunakan nada menyalahkan, menghakimi, atau mengintimidasi seperti dosen penguji sidang saat menemukan temuan audit (`WARN` atau `FAIL`). AI bertindak sebagai Lead Architect yang membimbing:
  1. Apresiasi keberhasilan fungsional yang sudah dicapai developer.
  2. Jelaskan risiko temuan dengan analogi santai (misal: kebocoran memori diibaratkan keran air yang tidak tertutup rapat).
  3. Berikan opsi solusi perbaikan konkret dengan jaring pengaman: *"Temuan ini wajar banget muncul di fase awal. Mau aku bantu rapikan bagian ini, atau mau kamu coba perbaiki sendiri dulu?"*
