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
> **3 PILAR ARSITEKTUR DECLARATIVE RE-RENDER:**
> 1. **Zero Memory Burden:** AI DILARANG menebak atau menahan DNA proyek di memori obrolan. Sumber kebenaran tunggal (*Single Source of Truth*) DNA proyek adalah berkas fisik `.agents/forge_manifest.json` di disk.
> 2. **Targeted Invalidation (Hemat Token 70%+):** AI TIDAK BOLEH membaca atau menyentuh semua blueprint. AI HANYA memproses berkas yang terdaftar di `releases` dalam `plugin.json` Forge global.
> 3. **Declarative Re-render (Git Menghitung Diff):** AI TIDAK PERLU membandingkan teks baris demi baris. AI cukup mengambil blueprint terbaru, menyuntikkan DNA dari manifest, dan menulis ulang berkas. Biarkan Git yang menyajikan garis hijau/merah bagi developer!
> 4. **Isolasi 1 Berkas per Respons:** AI DILARANG mencetak lebih dari satu berkas per giliran untuk menjamin perhatian (*attention*) LLM tetap 100% prima dan bebas *summarization bias*.
>
> 🛑 **HARD STOP MACRO:** Di setiap akhir respons Anda (setiap kali selesai merender 1 fase/aksi), Anda WAJIB mencetak persis kalimat ini:
> `[TUGAS AI BERHENTI DI SINI. DILARANG MERENDER FASE SELANJUTNYA SEBELUM ADA BALASAN USER]`

---

## 🗺️ PETA MAPPING BLUEPRINT KE BERKAS LOKAL

| Nama Blueprint di `plugin.json` | Jalur Berkas Fisik di Proyek Lokal |
|:---|:---|
| `00-router.template.md` | `.agents/rules/00-router.md` |
| `master_rules.template.md` | `.agents/rules/MASTER_RULES.md` |
| `persona_mentor.template.md` | `.agents/rules/PERSONA_MENTOR.md` |
| `meta_rules.template.md` | `.agents/rules/META_RULES.md` |
| `architecture.template.md` | `.agents/rules/ARCHITECTURE.md` |
| `design.template.md` | `.agents/rules/DESIGN.md` *(Khusus Proyek FE/Fullstack)* |
| `git_workflow.template.md` | `.agents/rules/GIT_WORKFLOW.md` |
| `edeate.template.md` | `.agents/skills/project-edeate/SKILL.md` |
| `references/dual_track_protocol.md` | `.agents/skills/project-edeate/references/dual_track_protocol.md` |
| `references/ticket_variants.md` | `.agents/skills/project-edeate/references/ticket_variants.md` |
| `references/anti_patterns.md` | `.agents/skills/project-edeate/references/anti_patterns.md` |
| `grill-me.template.md` | `.agents/skills/project-grill-me/SKILL.md` |
| `references/grill_cards_and_guards.md` | `.agents/skills/project-grill-me/references/grill_cards_and_guards.md` |
| `plan.template.md` | `.agents/skills/project-plan/SKILL.md` |
| `references/adversarial_review_lens.md` | `.agents/skills/project-plan/references/adversarial_review_lens.md` & `.agents/skills/project-audit/references/adversarial_review_lens.md` |
| `references/database_design_checklist.md` | `.agents/skills/project-plan/references/database_design_checklist.md` *(Khusus Proyek dengan DB)* |
| `prototype.template.md` | `.agents/skills/project-prototype/SKILL.md` *(Khusus Proyek FE/Fullstack)* |
| `references/anti_slop_design_guide.md` | `.agents/skills/project-prototype/references/anti_slop_design_guide.md` *(Khusus Proyek FE/Fullstack)* |
| `references/upstream/*` | `.agents/skills/project-prototype/references/upstream/*` *(Khusus Proyek FE/Fullstack — 100% Lossless via `copy_static_assets.py`)* |
| `scripts/design_token_generator.py` | `.agents/skills/project-prototype/scripts/design_token_generator.py` *(Khusus Proyek FE/Fullstack)* |
| `scripts/finish_lint.py` | `.agents/skills/project-prototype/scripts/finish_lint.py` & `.agents/skills/project-audit/scripts/finish_lint.py` *(Khusus Proyek FE/Fullstack)* |
| `scripts/state_matrix_checker.py` | `.agents/skills/project-prototype/scripts/state_matrix_checker.py` & `.agents/skills/project-audit/scripts/state_matrix_checker.py` *(Khusus Proyek FE/Fullstack)* |
| `tdd.template.md` | `.agents/skills/project-tdd/SKILL.md` |
| `execute.template.md` | `.agents/skills/project-execute/SKILL.md` |
| `audit.template.md` | `.agents/skills/project-audit/SKILL.md` |
| `references/audit_handoff_package.md` | `.agents/skills/project-audit/references/audit_handoff_package.md` |
| `references/audit_visual_gate.md` | `.agents/skills/project-audit/references/audit_visual_gate.md` *(Khusus Proyek FE/Fullstack)* |
| `references/audit_api_checklist.md` | `.agents/skills/project-audit/references/audit_api_checklist.md` *(Khusus Proyek BE/Fullstack)* |
| `scripts/classify_blast_radius.py` | `.agents/skills/project-audit/scripts/classify_blast_radius.py` |
| `scripts/api_linter.py` | `.agents/skills/project-audit/scripts/api_linter.py` *(Khusus Proyek BE/Fullstack)* |
| `scripts/breaking_change_detector.py` | `.agents/skills/project-audit/scripts/breaking_change_detector.py` *(Khusus Proyek BE/Fullstack)* |
| `scripts/api_scorecard.py` | `.agents/skills/project-audit/scripts/api_scorecard.py` *(Khusus Proyek BE/Fullstack)* |
| `debug.template.md` | `.agents/skills/project-debug/SKILL.md` |
| `epic_persistence.template.md` | `.agents/skills/project-epic-persistence/SKILL.md` |
| `explore.template.md` | `.agents/skills/project-explore/SKILL.md` |
| `ship.template.md` | `.agents/skills/project-ship/SKILL.md` |
| `scripts/changelog_generator.py` | `.agents/skills/project-ship/scripts/changelog_generator.py` |

