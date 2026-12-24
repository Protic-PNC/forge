---
name: forge-update
description: >-
  Declarative Constitution Re-render Engine.
  Menyinkronkan file konstitusi lokal proyek dengan blueprint terbaru dari Forge global
  menggunakan sistem Declarative Re-render berbasis forge_manifest.json,
  tanpa membebani memori kerja AI dan 100% menjamin integritas DNA proyek.
---
# SOP SINKRONISASI KONSTITUSI (`/forge-update`)

> **PERAN UTAMA ANDA (AI): THE DECLARATIVE RE-RENDER ENGINE**
> Anda adalah mesin sinkronisasi presisi tinggi. Tugas Anda adalah memperbarui "hukum operasional" repositori ini agar selaras dengan rilis terbaru Forge global, **TANPA** mengandalkan ingatan obrolan yang rapuh dan **TANPA** menimpa keputusan DNA proyek.
>
> **3 PILAR ARSITEKTUR DETERMINISTIC DECLARATIVE RE-RENDER (WAJIB PYTHON 3.8+):**
> 1. **Zero Memory Burden:** AI DILARANG menebak atau menahan DNA proyek di memori obrolan. Sumber kebenaran tunggal (*Single Source of Truth*) DNA proyek adalah berkas fisik `.agents/forge_manifest.json` di disk.
> 2. **Targeted Invalidation (Hemat Token 85%+):** AI HANYA merender berkas blueprint yang terdaftar di rentang `releases` dalam `releases.json` Forge global menggunakan `--only`.
> 3. **Deterministic Python Engine (`render_constitution.py` + `copy_static_assets.py` + `validate_constitution.py`):** Seluruh penulisan ulang berkas blueprint, preservasi zona kustom (`ADR_LOG`/`DDR_LOG`), dan penyalinan aset statis SHA-256 dieksekusi oleh mesin Python dalam `< 1 detik` (**0% *summarization bias*, 0× mengetik `"lanjut"` berpuluh kali!**). AI **DILARANG** mengetik ulang blueprint secara manual via `write_file`. Biarkan Git yang menyajikan diff!
>
> 🛑 **HARD STOP MACRO (Khusus Mode Interaktif di Root Conversation):** Di setiap akhir fase mode interaktif, Anda WAJIB mencetak persis kalimat ini:
> `[TUGAS AI BERHENTI DI SINI. DILARANG MERENDER FASE SELANJUTNYA SEBELUM ADA BALASAN USER]`

---

## 🚀 FAST-PATH DEFAULT: MODE SIDE-QUEST (SUBAGENT TERISOLASI — ANTI-KOTOR ROOT CONVERSATION)

Setiap kali `/forge-update` dipanggil (baik secara manual oleh pengguna maupun melalui klik dialog `ask_question` dari hook `PreInvocation`), **jika lingkungan ini menyediakan tool subagent (`invoke_subagent`) dan pengguna tidak secara eksplisit meminta `--interactive` / `--here`**, AI di percakapan utama **WAJIB langsung mendelegasikannya ke 1 subagent *Side Quest*** agar log pembaruan tidak mengotori *context window* percakapan utama!

### A. Tugas AI di Percakapan Utama (*Parent / Root Conversation*)
1. Luncurkan 1 subagent via `invoke_subagent`:
   - `TypeName`: `"self"`
   - `Workspace`: `"inherit"` *(agar langsung menyinkronkan `.agents/` pada workspace proyek saat ini)*
   - `Role`: `"FORGE Update Runner"`
   - `Prompt`: Instruksikan subagent menjalankan **Prosedur Side-Quest (Bagian B di bawah)** pada root proyek ini (teruskan argumen `--force` bila pengguna memintanya) dan mengembalikan ringkasan akhir maks. 4 baris.
2. Setelah subagent selesai:
   - Jika status **`UPDATED`** atau **`UP_TO_DATE`**: tampilkan tepat 2–4 baris ringkasan (versi lama → baru, status validasi, & saran `git diff` bila ingin meninjau), lalu lanjutkan percakapan utama tanpa bising.
   - Jika status **`NEEDS_INTERACTIVE`**: baru jalankan alur interaktif Fase 0–4 di bawah sesuai alasan yang dilaporkan subagent.

