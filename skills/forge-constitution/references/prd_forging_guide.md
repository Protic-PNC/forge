# PANDUAN PENCETAKAN `PRD.md` BERBASIS STANDAR UPSTREAM LOSSLESS (`BMAD-METHOD` + `spec-kit`)
**Direktori Rujukan On-Demand untuk Fase 2.4a (`/forge-constitution`)**

> 🔒 **Prinsip 100% Lossless Upstream (Bahasa Inggris Asli):**
> Struktur `PRD.md` FORGE **TIDAK** dikarang dari asumsi AI, melainkan merujuk langsung pada **2 template PRD standar industri berlisensi MIT** dari `bmad-code-org/BMAD-METHOD` (55.8K ⭐, v1.1.0) yang disimpan **100% bit-for-bit lossless** di `references/upstream/` (terpantau oleh `/upstream-sync`):
> - **Proyek Kecil / Statis / 1 Aktor:** `references/upstream/bmad_template_prd_light.md`
> - **Proyek Multi-Aktor / Transaksi / Aturan Bisnis Kompleks:** `references/upstream/bmad_template_prd.md`

---

## 🗺️ 1. Peta Seksi Wajib `PRD.md` (Bebas Duplikasi dengan Dokumen FORGE Lain)

Sebelum mencetak `PRD.md` di **root repositori proyek** (Fase 2.4a), AI **WAJIB** membaca template upstream BMAD yang sesuai di atas, lalu menerapkannya dengan pemetaan tanggung jawab FORGE berikut:

| Seksi BMAD (`PRD.md` di Root Proyek) | Status di FORGE | Isi Wajib dari Hasil Diskusi Tahap 1–2 |
| :--- | :---: | :--- |
| **`Vision`** | ✅ **WAJIB** | 1–2 paragraf jelas: produk apa ini, untuk siapa, dan masalah nyata apa yang diselesaikan. |
| **`Users and Journeys` (`UJ-N`) + Diagram Mermaid** | ✅ **WAJIB** | Daftar seluruh aktor (login & internal `System`), wewenang utama, alur *User Journey* (`UJ-1`, `UJ-2`, ...), **plus 1 diagram `flowchart LR` / `stateDiagram-v2` Mermaid** alur bisnis *end-to-end* agar anggota tim langsung paham gambaran besar dalam 10 detik. |
| **`Glossary`** | ✅ **WAJIB** | Kamus istilah domain yang disepakati (mis. beda *Estimasi Berat* vs *Berat Aktual*, *Pesanan Online* vs *Walk-In*) agar AI di `/edeate`, `/plan`, & `/prototype` memakai istilah 100% seragam. |
| **`Rules` (`RULE-N`)** | ✅ **WAJIB** | **Rumah permanen seluruh resolusi celah bisnis Fase 1.1–2.3** (aturan tarif/satuan/ongkir, alur pembayaran/COD/sandbox, batas waktu *auto-expire*, pembatalan & refund, *soft delete*, kebijakan non-stackable, dsb.) yang wajib dipatuhi seluruh fitur di bawahnya. |
| **`Features and Requirements` (`FR-N`)** | ✅ **WAJIB** | Kemampuan teruji berformat `"[Aktor] dapat [aksi] [dalam kondisi]"` dikelompokkan per fitur + **Inventaris Layar Terkunci** dari Fase 2.2. |
| **`Non-Goals` & `MVP Scope`** | ✅ **WAJIB** | Daftar eksplisit *In-Scope* vs *Out-of-Scope / Ditunda* beserta alasan 1 baris (*"stop invention below"* — mencegah AI/tim menambah fitur liar di luar kesepakatan). |
| **`Decisions`** | ✅ **WAJIB** | Catatan 1 baris per keputusan kunci (*apa yang dipilih, mengapa, dan alternatif yang dikalahkan*), termasuk **deviasi sadar terhadap dokumen UTS / Figma awal** agar teman kelompok tidak bingung. |
| **`Open Questions` (`OQ-N`)** | ✅ **WAJIB** *(jika ada)* | Pertanyaan yang belum final diberi penanda **`[NEEDS CLARIFICATION: ...]`** *(pola `github/spec-kit`, MIT)* + penanggung jawabnya. |
| **`<!-- PRD_REVISION_LOG_START -->`** | ✅ **WAJIB** | Zona hidup paling bawah untuk mencatat perubahan aturan bisnis makro di tengah sprint (`[BDR-YYYY-MM-DD]`) oleh `/edeate` atas izin developer. |

---

## 🚫 2. Batas Anti-Duplikasi & Anti-Halusinasi (Prinsip BMAD)

1. **DILARANG Duplikasi ke Dokumen FORGE Lain:**
   - Seksi `Technical Approach / Architecture` $\rightarrow$ **DELEGASIKAN** (cukup 1 baris tautan ke `.agents/rules/ARCHITECTURE.md`).
   - Seksi `Development Roadmap / Epik` $\rightarrow$ **DELEGASIKAN** (cukup 1 baris tautan ke `DEVELOPMENT_ROADMAP.md`).
   - Seksi `Visual Design System` $\rightarrow$ **DELEGASIKAN** (cukup 1 baris tautan ke `.agents/rules/DESIGN.md` khusus FE/Fullstack).
2. **Patuhi Hukum *Drop Unused Sections* BMAD:**
   Seksi opsional enterprise di `bmad_template_prd.md` (seperti *Hardware & Deployment*, *Consumer Migration*, *SLOs*, *AI Behavior*) **WAJIB DILEWATI** jika memang tidak relevan dengan proyek mahasiswa.
3. **Hukum Anti-Karangan BMAD:**
   > *"The user remembers making every decision in it, and nothing was invented to fill a section."*
   AI **DILARANG KERAS** mengarang aturan bisnis atau metrik fiktif yang tidak pernah dibahas dengan developer. Jika ada hal yang belum diputuskan, taruh di `Open Questions (OQ-N)` dengan tag `[NEEDS CLARIFICATION: ...]`.

---

## 🧱 3. Blok Penutup Wajib di Bagian Paling Bawah `PRD.md`

```markdown
---

## Business Decision & Revision Log (BDR)
<!-- PRD_REVISION_LOG_START -->
- **[YYYY-MM-DD] [BDR-001 — Baseline PRD]:** Pengesahan spesifikasi produk awal hasil `/forge-constitution` Tahap 1–2.
<!-- PRD_REVISION_LOG_END -->
```