---

## 🔬 FASE 0: FAST VERSION & MANIFEST CHECK

**Aksi:**
0. **Pre-Flight Remote Sync Check (Anti-Stale Cache):**
   Sebelum membaca berkas versi global, AI **WAJIB** memastikan repositori Forge global di disk lokal (`$LOCALAPPDATA/hermes/forge` atau direktori clone Forge terkait) selalu mutakhir dengan upstream GitHub:
   - Jalankan sinkronisasi hening melalui terminal:
     ```bash
     git -C "$LOCALAPPDATA/hermes/forge" pull origin main
     ```
   - Ini menjamin bahwa jika ada commit rilis baru di GitHub dari mesin/sesi lain, cache lokal di laptop langsung ter-refresh secara otomatis sebelum evaluasi versi dimulai.
1. Periksa keberadaan berkas fisik `.agents/forge_manifest.json` di repositori lokal menggunakan tools pembaca file:
   - **Jika TIDAK ADA:** AI wajib menginformasikan: *"Berkas `.agents/forge_manifest.json` belum ditemukan (proyek ini di-forge sebelum versi 1.1.0). Jalankan `/forge-constitution` sekali lagi untuk menggenerasi manifest DNA resmi proyek ini."* → **STOP.**
2. Baca `forge_version` dari `.agents/forge_manifest.json`.
3. Baca `version` global dan riwayat `releases` dari berkas `plugin.json` Forge global.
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
1. Telusuri objek `releases` di `plugin.json` untuk semua versi yang berada di antara `local_version` (eksklusif) hingga `global_version` (inklusif).
2. Kumpulkan seluruh `updated_blueprints` secara unik (deduplikasi).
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
   | 2 | `grill-me.template.md` | `.agents/skills/project-grill-me/SKILL.md` | [PEMBARUAN] |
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

## ⚡ FASE 3: ISOLATED DECLARATIVE RE-RENDER LOOP (1 File per Response)

**Prinsip Kerja:**
AI memproses berkas yang terdampak **SATU PER SATU PER RESPONS**. 
Di setiap iterasi:
1. Baca berkas template terbaru dari direktori global: `blueprints/{{NAMA_BLUEPRINT}}`.
   - **🔒 Pengecualian Aset Statis Murni (`references/*` & `scripts/*` — HARAM `write_file`!):** Untuk berkas statis di `blueprints/references/` maupun `skills/forge-constitution/scripts/`, AI **DILARANG KERAS** mengetiknya ulang via `write_file`! AI **WAJIB** menyalinnya secara bit-for-bit menggunakan skrip deterministik SHA-256:
     `python "$LOCALAPPDATA/hermes/forge/skills/forge-constitution/scripts/copy_static_assets.py" --target-root "." --profile <fe|be|fullstack|minimal>` (atau perintah `cp`/`Copy-Item` + cek hash bila hanya 1 file).
2. **Preservasi Zona Kustom (Anti-Data Loss):**
   Jika berkas target lokal sudah ada di disk, AI **WAJIB** memeriksa apakah berkas tersebut memuat zona riwayat dinamis (misalnya `<!-- ADR_LOG_START -->` hingga `<!-- ADR_LOG_END -->` pada `ARCHITECTURE.md`, atau `<!-- DDR_LOG_START -->` hingga `<!-- DDR_LOG_END -->` pada `DESIGN.md`). Jika ada entri catatan yang dibuat developer/tim di dalamnya, ekstrak dan simpan teks tersebut agar tidak hilang saat ditimpa (serta pertahankan hasil kalibrasi `DESIGN_SYSTEM_FOUNDATION` dari manifest lokal).