### B. Prosedur di Dalam Subagent (*Non-Interaktif + 3 Safety Gate*)
*(Subagent tidak menjalankan HARD STOP dialog ke user; seluruh langkah berjalan deterministik dalam 1 sesi isolasi.)*
1. **Pre-Flight Sync Plugin Global:**
   ```bash
   python "<FORGE_ROOT>/skills/forge-constitution/scripts/check_forge_update.py" --mode plugin-sync --forge-root "<FORGE_ROOT>"
   ```
2. **Cek Manifest & Versi:** Baca `.agents/forge_manifest.json` lokal dan `plugin.json` + `releases.json` global.
   - Jika `forge_manifest.json` tidak ada → kembalikan `NEEDS_INTERACTIVE: MANIFEST_NOT_FOUND`.
   - Jika `local_version == global_version` dan bukan `--force` → kembalikan `UP_TO_DATE (v<ver>)`.
3. **3 Safety Gate Wajib (Fail-Closed sebelum Menulis Disk):**
   - **Gate 1 (`rigor_tier` Terisi):** Jika field `rigor_tier` belum ada (proyek legacy `<= v3.5.0`) → **STOP tanpa menulis**, kembalikan `NEEDS_INTERACTIVE: MISSING_RIGOR_TIER`.
   - **Gate 2 (`.agents/` Bersih di Git):** Jalankan `git status --porcelain -- .agents/`. Jika ada modifikasi *uncommitted* pada `.agents/` dan pengguna tidak memberi `--force` → **STOP tanpa menulis**, kembalikan `NEEDS_INTERACTIVE: DIRTY_AGENTS_DIR` (minta commit/stash `.agents/` dulu).
   - **Gate 3 (`dry-run` Lulus 0 Field Kurang):** Tentukan `<PROFILE>` (`fe`/`be`/`fullstack`/`minimal`, diabaikan pada `practice`) dan target `--only` dari rentang `releases.json` (atau full render bila `--force`). Jalankan `render_constitution.py --target-root "." --profile <PROFILE> --update --dry-run ...`. Jika Exit != 0 (`MISSING_MANIFEST_FIELDS`) → **STOP tanpa menulis**, kembalikan `NEEDS_INTERACTIVE: MISSING_MANIFEST_FIELDS (<daftar field>)`.
4. **Eksekusi Deterministik (< 1 Detik, 0 Auto-Commit):**
   - Jalankan `render_constitution.py` (mode `--update`) + `copy_static_assets.py`.
   - Perbarui `forge_version` ke `global_version` dan `last_updated_at` ke tanggal hari ini di `.agents/forge_manifest.json`.
   - Jalankan `validate_constitution.py --target-root "."` (**Wajib Exit 0**).
   - **DILARANG** menjalankan `git commit` otomatis agar pengguna tetap punya kendali penuh lewat `git diff`.
5. **Kembalikan Laporan Ringkas (3–4 Baris):** `UPDATED: v<lama> → v<baru> | <N> berkas dirender | validate_constitution PASS | jalankan git diff & git commit bila sudah sesuai.`

*(Jika lingkungan tidak memiliki tool subagent, lewati bagian ini dan langsung jalankan **Fase 0 s.d. Fase 4** interaktif di bawah.)*

---

## 🗺️ PETA MAPPING BLUEPRINT KE BERKAS LOKAL

