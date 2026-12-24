# SPESIFIKASI INJEKSI FISIK & BRANKAS DNA
**Direktori Rujukan On-Demand untuk Tahap 5 (`/forge-constitution`)**

---

## 🏗️ TAHAP 5: INJEKSI FISIK DETERMINISTIK (The 3-Step Engine — Wajib Python 3.8+)

Jika otorisasi Tahap 4.5 diberikan, AI bertransformasi menjadi **"Deterministic Constitution Injector"**. Seluruh penyuntikan 15–18 berkas blueprint kini dieksekusi oleh mesin Python Pure-Stdlib (`render_constitution.py` + `copy_static_assets.py` + `validate_constitution.py`) sehingga **0% *summarization bias***, **100% verbatim lossless**, dan **hanya 3 langkah** (tidak perlu 20× `"lanjut"`!).

- **🔒 PRASYARAT MUTLAK PRA-INJEKSI: PYTHON 3.8+ WAJIB AKTIF (TANPA FALLBACK LLM!)**
  Sebelum mencetak berkas apa pun, AI **WAJIB** menjalankan `python --version` (atau `py --version`) di terminal:
  - Jika Python 3.8+ tersedia → lanjut ke **Langkah 1**.
  - Jika Python **belum terpasang** (atau terkena Windows Store stub error `The file cannot be accessed by the system`) → **HARD STOP!** AI **DILARANG** menyalin 18 berkas blueprint secara manual lewat `write_file`. Berikan panduan instalasi 1 perintah (*Windows:* `winget install Python.Python.3.12` + restart terminal; *macOS:* `brew install python3`) dan tunggu hingga `python --version` berhasil!

- **Artefak Ke-0 Mutlak: Brankas DNA Fisik (`.agents/forge_manifest.json` — HUKUM *WYSIWYG RICH-MARKDOWN DIRECTIVES*):**
  Sebelum menjalankan mesin render, AI **WAJIB MUTLAK** mencetak file `.agents/forge_manifest.json` ke disk lokal. Karena `render_constitution.py` menyuntikkan nilai `directives.*` **secara harfiah 1-to-1 (*WYSIWYG*)** ke berkas Markdown target:
  - AI **WAJIB** menulis setiap string `directives.*` dalam format **Rich Markdown asli menggunakan `\n`** — lengkap dengan sub-heading (`### 5.1`, `### 5.2`, `### 5.3` untuk `MCP_POLICY_SECTION`), bullet terstruktur (`* **WHEN ... => ALWAYS ... => BEFORE ...**` untuk `*_PROACTIVE_TRIGGERS`), daftar bernomor/tabel untuk `DESIGN_SYSTEM_FOUNDATION`, `AUDIT_EVALUATION_POINTS`, `ENTERPRISE_CODE_STANDARDS`, `EXECUTION_HIERARCHY`, dsb.
  - AI **DILARANG KERAS** menaruh ringkasan 1 paragraf datar panjang tanpa `\n` di `directives.*` (akan langsung ditolak oleh `validate_manifest.py --strict-markdown`!).
  Format wajib `.agents/forge_manifest.json`:
  ```json
  {
    "forge_version": "3.9.0",
    "forged_at": "YYYY-MM-DD",
    "project_name": "{{PROJECT_NAME}}",
    "rigor_tier": "academic | production",
    "dna": {
      "BUSINESS_DOMAIN_SUMMARY": "...",
      "TECH_STACK_SUMMARY": "...",
      "ACTORS_AND_ROLES_DESCRIPTION": "...",
      "SYSTEM_ARCHITECTURE_APPROACH": "...",
      "FRONTEND_BACKEND_SEPARATION_STRATEGY": "...",
      "SECURITY_AND_AUTHENTICATION_STRATEGY": "...",
      "BUSINESS_GAPS_AND_RESOLUTIONS": "...",
      "INFRASTRUCTURE_AND_3RD_PARTY_INTEGRATIONS": "...",
      "TDD_STRICTNESS_DECISION": "...",
      "CODE_AUDIT_STRICTNESS_DECISION": "...",
      "GIT_BRANCHING_STRATEGY_DECISION": "...",
      "PULL_REQUEST_APPROVAL_POLICY": "...",
      "VISUAL_BRAND_TONE": "... (Wajib untuk profil fe/fullstack; opsional untuk be/minimal)"
    },
    "directives": {
      "MCP_POLICY_SECTION": "...",
      "DYNAMIC_AUDIT_PATTERNS": "...",
      "DYNAMIC_GRILL_QUESTIONS": "...",
      "EXECUTION_HIERARCHY": "...",
      "ENTERPRISE_CODE_STANDARDS": "... (Wajib jika rigor_tier == 'production')",
      "ACADEMIC_CODE_STANDARDS": "... (Wajib jika rigor_tier == 'academic')",
      "DESIGN_SYSTEM_FOUNDATION": "... (Wajib untuk profil fe/fullstack; opsional untuk be/minimal)",
      "PLAN_PROACTIVE_TRIGGERS": "...",
      "EXECUTE_PROACTIVE_TRIGGERS": "...",
      "AUDIT_PROACTIVE_TRIGGERS": "...",
      "AUDIT_EVALUATION_POINTS": "...",
      "CROSS_TEAM_NOTIFICATION_TEMPLATE": "...",
      "PRODUCTION_CODE_LAYERS": "...",
      "MANDATORY_TEST_SCOPE": "...",
      "TEST_DATA_FIXTURE_STRATEGY": "..."
    }
  }
  ```

