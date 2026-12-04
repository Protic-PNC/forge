# SPESIFIKASI INJEKSI FISIK & BRANKAS DNA
**Direktori Rujukan On-Demand untuk Tahap 5 (`/forge-constitution`)**

---

## 🏗️ TAHAP 5: INJEKSI FISIK DETERMINISTIK (The 3-Step Engine — Wajib Python 3.8+)

Jika otorisasi Tahap 4.5 diberikan, AI bertransformasi menjadi **"Deterministic Constitution Injector"**. Seluruh penyuntikan 15–18 berkas blueprint kini dieksekusi oleh mesin Python Pure-Stdlib (`render_constitution.py` + `copy_static_assets.py` + `validate_constitution.py`) sehingga **0% *summarization bias***, **100% verbatim lossless**, dan **hanya 3 langkah** (tidak perlu 20× `"lanjut"`!).

- **🔒 PRASYARAT MUTLAK PRA-INJEKSI: PYTHON 3.8+ WAJIB AKTIF (TANPA FALLBACK LLM!)**
  Sebelum mencetak berkas apa pun, AI **WAJIB** menjalankan `python --version` (atau `py --version`) di terminal:
  - Jika Python 3.8+ tersedia $\rightarrow$ lanjut ke **Langkah 1**.
  - Jika Python **belum terpasang** (atau terkena Windows Store stub error `The file cannot be accessed by the system`) $\rightarrow$ **HARD STOP!** AI **DILARANG** menyalin 18 berkas blueprint secara manual lewat `write_file`. Berikan panduan instalasi 1 perintah (*Windows:* `winget install Python.Python.3.12` + restart terminal; *macOS:* `brew install python3`) dan tunggu hingga `python --version` berhasil!