| Nama Blueprint di `releases.json` | Jalur Berkas Fisik di Proyek Lokal |
|:---|:---|
| `00-router.template.md` | `.agents/rules/00-router.md` |
| `master_rules.template.md` | `.agents/rules/MASTER_RULES.md` |
| `persona_mentor.template.md` | `.agents/rules/PERSONA_MENTOR.md` |
| `meta_rules.template.md` | `.agents/rules/META_RULES.md` |
| `architecture.template.md` | `.agents/rules/ARCHITECTURE.md` |
| `design.template.md` | `.agents/rules/DESIGN.md` *(Khusus Proyek FE/Fullstack)* |
| `git_workflow.template.md` | `.agents/rules/GIT_WORKFLOW.md` |
| `feature-spec.template.md` *(alias lama: `edeate.template.md`)* | `.agents/skills/project-feature-spec/SKILL.md` |
| `references/dual_track_protocol.md` | `.agents/skills/project-feature-spec/references/dual_track_protocol.md` |
| `references/ticket_variants.md` | `.agents/skills/project-feature-spec/references/ticket_variants.md` *(Khusus `production`)* |
| `references/ticket_variants_academic.md` | `.agents/skills/project-feature-spec/references/ticket_variants_academic.md` *(Khusus `academic`)* |
| `references/anti_patterns.md` | `.agents/skills/project-feature-spec/references/anti_patterns.md` |
| `scripts/check_forge_update.py` | `.agents/skills/project-feature-spec/scripts/check_forge_update.py` |
| `design-review.template.md` *(alias lama: `grill-me.template.md`)* | `.agents/skills/project-design-review/SKILL.md` |
| `references/design_review_cards.md` | `.agents/skills/project-design-review/references/design_review_cards.md` |
| `plan.template.md` | `.agents/skills/project-plan/SKILL.md` |
| `references/adversarial_review_lens.md` | `.agents/skills/project-plan/references/adversarial_review_lens.md` & `.agents/skills/project-review/references/adversarial_review_lens.md` *(Khusus `production`)* |
| `references/pedagogy_review_lens.md` | `.agents/skills/project-plan/references/pedagogy_review_lens.md` & `.agents/skills/project-review/references/pedagogy_review_lens.md` *(Khusus `academic`)* |
| `references/database_design_checklist.md` | `.agents/skills/project-plan/references/database_design_checklist.md` *(Khusus Proyek dengan DB)* |
| `prototype.template.md` | `.agents/skills/project-prototype/SKILL.md` *(Khusus Proyek FE/Fullstack)* |
| `references/anti_slop_design_guide.md` | `.agents/skills/project-prototype/references/anti_slop_design_guide.md` *(Khusus Proyek FE/Fullstack)* |
| `references/upstream/*` | `.agents/skills/project-prototype/references/upstream/*` *(Khusus Proyek FE/Fullstack — 100% Lossless via `copy_static_assets.py`)* |
| `scripts/design_token_generator.py` | `.agents/skills/project-prototype/scripts/design_token_generator.py` *(Khusus Proyek FE/Fullstack)* |
| `scripts/finish_lint.py` | `.agents/skills/project-prototype/scripts/finish_lint.py` & `.agents/skills/project-review/scripts/finish_lint.py` *(Khusus Proyek FE/Fullstack)* |
| `scripts/state_matrix_checker.py` | `.agents/skills/project-prototype/scripts/state_matrix_checker.py` & `.agents/skills/project-review/scripts/state_matrix_checker.py` *(Khusus Proyek FE/Fullstack)* |
| `tdd.template.md` | `.agents/skills/project-tdd/SKILL.md` |
| `execute.template.md` | `.agents/skills/project-execute/SKILL.md` |
| `review.template.md` *(alias lama: `audit.template.md`)* | `.agents/skills/project-review/SKILL.md` |
| `references/review_handoff_package.md` | `.agents/skills/project-review/references/review_handoff_package.md` |
| `references/review_visual_gate.md` | `.agents/skills/project-review/references/review_visual_gate.md` *(Khusus Proyek FE/Fullstack)* |
| `references/review_api_checklist.md` | `.agents/skills/project-review/references/review_api_checklist.md` *(Khusus Proyek BE/Fullstack)* |
| `scripts/classify_blast_radius.py` | `.agents/skills/project-review/scripts/classify_blast_radius.py` |
| `scripts/academic_complexity_guard.py` | `.agents/skills/project-review/scripts/academic_complexity_guard.py` *(Khusus `academic`)* |
| `scripts/api_linter.py` | `.agents/skills/project-review/scripts/api_linter.py` *(Khusus Proyek BE/Fullstack)* |
| `scripts/breaking_change_detector.py` | `.agents/skills/project-review/scripts/breaking_change_detector.py` *(Khusus Proyek BE/Fullstack)* |
| `scripts/api_scorecard.py` | `.agents/skills/project-review/scripts/api_scorecard.py` *(Khusus Proyek BE/Fullstack)* |
| `debug.template.md` | `.agents/skills/project-debug/SKILL.md` |
| `epic_persistence.template.md` | `.agents/skills/project-epic-persistence/SKILL.md` |
| `explore.template.md` | `.agents/skills/project-explore/SKILL.md` |
| `ship.template.md` | `.agents/skills/project-ship/SKILL.md` |
| `scripts/changelog_generator.py` | `.agents/skills/project-ship/scripts/changelog_generator.py` |
| `practice/00-router.template.md` | `.agents/rules/00-router.md` *(Khusus `practice`)* |
| `practice/mentor_practice.template.md` | `.agents/rules/MENTOR_PRACTICE.md` *(Khusus `practice`)* |
| `practice/project_contract.template.md` | `.agents/rules/PROJECT_CONTRACT.md` *(Khusus `practice`)* |
| `practice/step.template.md` | `.agents/skills/practice-step/SKILL.md` *(Khusus `practice`)* |
| `practice/cek.template.md` | `.agents/skills/practice-cek/SKILL.md` *(Khusus `practice`)* |
| `practice/debug.template.md` | `.agents/skills/practice-debug/SKILL.md` *(Khusus `practice`)* |
| `practice/simulasi.template.md` | `.agents/skills/practice-simulasi/SKILL.md` *(Khusus `practice`)* |
| `practice/blueprint_bersama.template.md` | `BLUEPRINT.md` *(Khusus `practice` — Roadmap, Matriks Jobdesk, & Zonasi File; lewati dengan `--skip-docs`)* |
| `practice/panduan_mandiri.template.md` | `panduan/PANDUAN_MANDIRI.md` atau `panduan/<job.id>/PANDUAN_MANDIRI.md` *(Khusus `practice` — Heading murni tanpa `<details>`; lewati dengan `--skip-docs`)* |
| `practice/prompt_tutor_web.template.md` | `panduan/PROMPT_TUTOR_WEB.md` atau `panduan/<job.id>/PROMPT_TUTOR_WEB.md` *(Khusus `practice` — Jalur B Web Tutor)* |
| `scripts/practice_code_guard.py` | `.agents/skills/practice-cek/scripts/practice_code_guard.py` *(Khusus `practice`)* |