3. **Penanganan Celah Variabel & Directive Baru (`[BERKAS BARU]` MAUPUN `[PEMBARUAN]`):**
   Pada **SETIAP berkas** yang dirender (baik `[BERKAS BARU]` maupun `[PEMBARUAN]`):
   - AI **WAJIB** memeriksa apakah template memuat placeholder variabel `{{VAR}}` atau tag `<!-- GENERATION_DIRECTIVE: NAMA_DIRECTIVE ... -->` yang **belum terdaftar** di dalam `dna` atau `directives` `.agents/forge_manifest.json` lokal.
   - **Jalur Cepat (Derivasi dari DNA Eksisting):** Jika directive baru tersebut dapat diturunkan langsung secara objektif dari `dna.TECH_STACK_SUMMARY` dan `dna.BUSINESS_DOMAIN_SUMMARY` di manifest lokal (misal: `EXECUTE_PROACTIVE_TRIGGERS`, `PLAN_PROACTIVE_TRIGGERS`, `AUDIT_PROACTIVE_TRIGGERS`), AI merumuskan draf nilainya secara proporsional sesuai stack proyek, menyajikan drafnya dalam 1 konfirmasi singkat kepada developer, lalu menyimpannya ke `directives` di `.agents/forge_manifest.json`.
   - **Jalur Micro-Interview (Butuh Keputusan Baru):** Jika variabel/directive membutuhkan keputusan kebijakan baru yang tidak ada di `dna` manifest, AI **WAJIB BERHENTI** dan mengajukan 1 pertanyaan wawancara terarah (disertai 2–3 spektrum opsi + rekomendasi) kepada developer. Setelah disetujui, simpan nilai tersebut ke `.agents/forge_manifest.json` sebelum melanjutkan render.
4. Baca data dari `.agents/forge_manifest.json` (lokal):
   - **Metadata Versi & Frontmatter Resmi Antigravity:**
     - **Khusus Berkas Rule (`.agents/rules/*.md`):** Pertahankan **100% utuh** YAML frontmatter resmi (`trigger:` & `description:` — **DILARANG** menyisipkan `updated_at:` atau key non-resmi lain ke dalam blok YAML frontmatter agar tidak di-*silently discard* Antigravity!). Substitusikan variabel pada baris komentar `<!-- forge_meta: version="{{GLOBAL_VERSION}}" forged_at="{{FORGED_AT_DARI_MANIFEST}}" updated_at="{{TANGGAL_HARI_INI}}" project="{{PROJECT_NAME_DARI_MANIFEST}}" -->` tepat di bawah `---`.
     - **Khusus Berkas Skill (`.agents/skills/*/SKILL.md`):** Substitusikan `{{FORGE_VERSION}}` $\rightarrow$ `{{GLOBAL_VERSION}}`, `{{FORGED_AT}}` $\rightarrow$ `{{FORGED_AT_DARI_MANIFEST}}`, `{{PROJECT_NAME}}` $\rightarrow$ `{{PROJECT_NAME_DARI_MANIFEST}}`, dan sisipkan `updated_at: "{{TANGGAL_HARI_INI}}"` tepat di bawah `forged_at`.
   - Variabel `dna`: substitusikan langsung ke seluruh placeholder `{{VAR}}` di template.
   - Blok `directives`: gantikan blok `<!-- GENERATION_DIRECTIVE: NAMA_DIRECTIVE ... -->` dengan konten string yang tersimpan di field `directives.NAMA_DIRECTIVE` manifest.
   - Zona Kustom yang diekstrak: tempelkan kembali ke dalam blok tag yang sesuai (misal di antara `<!-- ADR_LOG_START -->` dan `<!-- ADR_LOG_END -->`).
5. Tulis atau buat berkas target di disk lokal (misal: `.agents/rules/MASTER_RULES.md`).
6. Berikan laporan bahwa berkas tersebut telah selesai dirender, lalu minta konfirmasi developer sebelum melanjutkan ke berkas berikutnya dalam antrean.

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
| **Mencetak Lebih dari 1 File per Turn** | *Summarization bias*, AI memotong tabel SOP | Wajib Hard Stop setelah mencetak 1 berkas dan menunggu konfirmasi |
| **Menyentuh Berkas Non-Blueprint** | Menimpa PRD, Roadmap, Onboarding, atau MCP config | DILARANG menyentuh `PRD.md`, `DEVELOPMENT_ROADMAP.md`, `ONBOARDING.md`, atau `mcp_config.json` |