# PANDUAN LANGKAH MANDIRI — {{JOB_TITLE}} ({{PROJECT_NAME}})

> **Panduan Kerja & Sumber Peta Commit (FORGE `v{{FORGE_VERSION}}` | Tier `practice`)**  
> Menggunakan **Heading Markdown murni** (`### Commit #N — ...`, tanpa lipatan collapse) agar posisi baca di VS Code tidak pernah ter-reset saat berpindah tab dan mudah dinavigasi via *Outline* (`Ctrl+Shift+O`).

- **PIC (Anggota):** {{JOB_PIC}}
- **Branch Git Utama:** `{{JOB_BRANCH}}`
- **Rujukan Bersama:** [BLUEPRINT.md]({{BLUEPRINT_REL_PATH}})
- **Prasyarat Lintas-Job (*Dependency Gate*):** {{JOB_DEPENDS_ON}}
- **Area File Eksklusif:** {{OWNED_FILES}}

---

## TAHAP 0: Persiapan Cepat
1. Nyalakan server lokal & database (bila proyek memakai DB), lalu pastikan berada di branch kerja `{{JOB_BRANCH}}` (`git checkout -b {{JOB_BRANCH}}`).
2. Jika bagian ini memiliki **Prasyarat Lintas-Job**, pastikan file fondasi terkait sudah ada di disk (`git pull origin main` bila belum).
3. **Mulai mengetik manual:**
   - **Jalur A (IDE Agent):** Ketik **`/step`** untuk membuka 1 sub-blok mikro, ketik di VS Code, lalu balas **`cek`**.
   - **Jalur B (Gems / Projects Web):** Upload `BLUEPRINT.md` & file ini 1x ke *Knowledge*, tempel `PROMPT_TUTOR_WEB.md` ke *Instructions*, lalu ketik **`STEP #1`**.

---

## Aturan Bisnis & Keamanan Khusus Bagian Ini
{{JOB_RULES_SUMMARY}}

---

## Peta Langkah Commit (`[BARU]` → `L1+` | `[ULANG]` → `L1`)

{{JOB_STEPS_MARKDOWN}}

---

## Penutup — Kesiapan Presentasi & *Live Coding*
Setelah seluruh commit selesai dan diuji di browser/terminal lokal, jalankan **`/simulasi`** *(Jalur A IDE Agent)* atau ketik **`SIMULASI DOSEN`** *(Jalur B Web Tutor)* untuk latihan 5 pertanyaan penguji + 1 tantangan *live coding* 3 menit!