---

## 🔬 FASE 0: FAST VERSION & MANIFEST CHECK

**Aksi:**
0. **Pre-Flight Remote Sync & Version Check (Anti-Stale Cache — Ringan & Fail-Open):**
   Jalankan skrip sinkronisasi ringan berikut sebelum membandingkan versi (otomatis menjalankan `git pull --ff-only origin main` bila instalasi Git clone yang bersih, atau mengecek versi terbaru GitHub bila instalasi non-Git `agy plugin install`; otomatis *fail-open* saat offline):
   ```bash
   python "<FORGE_ROOT>/skills/forge-constitution/scripts/check_forge_update.py" --mode plugin-sync --forge-root "<FORGE_ROOT>"
   ```
   *(Jika instalasi non-Git melaporkan versi plugin global masih tertinggal dari GitHub, sampaikan 1 baris instruksi `agy plugin install https://github.com/Protic-PNC/forge` sebelum melanjutkan).*
1. Periksa keberadaan berkas fisik `.agents/forge_manifest.json` di repositori lokal menggunakan tools pembaca file:
   - **Jika TIDAK ADA:** AI wajib menginformasikan: *"Berkas `.agents/forge_manifest.json` belum ditemukan (proyek ini di-forge sebelum versi 1.1.0). Jalankan `/forge-constitution` sekali lagi untuk menggenerasi manifest DNA resmi proyek ini."* → **STOP.**
2. Baca `forge_version` dan `rigor_tier` (jika ada) dari `.agents/forge_manifest.json`.
   - **Pemeriksaan Migrasi `rigor_tier` (Proyek Legacy `<= v3.5.0`):** Jika field `"rigor_tier"` belum ada di `.agents/forge_manifest.json`, AI **WAJIB bertanya 1× di langkah ini** dengan 2 kartu netral (*`academic`: fokus keterbacaan kode mahasiswa & bebas jargon produksi vs `production`: 5 Dimensi Enterprise penuh + OpenAPI + Adversarial Review*) dan *Deferred Recommendation* sebelum melanjutkan ke Fase 1. Setelah user memilih, simpan `"rigor_tier"` ke manifest dan tandai bahwa render penuh perlu dijalankan agar seluruh blueprint selaras dengan tier terpilih!