- **Protokol Frontmatter Resmi Antigravity & Metadata Versi (Anti-Silent Discard Mutlak):**
  1. **Untuk 7 Berkas Rule (`.agents/rules/*.md` — STRICT OFFICIAL YAML KEYS ONLY):**
     `render_constitution.py` secara otomatis menjaga YAML frontmatter resmi (`trigger:` `snake_case` persis `always_on` / `model_decision` & `description:` terkuotasi) tanpa key asing, serta menyubstitusi metadata versi FORGE pada komentar `<!-- forge_meta: ... -->` tepat di bawah `---`.
  2. **Untuk 11 Berkas Skill (`.agents/skills/*/SKILL.md`):**
     `render_constitution.py` secara otomatis menyubstitusi `{{FORGE_VERSION}}` (dari `plugin.json` Forge global), `{{FORGED_AT}}`, dan `{{PROJECT_NAME}}`.

- **Wawancara Celah Keputusan (Micro-Decisions Sebelum Langkah 1):**
  Sebelum mencetak `.agents/forge_manifest.json`, AI **WAJIB** mengevaluasi: *"Apakah ada informasi teknis mikro yang belum saya ketahui untuk mengisi 14 `directives` secara tajam (misal: framework testing spesifik PHPUnit/Vitest/Flutter Test, linter, UI Component Library, atau ORM)?"* Jika masih ada celah, ajukan pertanyaan mikro singkat terlebih dahulu (patuhi Netralitas Header & Anti-Spoiler!) sebelum mencetak manifest.

- **🔒 HUKUM PENYALINAN & PERENDERAN DETERMINISTIK (HARAM `write_file` UNTUK 18 BLUEPRINT & ASET STATIS!):**
  AI **DIHARAMKAN KERAS** mengetik ulang 18 berkas `blueprints/*.template.md`, `blueprints/references/*`, maupun `skills/forge-constitution/scripts/*` secara manual via `write_file` (yang rawan *summarization bias*, typo frontmatter, dan memaksa 20× `"lanjut"`). AI **WAJIB** menggunakan 3 skrip mesin pure-stdlib (`render_constitution.py`, `copy_static_assets.py`, `validate_constitution.py`). Tool `write_file` pada Tahap 5 **HANYA** diizinkan untuk 3 berkas kustom non-template: `.agents/forge_manifest.json`, `.agents/mcp_config.example.json`, dan `ONBOARDING.md` (serta `PRD.md` / `ROADMAP.md` bila belum terbit di Fase 2.4).

