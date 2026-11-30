# PANDUAN PENCETAKAN `DEVELOPMENT_ROADMAP.md` (STANDAR TERKURASI `BMAD-METHOD` + `github/spec-kit`)
**Direktori Rujukan On-Demand untuk Fase 2.4b (`/forge-constitution`)**

> 🎯 **Tujuan & Atribusi Standar (MIT):**
> Mengubah `DEVELOPMENT_ROADMAP.md` dari sekadar daftar checkbox datar menjadi **peta eksekusi tim yang terukur, dapat ditelusuri ke `PRD.md`, dan bebas duplikasi**, dengan menyaring tepat **5 prinsip selevel (*same altitude*, 0% konflik instruksi)** dari `bmad-code-org/BMAD-METHOD` (*Epic Inception & Requirement Coverage*, MIT) dan `github/spec-kit` (*Parallel `[P]`, Dependencies, & Epic Checkpoints*, MIT).

---

## ⚖️ 5 ATURAN WAJIB PENCETAKAN `DEVELOPMENT_ROADMAP.md`

### 1. Altitude *Chunky Vertical Story* (Anti Mega-Bullet & Anti File-Path)
- **1 Item = 1 *Vertical Story* yang dapat diuji & didemokan mandiri** (mencakup sisi backend + frontend yang saling tersambung untuk 1 kemampuan nyata pengguna).
- ❌ **DILARANG Mega-Bullet:** Haram menumpuk 6–8 fitur besar ke dalam 1 baris checkbox (misal menyatukan Snap Token + UI Bayar + Countdown + Webhook + Auto-Cancel + Refund dalam 1 baris). Pecah menjadi 2–3 story atomik yang sehat!
- ❌ **DILARANG File-Path Mikro:** Haram menaruh nama file kode (`src/models/User.php`, `T012`) di roadmap — pemetaan file & urutan *Bottom-Up* adalah tugas `/plan` di hilir.

### 2. *Requirement Coverage Traceability* (`[Covers: FR-XX, RULE-XX]`)
- Setiap item pada **Epik 1 s.d. Epik 3** **WAJIB** mencantumkan ID requirement dari **`PRD.md`** yang dicakupnya (format: `[Covers: FR-01, FR-02, RULE-03]`).
- **Self-Check Wajib Sebelum Cetak:** Pastikan **100% `FR-N` dari `PRD.md`** (yang masuk MVP) sudah muncul pada minimal 1 item di Epik 1–3 agar tidak ada satu pun kebutuhan produk yang diam-diam tercecer!

### 3. Penanda Paralel Tim (`[P]`), Dependensi (`Depends:`), & *Parallel Team Strategy*
- Beri kode ID permanen per story (`E1-S1`, `E1-S2`, `E2-S1`, dst.).
- Sematkan tag **`[P]`** pada item yang aman dikerjakan **secara paralel oleh anggota tim lain** (tidak menyentuh modul/file inti yang sama dan prasyaratnya sudah terpenuhi).
- Cantumkan prasyarat blokirnya dengan format **`(Depends: E1-S2)`** (atau `(Blocking Prerequisite)` untuk fondasi Epik 1).
- Sertakan 1 seksi ringkas **`## 🤝 Execution Order & Parallel Team Strategy`** di bagian bawah roadmap untuk menjelaskan: (a) Epik 1 memblokir Epik 2+, dan (b) bagaimana 2–4 anggota tim bisa membagi story Epik 2–3 secara paralel tanpa konflik Git.

### 4. *Independent Demo Checkpoint* per Epik & *Riskiest Path First*
- Di akhir **setiap Epik (Epik 1, Epik 2, Epik 3)**, wajib cantumkan tepat 1 baris **`🏁 Checkpoint Demo Epik X:`** yang menjelaskan hal konkret apa yang sudah bisa didemokan secara *end-to-end* ke dosen/stakeholder begitu epik tersebut selesai.
- ***Riskiest Path First*:** Tempatkan jalur integrasi teknis paling berisiko (misal Payment Gateway / Webhook / API Eksternal) lebih awal pada Epik 2, bukan ditunda di akhir menjelang demo UAS.