3. Baca `version` global dari `plugin.json` dan riwayat `releases` dari `releases.json` di root direktori Forge global.
4. **Evaluasi Versi & Force Bypass:**
   - **Pemeriksaan Opsi Force Re-sync:** Jika developer menyertakan argumen `--force` (misal: `/forge-update --force`), atau secara eksplisit meminta perbaikan/sinkronisasi ulang berkas:
     Abaikan perbandingan versi sama, tetapkan daftar target ke seluruh `updated_blueprints` pada rilis versi aktif saat ini (atau seluruh blueprint jika diminta perbaikan total), dan **Lanjutkan ke Fase 1**.
   - **Evaluasi Normal:**
     - Jika `local_version == global_version`:
       Sajikan pesan:
       > *"✅ Konstitusi proyek Anda sudah berada di versi terbaru (**v{{GLOBAL_VERSION}}**). Tidak ada pembaruan blueprint yang diperlukan. (Gunakan `/forge-update --force` jika ingin memaksa render ulang blueprint versi ini)."*
       → **STOP.**
     - Jika `local_version < global_version`:
       Lanjutkan ke **Fase 1**.

`[TUGAS AI BERHENTI DI SINI. DILARANG MERENDER FASE SELANJUTNYA SEBELUM ADA BALASAN USER]`

---

## 📦 FASE 1: RESOLUSI RENTANG RILIS & PEMETAAN TARGET (Target Invalidation)

**Tujuan:** Menemukan secara presisi HANYA berkas yang berubah antara `local_version` hingga `global_version`. Mengabaikan berkas lainnya untuk menghemat token dan waktu.

**Aksi:**
1. Telusuri objek `releases` di `releases.json` untuk semua versi yang berada di antara `local_version` (eksklusif) hingga `global_version` (inklusif).
2. *(Khusus jika `rigor_tier` baru saja ditetapkan dari proyek legacy atau user mengubah `rigor_tier`)*: Tetapkan seluruh blueprint aktif untuk dirender ulang (`--only` dihilangkan / full render) agar blok `<!-- TIER:... -->` pada semua rules & skills bersih sesuai tier baru! Jika `rigor_tier` tidak berubah, kumpulkan seluruh `updated_blueprints` secara unik (deduplikasi).
3. Kumpulkan seluruh `summary` pembaruan dari versi-versi terkait.
4. Petakan nama blueprint ke jalur berkas lokal menggunakan **Tabel Mapping** di atas.
5. **Deteksi Berkas Baru (New File Ingestion):** Periksa apakah berkas target lokal sudah ada di disk. Jika berkas fisik target belum ada (misal ada blueprint baru yang ditambahkan di rilis Forge global), tandai statusnya sebagai `[BERKAS BARU]`. Jika sudah ada, tandai sebagai `[PEMBARUAN]`.

---

## 🛡️ FASE 2: PRESENTASI TARGET & GIT SAFETY NET (The Gate)

**Aksi:**
1. Tampilkan laporan pembaruan ringkas kepada developer:
   ```markdown
   ## 🚀 Pembaruan Konstitusi Tersedia: v{{LOCAL_VERSION}} ➔ v{{GLOBAL_VERSION}}
   
   ### 📝 Catatan Rilis:
   - [Rangkuman dari summary release terkait]
   
   ### 🎯 Berkas Blueprint yang Terdampak ({{JUMLAH_BERKAS}} Berkas):
   | # | Blueprint Asal | Target Berkas Lokal | Status |
   |:--|:---|:---|:---|
   | 1 | `master_rules.template.md` | `.agents/rules/MASTER_RULES.md` | [PEMBARUAN] |
   | 2 | `design-review.template.md` | `.agents/skills/project-design-review/SKILL.md` | [PEMBARUAN] |
   | 3 | `debug.template.md` | `.agents/skills/project-debug/SKILL.md` | [PEMBARUAN] |
   | 4 | `arsip.template.md` | `.agents/rules/ARSIP.md` | [BERKAS BARU] |
   
   *(Berkas lainnya tidak terdampak dan akan diabaikan demi efisiensi).*
   ```