- **Protokol Standar Kualitas Kondisional Berdasarkan `rigor_tier` (`academic` vs `production`):**
  1. **Jika `rigor_tier == "production"` — Protokol Matriks Enterprise (`5 Dimensi Enterprise` + `Hak Veto Batasan`):**
     Jika Anda menemukan "Catatan Injektor" yang membatasi kuota poin/isu, Anda **WAJIB MENGABAIKAN BATASAN ANGKA TERSEBUT** dan mengisi `ENTERPRISE_CODE_STANDARDS` serta seluruh direktif secara mendalam mencakup **5 Dimensi Enterprise**:
     1. **Dimensi Bisnis & Arsitektur Skala Besar (Sistem):** (*Soft Delete vs Hard Delete*, *Audit Trails*, *Race Conditions*/*Concurrency Control*, *Rate Limiting*, *Observability*).
     2. **Dimensi Kebersihan Struktur & Maintainability:** (*Separation of Concerns*, zero dead code, anti *God-Component*, ekstraksi *magic strings*).
     3. **Dimensi Keamanan & Integritas Data:** (*Otorisasi terpusat*, validasi ketat skema/payload mutasi, *Database Transactions*).
     4. **Dimensi Performa & Skalabilitas (Runtime):** (*Anti N+1 Query*, cegah memory bloat, optimasi batas rendering sesuai stack, *Cache Invalidation*).
     5. **Dimensi UX & Stabilitas Aplikasi:** (*Graceful Degradation*, zero blank screen, stabilitas frame/layout sesuai platform, & A11y).
     Output `production` tidak menoleransi arsitektur rapuh dan memprioritaskan ketahanan sistem produksi.
  2. **Jika `rigor_tier == "academic"` — Protokol Matriks Fundamental & Keterbacaan (`ZPD Guard`):**
     AI **WAJIB** menjaga agar `ACADEMIC_CODE_STANDARDS`, `EXECUTION_HIERARCHY`, `DYNAMIC_GRILL_QUESTIONS`, dan seluruh direktif tetap **sederhana, konkret, dan berada di dalam Zone of Proximal Development (ZPD) mahasiswa semester awal**:
     1. **Jangkar Positif Struktur Datar (Wajib Dicontohkan di Manifest):** Backend memakai alur lurus `Route → Filter/Auth → Controller → Model` (tambah helper/service hanya bila logika benar-benar panjang); Client/Mobile memakai folder datar (`models/`, `services/`, `providers/`, `screens/`, `widgets/` — mis. `Provider`/`ChangeNotifier`, bukan Clean Architecture `datasource/repository_impl/usecase/entity` belasan file).
     2. **KISS & Anti Over-Abstraction:** Dilarang memaksakan `Interface`, `Factory`, `Trait`, `DTO`, atau lapisan Repository rumit jika belum ada ≥ 2 implementasi nyata.
     3. **Validasi & Keamanan Dasar:** Validasi input kosong/format salah, hash password, cek login & kepemilikan data (`user_id` dari sesi server), dan jaga agar `password_hash`/token tidak bocor.
     4. **Keterbacaan Ala CS50 (`Design & Style`):** Nama variabel/fungsi deskriptif, alur datar (*early return*), bebas *magic number*, dan dapat dijelaskan mahasiswa dalam ≤ 2 menit.
     5. **Bebas Jargon Infrastruktur Produksi:** DILARANG menyuntikkan `SELECT FOR UPDATE`, `flock()`, `Cache::lock`, *rate limiting*, *idempotency*, *Clean Architecture*, atau *OpenAPI scorecard* ke `dna.*` maupun `directives.*` proyek `academic` (akan dicegat otomatis oleh `validate_manifest.py`!).
     6. **UX Ramah Dasar:** Tangani state loading, data kosong, dan pesan error yang mudah dimengerti pengguna.

  3. **Jika `rigor_tier == "practice"` — Skema Ringan Dual-Channel (*Guided Manual-Typing*):**
     Proyek `practice` **TIDAK** membutuhkan 12 DNA enterprise maupun 14 `directives`. Cukup isi 5 field `dna` inti + array opsional `jobs[]` (jika dikerjakan kelompok agar `render_constitution.py` otomatis mencetak `panduan/<job.id>/PROMPT_TUTOR_WEB.md` untuk teman yang memakai Gemini Gems / ChatGPT Projects / Claude Projects):
     ```json
     {
       "forge_version": "3.9.1",
       "forged_at": "YYYY-MM-DD",
       "project_name": "{{PROJECT_NAME}}",
       "rigor_tier": "practice",
       "dna": {
         "TASK_SUMMARY": "...",
         "ALLOWED_STACK_AND_LIMITS": "...",
         "DB_AND_FILE_CONTRACT": "...",
         "BUSINESS_RULES_AND_SECURITY": "...",
         "PRE_TAGGED_COMMIT_MAP": "- Commit #1 (...): [BARU: ...]\n- Commit #2 (...): [ULANG: ... (lihat ...)]"
       },
       "jobs": [
         {
           "id": "job-1-fondasi",
           "title": "Job 1 — Fondasi DB & Transaksi",
           "pic": "Nama Anggota 1",
           "branch": "feat/job1-fondasi",
           "depends_on": "Tidak ada (Epik 0 — kerjakan lebih dulu)",
           "owned_files": "...",
           "rules_summary": "...",
           "commit_map": "- Commit #1 (...): [BARU: ...]",
           "steps_markdown": "### Commit #1 — ...\n\n- **Tag Pola:** `[BARU: ...]`\n- **Target File:** ...\n- **Subgoal Berlabel:** ...\n- **Uji Mandiri:** ...\n- **Perintah Git:** ...\n- **Cek Pemahaman:** ..."
         }
       ]
     }
     ```
     *(Catatan: `steps_markdown` wajib memakai Heading Markdown murni `### Commit #N — ...` tanpa tag `<details>`. Tambahkan `--skip-docs` pada `render_constitution.py` jika proyek sudah memiliki dokumen `BLUEPRINT`/`F1` lama yang tidak ingin ditimpa.)*
     Lalu jalankan 3 skrip deterministik dengan `--tier practice` (tanpa perlu `--profile` atau `.agents/mcp_config.example.json` / `ONBOARDING.md`):
     ```bash
     python "<FORGE_ROOT>/skills/forge-constitution/scripts/render_constitution.py" --target-root "." --tier practice
     python "<FORGE_ROOT>/skills/forge-constitution/scripts/copy_static_assets.py" --target-root "." --tier practice
     python "<FORGE_ROOT>/skills/forge-constitution/scripts/validate_constitution.py" --target-root "."
     ```

- **Protokol Kedisiplinan Ideasi Level 3 (The `/feature-spec` Golden Standard):**
  Saat menyuntikkan atau mengeksekusi `/feature-spec`, AI **WAJIB MUTLAK** mematuhi hukum integritas hulu berikut:
  1. **Hukum 1 Sesi = 1 Atomic Ticket:** DILARANG KERAS memborong banyak tiket sekaligus. Jika ide berupa Epik besar, dekomposisi dan fokuskan HANYA 1 tiket prioritas.
  2. **Review Gate Wajib Sebelum Finalisasi:** Sajikan Rangkuman Arsitektur & Scope Plan di Fase 4, lalu tunggu ACC Tech Lead di Fase 5 sebelum mencetak tiket di Fase 6.
  3. **Larangan Mutlak Eksekusi di Hulu (Code-Free Zone):** AI DIHARAMKAN menulis kode produksi, membuat file skema/migrasi, atau menawarkan PR otomatis di `/feature-spec`. Seluruh implementasi wajib menyeberang ke Gateway 2 melalui `/design-review`.
  4. **The Golden Ticket Standard:** Pada `production`, tiket mencakup 7 Pilar Defensif penuh; pada `academic`, cukup 5 Pilar Terarah (Identitas & Branch, Skenario & Hak Akses Dasar, Validasi & Aturan Data, Peta Berkas, DoD & Poin Belajar).

- **Urutan Eksekusi 3 Langkah Deterministik (Menggantikan 20× `"lanjut"`):**
  - **LANGKAH 1 — Pre-Flight Python + Brankas DNA (`.agents/forge_manifest.json`):**
    1. Jalankan `python --version` (wajib 3.8+; bila belum ada, **HARD STOP** pandu instalasi dulu).
    2. Jika masih ada celah mikro (framework test/linter/ORM), tanyakan singkat dulu.
    3. Cetak `.agents/forge_manifest.json` dengan seluruh `dna` dan `directives` terisi mendalam (memenuhi 5 Dimensi Enterprise & baca `plugin.json` untuk `"forge_version"`).
    4. Jalankan validasi ketat: `python "<FORGE_ROOT>/skills/forge-constitution/scripts/validate_manifest.py" ".agents/forge_manifest.json" --strict-markdown` (wajib Exit 0 — memblokir `directives` yang berupa 1 paragraf datar tanpa `\n`).
    5. **🛑 HARD STOP #1:** Tampilkan ringkasan profil stack (`fe` | `be` | `fullstack` | `minimal`) dan isi kunci manifest, lalu minta konfirmasi `"Lanjut"` untuk mengeksekusi mesin render.
  - **LANGKAH 2 — Eksekusi 3 Skrip Mesin Deterministik (< 1 Detik, 100% Lossless):**
    Jalankan 3 perintah berikut secara berurutan (sesuaikan `<PROFILE>` dengan `fe`, `be`, `fullstack`, atau `minimal`):
    ```bash
    python "<FORGE_ROOT>/skills/forge-constitution/scripts/render_constitution.py" --target-root "." --profile <PROFILE> --tier <academic|production>
    python "<FORGE_ROOT>/skills/forge-constitution/scripts/copy_static_assets.py" --target-root "." --profile <PROFILE> --tier <academic|production>
    python "<FORGE_ROOT>/skills/forge-constitution/scripts/validate_constitution.py" --target-root "."
    ```
    *Pastikan ketiga perintah keluar dengan **Exit Code 0**:*
    - `render_constitution.py` → **`✅ 100% LOSSLESS RENDERED`** (15–18 berkas `.agents/rules/*.md` & `.agents/skills/*/SKILL.md` terbit seketika dengan 0% *summarization bias*, serta otomatis menambahkan `.agents/mcp_config.json` ke `.gitignore` proyek target secara idempoten).
    - `copy_static_assets.py` → **`✅ 100% LOSSLESS SHA-256 VERIFIED`** (9–24 berkas `references/` & `scripts/` tersalin bit-for-bit).
    - `validate_constitution.py` → **`✅ PASS — 100% ANTIGRAVITY COMPLIANT`** (8 Invariant lulus: 0 BOM, 100% valid `trigger:`, 0 unknown YAML keys di rules, 0 placeholder bocor, `< 24 KB/file`, `< 20k` token `always_on`, dan `.agents/mcp_config.json` terlindungi di `.gitignore`).
    - **🛑 HARD STOP #2:** Laporkan hasil ketiga mesin di atas, lalu minta izin `"Lanjut"` untuk mencetak 2 berkas kustom penutup (`mcp_config.example.json` & `ONBOARDING.md`).
  - **LANGKAH 3 — 2 Berkas Kustom Non-Template & Serah Terima Akhir:**
    1. Verifikasi keberadaan `PRD.md` dan `ROADMAP.md` di *root* proyek hasil Fase 2.4 (hanya cetak jika belum ada).
    2. Cetak **`.agents/mcp_config.example.json`** sesuai keputusan Fase 4.1 (validasi JSON valid, **WAJIB 100% *placeholder* aman** seperti `<YOUR_GITHUB_PAT>` / `<YOUR_DB_PASSWORD>` tanpa pernah menanam token asli; aman di-commit ke Git agar rekan tim mendapat template siap salin). Ingatkan secara eksplisit bahwa **Antigravity hanya memuat MCP dari config global `~/.gemini/config/mcp_config.json`** (atau profil MCP aktif jika memakai wrapper seperti T3 Code), bukan langsung dari folder proyek. *(Jaring pengaman `.agents/mcp_config.json` di `.gitignore` tetap dijaga otomatis oleh `render_constitution.py`).*
    3. Cetak `ONBOARDING.md` di *root* proyek sesuai 5 klausul wajib Fase 4.4 (wajib memuat verifikasi Python 3.8+ stdlib, panduan salin `.agents/mcp_config.example.json` ke `~/.gemini/config/mcp_config.json`, OpenAPI Exporter bila BE/Fullstack, toolchain UI sesuai platform — Playwright + Penpot MCP bila Web UI, atau Widget/Golden/Snapshot Test + Penpot MCP bila Mobile Native/Flutter tanpa `npm install @playwright/test` — & catatan literasi *Adversarial Reviewer Sub-Agent*).
    4. Sajikan laporan **Tahap 5 Selesai 100%**, ingatkan developer bahwa seluruh rule aktif dapat dicek langsung di **Antigravity → Customizations → Installed → Rules**, dan arahkan tim untuk mengeksekusi **Epik 0 (Bootstrap)**!
