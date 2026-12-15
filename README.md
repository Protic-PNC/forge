<div align="center">

<img src="assets/logo.png" alt="FORGE by Protic PNC" width="128" height="128" />

# FORGE

**Enterprise AI Constitution Scaffolder & Senior Architect Mentor**  
*Built for Google Antigravity & Hermes Agent — crafted by [Protic PNC](https://github.com/Protic-PNC)*

[![Version](https://img.shields.io/badge/version-3.7.3-0ea5e9?style=for-the-badge)](plugin.json)
[![Antigravity](https://img.shields.io/badge/Google%20Antigravity-Native%20Plugin-10b981?style=for-the-badge)](https://antigravity.google/docs/plugins)
[![Python](https://img.shields.io/badge/Python-3.8%2B%20Stdlib%20Only-f59e0b?style=for-the-badge)](#prasyarat)
[![Protic PNC](https://img.shields.io/badge/Maintainer-Protic%20PNC-6366f1?style=for-the-badge)](https://github.com/Protic-PNC)

</div>

---

**FORGE** bukan sekadar kumpulan *prompt* statis. Ia adalah **mesin pencetak konstitusi rekayasa perangkat lunak** yang mengubah agen AI di proyekmu menjadi **Mentor Arsitek Senior**—lengkap dengan dokumen produk (`PRD.md`), peta kerja (`ROADMAP.md`), aturan native Antigravity (`.agents/rules/`), dan **10 *slash command* berstandar industri** dari tahap riset kode hingga rilis produksi.

> Dirancang khusus untuk menumbuhkan disiplin *software engineering* nyata sejak bangku kuliah hingga siap kerja di industri: **Anti Yes-Man**, **Anti-Auto-Proceed**, **Tool-First (LSP & MCP)**, dan **100% Deterministik**.

---

## ✨ Mengapa FORGE v3.0.0?

| Masalah Kolaborasi AI Klasik | Solusi Deterministik FORGE |
| :--- | :--- |
| **Yes-Man Syndrome** — AI menyetujui desain cacat demi menyenangkan user | **Devil's Advocate & Deferred Recommendation** — menyajikan 2–3 opsi setara secara objektif beserta sisi gelap & *trade-off* sebelum memberi saran |
| **Auto-Proceed Hijack** — AI langsung menulis kode sebelum desain disetujui | **Two-Gateway Pipeline & Hard Stop Gates** — pemisahan ketat antara Hulu (*Feature Spec*) dan Hilir (*Design Review → Tech Spec → Execute → Review*) |
| **Halusinasi & Green Terminal Fallacy** — AI mengarang *signature* atau mengklaim lulus tanpa bukti | **Tool-First Verification** — wajib validasi via `agent-lsp`, Playwright visual gate, OpenAPI linter/scorecard, & Tier 0 Forensics |
| **LLM Summarization Bias saat Scaffolding** — aturan kepotong saat disalin ulang manual | **Deterministic Python Engine (< 1 detik, 0 `pip install`)** — `render_constitution.py` + `copy_static_assets.py` (SHA-256) + `validate_constitution.py` (8-Invariant Antigravity) |

---

## 🧭 Alur Kerja Standar Industri (*Two-Gateway Pipeline*)

```mermaid
flowchart LR
    A["/forge-constitution<br/>PRD.md & ROADMAP.md"] --> B["/explore<br/>Codebase Tour"]
    B --> C["/feature-spec<br/>Feature Spec / Issue"]
    C --> D["/design-review<br/>Architecture Trade-offs"]
    D --> E["/plan<br/>Tech Spec (docs/specs/)"]
    E --> F["/prototype<br/>UI Contract (FE/Fullstack)"]
    E --> G["/tdd<br/>Red Phase Tests"]
    F --> G
    G --> H["/execute<br/>Bottom-Up Coding"]
    H --> I["/review<br/>4-Tier QA & PR Gate"]
    I --> J["/ship<br/>Release & CHANGELOG.md"]
    H -. "Anomali / Bug" .-> K["/debug<br/>Root-Cause Forensics"]
    K -.-> H
```

---

## 🛠️ 10 Slash Commands Hasil Injeksi FORGE

Setelah proyekmu di-*forge*, agen AI di repositori tersebut langsung dilengkapi 10 perintah modular di `.agents/skills/`:

| Fase | Command | Peran Standar Industri | Artefak Utama |
| :--- | :--- | :--- | :--- |
| **Onboarding** | `/explore` | Tur arsitektur *read-only* 4-lapis + *Active Recall* | Pemetaan kode aktual & `PRD.md` |
| **Hulu (Produk)** | `/feature-spec` | Memecah Epik menjadi **Feature Spec** (*User Story*, *Given/When/Then*, *Business Invariants*, `Covers: FR-XX`) | GitHub Issue, `ROADMAP.md`, `docs/epics/`, `[BDR]` di `PRD.md` |
| **Hilir (Desain)** | `/design-review` | Wawancara arsitektur 1-on-1, detektor *blindspot*, & isolasi branch Git | Konsensus desain & branch `<type>/issue-XX-slug` |
| **Hilir (Teknis)** | `/plan` | Menyusun **Tech Spec** *bottom-up*, validasi LSP, kontrak OpenAPI, & *Adversarial Review* 3-lensa | `docs/specs/issue-XX-*.md`, `implementation_plan.md`, `docs/api/openapi.json` |
| **Hilir (UI)** | `/prototype` | *Visual Contract Gate* (Penpot MCP, anti-slop design guide, *state matrix*) *(FE/Fullstack)* | Desain tervalidasi & `docs/specs/ui-states.csv` |
| **Hilir (Uji)** | `/tdd` | Menulis skenario pengujian gagal (*Strict Red Phase*) sebelum kode produksi | Automated test suite |
| **Hilir (Kode)** | `/execute` | Implementasi kode *bottom-up* dengan *Blast-Radius Guard* & kontrak API | Kode produksi terisolasi |
| **Hilir (QA)** | `/review` | **Code Review & 4-Tier QA Gate** (Tier 0 Forensics, Lint, Test, Build, Visual Playwright, OpenAPI Scorecard, Adversarial Review) | Draf PR (`Closes #XX`) & centang `[x]` di `ROADMAP.md` |
| **Hilir (Bug)** | `/debug` | Investigasi akar masalah berbasis bukti (*Iron Law of Diagnosis* & *3-Fix Escalation Rule*) | Patch terverifikasi |
| **Rilis** | `/ship` | *Release hygiene*, generasi `CHANGELOG.md` deterministik, & *Demo Cheat Sheet* | `CHANGELOG.md` & release tag |

---

## 📁 Struktur Repositori Proyek Hasil FORGE

Setiap proyek yang ditempa dengan `/forge-constitution` memiliki tata letak dokumen yang rapi, transparan, dan siap dipamerkan sebagai portofolio profesional:

```text
proyek-kamu/
├── PRD.md                            # Project PRD (Vision, UJ-N, Glossary, RULE-N, FR-N, Non-Goals, BDR)
├── ROADMAP.md                        # Peta Epik, Traceability [Covers: FR-XX], [P] Parallel Strategy, & Checkpoints
├── ONBOARDING.md                     # Panduan setup developer baru & verifikasi toolchain
├── CHANGELOG.md                      # Riwayat rilis (dihasilkan oleh /ship)
├── docs/
│   ├── api/openapi.json              # Kontrak OpenAPI (khusus BE / Fullstack)
│   ├── epics/<epic-slug>.md          # Preservasi konteks epik multi-tiket
│   └── specs/issue-01-feat-auth.md   # Arsip Tech Spec permanen dari /plan
└── .agents/
    ├── forge_manifest.json           # Single Source of Truth DNA proyek (untuk /forge-update)
    ├── rules/                        # Antigravity Native Rules (4 always_on + 3 model_decision)
    │   ├── 00-router.md
    │   ├── MASTER_RULES.md
    │   ├── PERSONA_MENTOR.md
    │   ├── META_RULES.md
    │   ├── ARCHITECTURE.md           # DNA teknis + ADR Log
    │   ├── DESIGN.md                 # Konstitusi visual 7 pilar + DDR Log (FE/Fullstack)
    │   └── GIT_WORKFLOW.md
    └── skills/                       # 11 modular workspace skills + references & stdlib scripts
```

---

## 💻 Prasyarat & Instalasi

### Prasyarat
- **Git** & **Python 3.8+** *(100% Python Standard Library — tidak butuh `pip install` atau `venv`)*.

### Opsi A — Google Antigravity CLI *(Paling Cepat — 1 Baris)*
```bash
agy plugin install https://github.com/Protic-PNC/forge
```

### Opsi B — Google Antigravity IDE / App *(Manual Clone)*
```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini\config\plugins"
git clone https://github.com/Protic-PNC/forge.git "$HOME\.gemini\config\plugins\forge"
```
> Buka **Customizations → Installed** di Antigravity dan pastikan plugin **FORGE** aktif (restart IDE bila baru pertama kali *clone*).

### Opsi C — Hermes Agent CLI *(Windows PowerShell)*
```powershell
git clone https://github.com/Protic-PNC/forge.git "$env:LOCALAPPDATA\hermes\forge"
New-Item -ItemType Junction -Path "$env:LOCALAPPDATA\hermes\skills\forge-constitution" -Value "$env:LOCALAPPDATA\hermes\forge\skills\forge-constitution"
New-Item -ItemType Junction -Path "$env:LOCALAPPDATA\hermes\skills\forge-update" -Value "$env:LOCALAPPDATA\hermes\forge\skills\forge-update"
```

---

## 🚀 Cara Menggunakan

### 1. Menempa Proyek Baru (`/forge-constitution`)
Buka proyekmu di Antigravity atau Hermes, lalu ketik:
```text
/forge-constitution
```
Ikuti **5 Tahap Wawancara Arsitek**:
1. **Penggalian DNA Proyek** — visi, stack, aktor, & *trade-off* teknis.
2. **Blueprint Produk & Roadmap** — mencetak `PRD.md` (berbasis *BMAD-METHOD* MIT) dan `ROADMAP.md` (berbasis *BMAD + spec-kit* MIT).
3. **Kalibrasi Hukum & Kualitas** — standar pengujian, review, & desain.
4. **Konfigurasi Panca Indera (MCP & LSP)** — aktivasi tool relevan sesuai stack.
5. **Injeksi Fisik Deterministik (3 Langkah, < 1 Detik)** — menulis `.agents/forge_manifest.json` → menjalankan `render_constitution.py`, `copy_static_assets.py` (SHA-256), & `validate_constitution.py` (8-Invariant Antigravity) → mencetak `ONBOARDING.md`.

### 2. Memperbarui Plugin & Sinkronisasi Proyek (`/forge-update`)
- **Notifikasi Otomatis Proyek Tertinggal (`SessionStart` Hook + Local-First & GitHub 1h Cache):** Saat kamu membuka percakapan baru di proyek FORGE mana pun di Antigravity / T3 Code, `hooks.json` (`SessionStart`) otomatis membandingkan `.agents/forge_manifest.json` proyek melawan `max(plugin.json lokal di laptop, plugin.json GitHub cache 1 jam)` (0 *tool call* AI, 0 jaringan untuk proyek non-FORGE, dan *fail-open* saat offline) lalu mengingatkan jika `/forge-update` tersedia. Selain itu, `/feature-spec` tetap membawa *Local-First + 1h Remote Checker* untuk lintas platform termasuk Hermes CLI.
- **Otomatis saat dipanggil (*Pre-Flight Sync*):** Setiap kali kamu menjalankan `/forge-constitution` atau `/forge-update` pada instalasi *Git clone*, `check_forge_update.py` otomatis menarik rilis terbaru (`git pull --ff-only origin main`, *fail-open* saat offline).
- **Pembaruan Manual (bila memakai Opsi A / non-Git):**
```powershell
# Antigravity CLI (Opsi A — non-Git)
agy plugin install https://github.com/Protic-PNC/forge

# Antigravity Clone (Opsi B)
git -C "$HOME\.gemini\config\plugins\forge" pull --ff-only

# Hermes Agent (Opsi C)
git -C "$env:LOCALAPPDATA\hermes\forge" pull --ff-only
```
Lalu di dalam repositori proyek yang sudah pernah di-*forge*, jalankan:
```text
/forge-update
```
Mesin **Declarative Re-render** akan:
- Mendeteksi secara presisi hanya blueprint yang berubah di rentang rilis `releases.json`.
- Merender ulang secara *lossless* dalam `< 1 detik` sambil **menjaga 100% utuh** `ADR_LOG`, `DDR_LOG`, `PRD.md`, `ROADMAP.md`, dan `ONBOARDING.md`.
- Otomatis membersihkan folder skill *legacy* saat migrasi dari `v2.x` → `v3.0.0`, lalu memvalidasi ulang 8 invariant Antigravity.

---

<div align="center">

*Ditempa dengan disiplin rekayasa perangkat lunak untuk melahirkan engineer yang tangguh.*  
**Maintained by [Protic PNC](https://github.com/Protic-PNC)**

</div>