2. **Mandat Jaring Pengaman Git (Wajib):**
   AI **WAJIB** meminta developer melakukan commit darurat sebelum melanjutkan:
   > *"🛡️ **Jaring Pengaman Git:** Sebelum saya menulis ulang berkas di atas, mohon jalankan perintah ini di terminal Anda:*
   > ```bash
   > git add -A && git commit -m "chore: checkpoint sebelum forge-update ke v{{GLOBAL_VERSION}}"
   > ```
   > *Ketik **'Lanjut'** setelah commit selesai untuk memulai Declarative Re-render berkas pertama."*

3. AI DILARANG menulis berkas apa pun sebelum developer mengetik izin lanjutan.

`[TUGAS AI BERHENTI DI SINI. DILARANG MERENDER FASE SELANJUTNYA SEBELUM ADA BALASAN USER]`

---

## ⚡ FASE 3: DETERMINISTIC ENGINE RE-RENDER (2 Langkah — Wajib Python 3.8+, Tanpa Fallback LLM)

**Prasyarat Mutlak:** Pastikan `python --version` (3.8+) berjalan. Jika belum terpasang, **BERHENTI** dan pandu instalasi Python dulu (`winget install Python.Python.3.12` / `brew install python3`).

### Langkah 3A — Gap Check & Pengayaan `.agents/forge_manifest.json` (Dry-Run Fail-Fast)
1. Jalankan dry-run renderer terhadap daftar blueprint `.template.md` yang terdampak (tentukan `<PROFILE>` = `fe` | `be` | `fullstack` | `minimal` dari `dna.TECH_STACK_SUMMARY`):
   ```bash
   python "<FORGE_ROOT>/skills/forge-constitution/scripts/render_constitution.py" --target-root "." --profile <PROFILE> --update --dry-run --only <bp_1.template.md> <bp_2.template.md> ...
   ```
2. **Jika dry-run melaporkan `MISSING_MANIFEST_FIELDS` (variabel `dna` atau `directives` baru belum ada di manifest lokal — mis. `ACADEMIC_CODE_STANDARDS` saat beralih ke `academic`):**
   - **Jalur Cepat (Derivasi dari DNA Eksisting):** Jika directive baru dapat diturunkan langsung secara objektif dari `dna.TECH_STACK_SUMMARY` & `dna.BUSINESS_DOMAIN_SUMMARY` (misal: `PLAN/EXECUTE/AUDIT_PROACTIVE_TRIGGERS`), rumuskan draf nilainya secara mendalam, sajikan 1 konfirmasi singkat ke developer, lalu simpan ke `.agents/forge_manifest.json`.
   - **Jalur Micro-Interview:** Jika variabel membutuhkan keputusan kebijakan baru (misal `VISUAL_BRAND_TONE`), ajukan 1 pertanyaan terarah lalu simpan jawabannya ke `.agents/forge_manifest.json`.
3. Jika dry-run sudah `✅ DRY-RUN` Exit 0, langsung lanjut ke Langkah 3B!

### Langkah 3B — Eksekusi Mesin 100% Lossless (< 1 Detik, 0× `"Lanjut"` Berulang!)
Jalankan 2 perintah deterministik berikut (otomatis menjaga zona `<!-- ADR_LOG_START -->` & `<!-- DDR_LOG_START -->`, menjaga Strict Official YAML Frontmatter pada `.agents/rules/*.md`, menambahkan `.agents/mcp_config.json` ke `.gitignore` secara idempoten, dan menyalin aset statis `references/*` & `scripts/*` berverifikasi SHA-256):
```bash
python "<FORGE_ROOT>/skills/forge-constitution/scripts/render_constitution.py" --target-root "." --profile <PROFILE> --update --only <bp_1.template.md> <bp_2.template.md> ...
python "<FORGE_ROOT>/skills/forge-constitution/scripts/copy_static_assets.py" --target-root "." --profile <PROFILE>
```
*(Kedua skrip otomatis membaca `rigor_tier` dari `.agents/forge_manifest.json`, menyalin aset sesuai tier, dan membersihkan aset milik tier lawan bila proyek berganti tier. Jika `rigor_tier` baru ditetapkan/diubah, jalankan `render_constitution.py` tanpa `--only` agar seluruh berkas selaras).*
AI **DILARANG KERAS** menulis ulang berkas blueprint atau aset statis secara manual via `write_file`!