### 5. *Zero Duplication* dengan `PRD.md` (*Single Source of Truth*)
- **DILARANG** mengulang tabel **Aktor & RBAC** maupun tabel **Fitur Ditunda (*Non-Goals / Explicitly Deferred*)** di dalam `DEVELOPMENT_ROADMAP.md` — cukup cantumkan 1 baris tautan resmi ke `[PRD.md](./PRD.md)` di blok header atas agar roadmap tidak pernah menjadi basi (*stale*) saat `PRD.md` direvisi.

---

## 📋 FORMAT BAKU RINGKAS `DEVELOPMENT_ROADMAP.md`

```markdown
# DEVELOPMENT ROADMAP — [NAMA PROYEK]

> **Kompas Eksekusi & Urutan Kerja Tim**  
> **Sumber Kebenaran Bisnis, Aktor, Aturan (`RULE-N`), & Fitur Ditunda (`Non-Goals`):** [PRD.md](./PRD.md)  
> **Sumber Kebenaran Arsitektur Teknis:** [.agents/rules/ARCHITECTURE.md](./.agents/rules/ARCHITECTURE.md)

---

## ⚡ Epik 0: Pra-Sprint & Bootstrap Lingkungan
> ⚡ Mode Bootstrap: Item di Epik 0 tidak perlu melalui SOP `/edeate`–`/audit`. Cukup minta AI mengeksekusinya langsung lalu commit ke `main` sebelum memulai Epik 1.

- [ ] **E0-01** `[Manual/Setup]` Eksekusi `ONBOARDING.md` (verifikasi Python 3.8+, SDK, MCP/LSP lokal).
- [ ] **E0-02** Setup baseline kontrak `docs/api/openapi.json` *(khusus BE/Fullstack)* & kalibrasi final `.agents/rules/DESIGN.md` *(khusus FE/Fullstack)*.

---

## 🧱 Epik 1: Fondasi Aplikasi & MVP Inti (*Foundational — Memblokir Epik 2+*)
> 🛡️ Mulai Epik 1–3, setiap item WAJIB masuk lewat `/edeate` (tautkan `(Issue #X)`) dan hanya dicentang `- [x]` setelah lulus `/audit`.

- [ ] **E1-S1** *(Blocking Prerequisite)* **[Covers: FR-01]** — Inisialisasi struktur proyek, skema DB inti, & seeder awal.
- [ ] **E1-S2** *(Depends: E1-S1)* **[Covers: FR-02, RULE-01]** — Autentikasi, RBAC, & navigasi dasar per peran.
- **🏁 Checkpoint Demo Epik 1:** [Apa yang sudah bisa didemokan mandiri begitu Epik 1 tuntas].

---

## 🛠️ Epik 2: Mesin Transaksi Inti & Dapur Operasional (*Riskiest Path First*)
- [ ] **E2-S1** `[P]` *(Depends: E1-S2)* **[Covers: FR-03, FR-04, RULE-02]** — [Vertical Story 1].
- [ ] **E2-S2** `[P]` *(Depends: E1-S2)* **[Covers: FR-05, RULE-03]** — [Vertical Story 2 — jalur integrasi paling berisiko diuji awal].
- **🏁 Checkpoint Demo Epik 2:** [Apa yang sudah bisa didemokan *end-to-end* begitu Epik 2 tuntas].

---

## 🚀 Epik 3: Pengayaan Etalase, Hardening, & Rilis (`/ship`)
- [ ] **E3-S1** `[P]` *(Depends: E2-S2)* **[Covers: FR-08]** — [Vertical Story Pengayaan].
- [ ] **E3-S2** *(Depends: E3-S1)* **[Covers: All MVP FR]** — Uji *end-to-end*, hardening performa/keamanan, & rilis `/ship`.
- **🏁 Checkpoint Demo Epik 3:** Aplikasi siap demo UAS & portofolio penuh.

---

## 🤝 Execution Order & Parallel Team Strategy
1. **Fase Blocking (Kerja Bersama):** Seluruh tim menuntaskan **Epik 0 & Epik 1** terlebih dahulu agar fondasi DB, Auth, & kontrak API stabil.
2. **Fase Paralel (Setelah Epik 1 Hijau):** Item bertanda `[P]` di Epik 2–3 dapat dibagi serempak antar anggota tim pada cabang Git terisolasi (`feature/issue-XX-...`) tanpa saling menimpa berkas inti.
```