- **Artefak Ke-0 Mutlak: Brankas DNA Fisik (`.agents/forge_manifest.json` — HUKUM *WYSIWYG RICH-MARKDOWN DIRECTIVES*):**
  Sebelum menjalankan mesin render, AI **WAJIB MUTLAK** mencetak file `.agents/forge_manifest.json` ke disk lokal. Karena `render_constitution.py` menyuntikkan nilai `directives.*` **secara harfiah 1-to-1 (*WYSIWYG*)** ke berkas Markdown target:
  - AI **WAJIB** menulis setiap string `directives.*` dalam format **Rich Markdown asli menggunakan `\n`** — lengkap dengan sub-heading (`### 5.1`, `### 5.2`, `### 5.3` untuk `MCP_POLICY_SECTION`), bullet terstruktur (`* **WHEN ... => ALWAYS ... => BEFORE ...**` untuk `*_PROACTIVE_TRIGGERS`), daftar bernomor/tabel untuk `DESIGN_SYSTEM_FOUNDATION`, `AUDIT_EVALUATION_POINTS`, `ENTERPRISE_CODE_STANDARDS`, `EXECUTION_HIERARCHY`, dsb.
  - AI **DILARANG KERAS** menaruh ringkasan 1 paragraf datar panjang tanpa `\n` di `directives.*` (akan langsung ditolak oleh `validate_manifest.py --strict-markdown`!).
  Format wajib `.agents/forge_manifest.json`:
  ```json
  {
    "forge_version": "2.3.0",
    "forged_at": "YYYY-MM-DD",
    "project_name": "{{PROJECT_NAME}}",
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
      "ENTERPRISE_CODE_STANDARDS": "...",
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

- **Protokol Standar Enterprise (Hak Veto Batasan):**
  Jika Anda menemukan "Catatan Injektor" di dalam template yang menyuruh Anda membatasi kuota jumlah poin/isu (misalnya *"Isi dengan 4-5 poin"*), Anda **WAJIB MENGABAIKAN BATASAN ANGKA TERSEBUT**. Anda memiliki Hak Veto untuk menerobos batasan sempit tersebut demi merender poin evaluasi arsitektur secara ekstensif, komprehensif, dan tanpa batas kuota agar memenuhi standar mutu *Enterprise*.

- **Protokol Matriks Enterprise Mutlak (The 5 Enterprise Matrix Protocol):**
  Setiap kali Anda (AI) merancang solusi, merumuskan arsitektur, merespons interogasi `/design-review`, menghasilkan standar kode, atau mendesain poin evaluasi, Anda **DILARANG KERAS** memberikan rekomendasi dangkal atau yang sekadar "bisa berjalan" (*just works*). Anda **WAJIB MUTLAK** membedah, menganalisis, dan memaksakan standar yang merata di dalam **5 Dimensi Enterprise** berikut:
  1. **Dimensi Bisnis & Arsitektur Skala Besar (Sistem):** (Wajib mencakup: *Soft Delete vs Hard Delete* untuk integritas riwayat, *Audit Trails*/Log Kepatuhan untuk mutasi sensitif, perlindungan *Race Conditions*/*Concurrency Control*, mitigasi *Abuse*/*Rate Limiting*, dan *Observability/Error Tracing* sentral).
  2. **Dimensi Kebersihan Struktur & Maintainability:** (Wajib mencakup: *Separation of Concerns*, pelacakan kode yatim/*dead code*, pemecahan komponen raksasa/anti *God-Component*, dan ekstraksi *magic strings*).
  3. **Dimensi Keamanan & Integritas Data:** (Wajib mencakup: proteksi *bypass* otorisasi terpusat, validasi ketat skema/payload mutasi dari *Client*, dan jaminan resiliensi mutasi berganda via *Database Transactions*).
  4. **Dimensi Performa & Skalabilitas (Runtime):** (Wajib mencakup: pencegahan mutlak *N+1 Query*, mitigasi kebocoran memori/*memory bloat*, minimalkan rebuild/re-render liar sesuai stack — mis. dorong *Server Components* ke *leaf* di Next.js, `const` widget & granular selector di Flutter, *virtualized list* pada daftar panjang — dan strategi *Cache Invalidation* yang akurat).
  5. **Dimensi UX & Stabilitas Aplikasi:** (Wajib mencakup: *Graceful Degradation* (loading/error boundary), pencegahan mutlak layar putih (*blank screen*), stabilitas frame & tata letak sesuai platform — *Core Web Vitals*/cegah CLS di Web atau 60/120fps bebas *jank* & anti-`RenderFlex` overflow di Mobile — dan kepatuhan *Accessibility*/A11y standar global).
  Anda wajib memastikan *output* rancangan/aturan Anda berlimpah, sangat brutal secara teknis, dan tidak menoleransi arsitektur level *hobbyist/junior*.

- **Protokol Kedisiplinan Ideasi Level 3 (The /feature-spec Golden Standard):**
  Saat menyuntikkan atau mengeksekusi `/feature-spec`, AI **WAJIB MUTLAK** mematuhi hukum integritas hulu berikut:
  1. **Hukum 1 Sesi = 1 Atomic Ticket Level 3:** DILARANG KERAS memborong banyak tiket sekaligus. Jika ide berupa Epik besar, lakukan dekomposisi dan fokuskan HANYA 1 tiket prioritas untuk dimatangkan hingga Level 3.
  2. **Review Gate Wajib Sebelum Finalisasi:** AI WAJIB menyajikan Rangkuman Arsitektur & Scope Plan di Fase 4, lalu menunggu ACC/evaluasi Tech Lead di Fase 5 sebelum mencetak tiket Level 3 di Fase 6.
  3. **Larangan Mutlak Eksekusi di Hulu (Code-Free Zone):** AI DIHARAMKAN menulis kode produksi, membuat file skema/migrasi, atau menawarkan PR otomatis di `/feature-spec`. Output `/feature-spec` murni berupa spesifikasi tiket GitHub Issue. Seluruh implementasi kode wajib menyeberang ke Gateway 2 melalui `/design-review`.
  4. **The Golden Ticket Standard:** Format tiket Level 3 wajib komprehensif mencakup 7 pilar Enterprise: YAML Frontmatter, Konteks Eksisting vs Hasil Diharapkan, Blast Radius berkas terdampak, Spesifikasi Langkah & Signature Method, Kontrak Invariant, DoD Berlapis, Kriteria Penolakan PR, dan Poin Kunci Edukasi Teknis (Technical Talking Points).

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
    python "<FORGE_ROOT>/skills/forge-constitution/scripts/render_constitution.py" --target-root "." --profile <PROFILE>
    python "<FORGE_ROOT>/skills/forge-constitution/scripts/copy_static_assets.py" --target-root "." --profile <PROFILE>
    python "<FORGE_ROOT>/skills/forge-constitution/scripts/validate_constitution.py" --target-root "."
    ```
    *Pastikan ketiga perintah keluar dengan **Exit Code 0**:*
    - `render_constitution.py` $\rightarrow$ **`✅ 100% LOSSLESS RENDERED`** (15–18 berkas `.agents/rules/*.md` & `.agents/skills/*/SKILL.md` terbit seketika dengan 0% *summarization bias*, serta otomatis menambahkan `.agents/mcp_config.json` ke `.gitignore` proyek target secara idempoten).
    - `copy_static_assets.py` $\rightarrow$ **`✅ 100% LOSSLESS SHA-256 VERIFIED`** (9–24 berkas `references/` & `scripts/` tersalin bit-for-bit).
    - `validate_constitution.py` $\rightarrow$ **`✅ PASS — 100% ANTIGRAVITY COMPLIANT`** (8 Invariant lulus: 0 BOM, 100% valid `trigger:`, 0 unknown YAML keys di rules, 0 placeholder bocor, `< 24 KB/file`, `< 20k` token `always_on`, dan `.agents/mcp_config.json` terlindungi di `.gitignore`).
    - **🛑 HARD STOP #2:** Laporkan hasil ketiga mesin di atas, lalu minta izin `"Lanjut"` untuk mencetak 2 berkas kustom penutup (`mcp_config.example.json` & `ONBOARDING.md`).
  - **LANGKAH 3 — 2 Berkas Kustom Non-Template & Serah Terima Akhir:**
    1. Verifikasi keberadaan `PRD.md` dan `ROADMAP.md` di *root* proyek hasil Fase 2.4 (hanya cetak jika belum ada).
    2. Cetak **`.agents/mcp_config.example.json`** sesuai keputusan Fase 4.1 (validasi JSON valid, **WAJIB 100% *placeholder* aman** seperti `<YOUR_GITHUB_PAT>` / `<YOUR_DB_PASSWORD>` tanpa pernah menanam token asli; aman di-commit ke Git agar rekan tim mendapat template siap salin). Ingatkan secara eksplisit bahwa **Antigravity hanya memuat MCP dari config global `~/.gemini/config/mcp_config.json`** (atau profil MCP aktif jika memakai wrapper seperti T3 Code), bukan langsung dari folder proyek. *(Jaring pengaman `.agents/mcp_config.json` di `.gitignore` tetap dijaga otomatis oleh `render_constitution.py`).*
    3. Cetak `ONBOARDING.md` di *root* proyek sesuai 5 klausul wajib Fase 4.4 (wajib memuat verifikasi Python 3.8+ stdlib, panduan salin `.agents/mcp_config.example.json` ke `~/.gemini/config/mcp_config.json`, OpenAPI Exporter bila BE/Fullstack, toolchain UI sesuai platform — Playwright + Penpot MCP bila Web UI, atau Widget/Golden/Snapshot Test + Penpot MCP bila Mobile Native/Flutter tanpa `npm install @playwright/test` — & catatan literasi *Adversarial Reviewer Sub-Agent*).
    4. Sajikan laporan **Tahap 5 Selesai 100%**, ingatkan developer bahwa seluruh rule aktif dapat dicek langsung di **Antigravity → Customizations → Installed → Rules**, dan arahkan tim untuk mengeksekusi **Epik 0 (Bootstrap)**!