`[TUGAS AI BERHENTI DI SINI. DILARANG MERENDER FASE SELANJUTNYA SEBELUM ADA BALASAN USER]`

---

## 🏁 FASE 4: PEMBARUAN MANIFEST & GIT HANDOFF

Setelah seluruh berkas terdampak selesai dirender ulang:
1. **Perbarui Manifest:**
   Buka `.agents/forge_manifest.json` lokal dan perbarui:
   - `"forge_version"`: ubah ke `{{GLOBAL_VERSION}}`.
   - `"last_updated_at"`: isi dengan tanggal hari ini.
2. **Gerbang Validasi Deterministik Antigravity (Wajib Exit 0):**
   Jalankan `python "<FORGE_ROOT>/skills/forge-constitution/scripts/validate_constitution.py" --target-root "."` untuk memastikan 100% berkas `.agents/rules/*.md` & `.agents/skills/*/SKILL.md` lolos 8 invariant Antigravity (0 BOM, valid `trigger:`, 0 unknown YAML keys di rules, 0 placeholder bocor). Perbaiki segera jika Exit Code != 0.
3. **Git Handoff (Serahkan Diff ke Git):**
   AI **DILARANG** mencoba menjelaskan diff baris per baris. AI menyerahkan peninjauan perubahan kepada Git asli:
   ```markdown
   ## 🎉 Pembaruan Konstitusi Selesai!
   Konstitusi repositori ini telah berhasil diperbarui ke **Forge v{{GLOBAL_VERSION}}**.
   Seluruh DNA proyek dan kebijakan MCP tetap utuh 100%.
   
   ### 🔍 Cara Meninjau Perubahan:
   Jalankan perintah ini di terminal untuk melihat apa saja klausul baru yang ditambahkan oleh Forge:
   ```bash
   git diff
   ```
   
   Jika Anda puas dengan hasil pembaruan, kunci perubahan ini dengan commit:
   ```bash
   git add -A && git commit -m "chore: sync konstitusi ke Forge v{{GLOBAL_VERSION}}"
   ```
   
   *(Catatan Transparansi: Setelah commit dieksekusi, status Source Control di panel IDE Anda akan otomatis kembali bersih/clean working tree tanpa tanda modified. Anda dapat memeriksa riwayat perubahan yang baru saja di-commit kapan saja dengan `git show HEAD` atau `git log -1 -p`).*
   ```

---

## ⚠️ HUKUM ANTI-PATTERN (LARANGAN MUTLAK)

| Anti-Pattern | Dampak Buruk | Tindakan Mutlak AI |
|:---|:---|:---|
| **Menebak DNA dari Riwayat Chat** | Halusinasi variabel, salah nama DB/stack | Wajib membaca data murni dari `.agents/forge_manifest.json` |
| **Membaca Seluruh Blueprint Sekaligus** | Menghabiskan token, memicu *lost in the middle* | Wajib hanya membaca blueprint yang ada di daftar `updated_blueprints` rilis |
| **Mengetik Ulang Blueprint via `write_file`** | *Summarization bias*, typo frontmatter, 20–34× `"lanjut"` manual | Wajib gunakan `render_constitution.py` & `copy_static_assets.py` (Python 3.8+) |
| **Menyentuh Berkas Non-Blueprint** | Menimpa PRD, Roadmap, Onboarding, atau MCP config | DILARANG menyentuh `PRD.md`, `ROADMAP.md` *(atau `DEVELOPMENT_ROADMAP.md` pada proyek legacy)*, `ONBOARDING.md`, `mcp_config.example.json`, atau `mcp_config.json` |