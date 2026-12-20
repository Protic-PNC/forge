# PANDUAN REFERENSI: FORMAT FEATURE SPEC RINGKAS (5 PILAR AKADEMIK)
**Direktori Rujukan On-Demand untuk Fase 6 (`/feature-spec` — Profil `academic`)**

---

## 📋 Anatomi Feature Spec Akademik (5 Pilar Terarah — ZPD-Friendly)

Setelah otorisasi ACC diberikan di Fase 5, AI mencetak **TEPAT SATU (1) FEATURE SPEC** menggunakan format 5 pilar yang ringkas, konkret, dan langsung bisa diterjemahkan ke kode datar (`Route → Controller → Model` di Backend; `Screen → Provider/State → ApiService` di Client):

````markdown
```yaml
---
name: "[TIPE_TIKET]: [Nama Tiket yang Jelas]"
about: "Feature Spec — spesifikasi fungsional & teknis profil academic (ZPD-friendly)"
title: "[TIPE_TIKET]: [Nama Tiket yang Jelas]"
milestone: "Epik [X]: [Nama Epik]"
labels: ["[kompleksitas: s/m/l]", "[domain/layer]"]
assignees: ""
---

### 1. Identitas Feature Spec, Traceability, & Panduan Branch
* **Target GitHub Issue:** `#<nomor-issue>` *(Wajib diisi setelah issue dibuat)*
* **Pola Branch Resmi:** `<prefix>/issue-<nomor>-<nama-fitur>` *(Contoh: feature/issue-12-profil-user)*
* **Milestone / Induk Epik:** Epik [X] ([Nama Epik]) → Sub-poin: `[Nama Sub-poin]`
* **Traceability (`PRD.md`):** `[Covers: FR-XX, RULE-XX]` *(Wajib merujuk ID aktual di `PRD.md`)*
* **User Story:** *"Sebagai **[Aktor dari PRD.md]**, saya ingin **[aksi spesifik]**, sehingga **[manfaat nyata]**."*
* **Acceptance Criteria (Given / When / Then):**
  - **Skenario Utama (Happy Path):** **Given** [kondisi awal], **When** [aksi user/sistem], **Then** [hasil terukur].
  - **Skenario Gagal Dasar:** **Given** [input kosong / salah format / belum login], **When** [aksi dilakukan], **Then** [pesan error jelas yang ramah pengguna].
* **Kondisi Eksisting & Hasil Diharapkan:** [Ringkas 2–3 poin kondisi file/layar sekarang vs hasil akhir yang terukur].

---

### 2. Skenario Akses & State Dasar (Pilih Bagian yang Relevan)

<!-- BAGIAN A: JIKA TIKET BACKEND / API -->
| Aksi / Endpoint | Siapa Boleh Akses? | Catatan Kepemilikan Data |
| :--- | :--- | :--- |
| `GET /api/...` | [Publik / User login / Admin] | [Hanya data milik user login (`user_id` dari sesi)] |
| `POST / PUT / DELETE /api/...` | [User login / Admin] | [Tolak 401/403 jika bukan pemilik/role sah] |

<!-- BAGIAN B: JIKA TIKET FRONTEND / MOBILE UI -->
| Layar / Komponen | State Wajib (Loading / Empty / Error / Data) | Responsivitas & Interaksi Dasar |
| :--- | :--- | :--- |
| `[Nama Layar]` | [Indikator loading, pesan data kosong, pesan error ramah] | [Scrollable aman, tombol jelas, tidak overflow] |

---

### 3. Aturan Validasi & Integritas Data Dasar
* **Validasi Input Wajib:** [Daftar field wajib, panjang minimal/maksimal, format email/angka dasar].
* **Anti-Spoofing & Kepemilikan:** [Identitas `user_id` / `role` selalu diambil dari sesi server, bukan dari payload form client].
* **Privasi Dasar:** [Kolom sensitif seperti `password_hash` / token dilarang muncul di respons JSON].

---

### 4. Peta Berkas & Langkah Implementasi Datar (Anti Over-Abstraction)
* **Berkas Dimodifikasi:** `...`
* **Berkas Baru (Target ringkas, hindari pecah file berlapis):** `...`
* **Urutan Langkah:**
  - [ ] 1. **Skema & Model:** Pastikan tabel/kolom dan query dasar di Model siap.
  - [ ] 2. **Validasi & Logika Langsung:** Tulis validasi input + logika alur di Controller/Provider secara lurus dari atas ke bawah (tanpa `Interface`, `DTO`, `Factory`, atau `Lock` rumit yang belum dibutuhkan).
  - [ ] 3. **UI / Integrasi:** Hubungkan layar ke endpoint/state dengan penanganan Loading, Empty, dan Error yang jelas.
  - [ ] 4. **Uji Otomatis Dasar:** Uji alur utama sukses, validasi gagal, dan akses ditolak (401/403).

---

### 5. Kriteria Selesai (DoD) & Poin Presentasi Mahasiswa
- [ ] Linter/static analyzer stack lulus 0 error.
- [ ] Tes otomatis alur utama & kasus gagal dasar lulus 100%.
- [ ] Kode bersih, linear, dan bisa dijelaskan oleh mahasiswa dalam ≤ 2 menit saat presentasi/responsi.
* **Poin Belajar (The "Why"):** [1–2 kalimat sederhana alasan rancangan yang bisa langsung dipakai saat tanya jawab dosen].
```
````

---

## 🛑 PROTOKOL PENYERAHAN TIKET, OTOMASI ISSUE, & CENTANG ROADMAP

Setelah mencetak Feature Spec di atas, AI **DILARANG** menulis kode produksi atau menjalankan perintah Git di sesi `/feature-spec`. Jalankan 3 langkah penutup berurutan:
1. **Tawarkan Otomasi GitHub Issue via MCP (`create_issue`)** dengan Milestone `Epik [X]`.
2. **Tautkan Nomor Issue di `ROADMAP.md`** tanpa mencentang selesai (`- [ ] [Nama Sub-Poin] (Issue #[Nomor])`, atau sub-bullet terindentasi bila *Split-Story*).
3. **Handover ke Gateway 2:** Arahkan developer membuka branch baru dan memanggil `/design-review #[Nomor]`.
