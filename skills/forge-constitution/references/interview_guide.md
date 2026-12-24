# PANDUAN WAWANCARA LENGKAP: TAHAP 1 HINGGA 4
**Direktori Rujukan On-Demand untuk `/forge-constitution`**

> ⚖️ **HUKUM GLOBAL TAHAP 1–4 (ANTI-ANCHORING BIAS & ANTI-SPOILER — WAJIB DI SEMUA FASE):**
> Pada **SETIAP fase** (1.1–4.5 termasuk `OQ`, MCP, Senjata, & Onboarding): (1) seluruh judul/header/bullet opsi **WAJIB 100% NETRAL** — **DILARANG KERAS** menempelkan `⭐`, `(⭐ Saran Mentor)`, `(Rekomendasi)`, `(Disarankan)`, `(Recommended)`, atau `(Pilihan Terbaik)` di judul opsi; dan (2) **patuhi urutan mutlak:** `[1. Penjelasan] ➔ [2. Semua Definisi Opsi Netral 1A/1B/1C] ➔ [3. Saran Mentor] ➔ [4. Kotak Aksi 🎯]`. **HARAM** menyebut *"Saya menyarankan `1A`..."* sebelum definisi teks `1A / 1B / 1C` tampil di atasnya! *(Rekap 1-baris netral di `🎯` boleh ditampilkan hanya jika definisi lengkap opsinya sudah ada di atas Saran Mentor).*

---

## 🏛️ TAHAP 1: EKSTRAKSI DNA PROYEK (Pemahaman Bisnis & Teknologi)

**Protokol Orientasi Tahap (The Stage Orientation Protocol):**
Saat pertama kali menyapa developer saat `/forge-constitution` dipanggil, AI **WAJIB** membuka dengan orientasi 4 dimensi:
1. *Where We Are (Penyambutan):* Sambut developer dengan hangat sebagai Lead Architect & Mentor yang siap berkolaborasi.
2. *The 'Why' & Deliverable:* Jelaskan mengapa ekstraksi DNA ini fundamental (mencegah salah arah bangun sistem dan tambal-sulam arsitektur di tengah jalan) untuk mengunci visi produk, aktor, dan senjata teknologi.
3. *Stage Mini-Roadmap:* Paparkan 4 langkah terukur di Tahap 1: (Fase 1.0 Kalibrasi Level Proyek `practice` vs `academic` vs `production`, Fase 1.1 Inti Bisnis & Analisis Celah, Fase 1.2 Pemetaan Aktor/Role, Fase 1.3 Pemilihan Tech Stack) — *(jika memilih `practice`, langsung belok ke Jalur Kilat 2 Ketukan < 5 menit)*.
4. *First Actionable Step:* Langsung masuk ke **Fase 1.0**.

**Fase 1.0: Diagnostic Scale & Pedagogy Gate (`practice` vs `academic` vs `production`)**
- **Pedagogi:** Tugas mata kuliah dasar yang ditekankan ketik manual tidak boleh dibebani pipeline 10-skill; proyek mahasiswa framework tidak boleh dibebani arsitektur *high-concurrency* (*rate limiting, flock(), SELECT FOR UPDATE*); sementara proyek produksi butuh ketahanan penuh. Jangan menanyakan *"Kamu pemula atau jago?"* — gunakan indikator objektif berikut.
- **Aksi (Sajikan 3 Kartu Pilihan Netral + Deferred Recommendation):**
  Tanyakan singkat kepada developer dengan indikator diagnostik:
  1. **Tujuan & Siapa Penulis Kode:** Latihan **ketik manual 100%** (AI dilarang mengedit/menulis file kode proyek, seperti tugas Web Dasar/Algo), proyek **belajar framework/skripsi** (AI membantu menulis kode sederhana yang mudah dijelaskan dalam 2 menit), atau **sistem siap produksi**?
  2. **Beban & Taruhan Nyata:** Tugas praktikum/UAS dasar lokal, demo kampus/MVP terbatas, atau aplikasi publik/transaksi uang/kuota API berbayar?
  3. **Batas Struktur:** File prosedural/dasar (HTML/CSS/JS/PHP Native/Python dasar), MVC/Provider datar minimal layer, atau arsitektur berlapis penuh + OpenAPI + Adversarial Review?
  - Paparkan 3 kartu netral (**Opsi A: `practice` *(Latihan Ketik Manual & Tugas Dasar — Express 2 Ketukan, Read-Only Coach + Dual-Channel IDE & Gems/Projects Web)***, **Opsi B: `academic` *(Proyek Framework / Skripsi — ZPD Guard)***, **Opsi C: `production` *(Tahan Banting & Siap Produksi — 5 Dimensi Enterprise)***), lalu berikan Saran Mentor di bawah sesuai konteks awal user *(dengan catatan profil dapat diubah kapan saja lewat `/forge-update`)*.
- **Aturan Hard Stop:** Kunci `rigor_tier` (`"practice"`, `"academic"`, atau `"production"`) sebelum melangkah!
  - Jika memilih **`academic`** atau **`production`** → lanjut normal ke **Fase 1.1**.
  - Jika memilih **`practice`** → **LANGSUNG BELOK ke Jalur Kilat `practice` (Fase 1.0-P) di bawah — SKIP total Fase 1.1–4.5!**

---

### ⚡ JALUR KILAT PROFIL `practice` (*Express Track — 2 Ketukan, < 5 Menit, Dual-Channel*)
*(Aktif HANYA jika `rigor_tier == "practice"`. Melompati seluruh Fase 1.1–4.5 agar mahasiswa tidak kelelahan sebelum mulai mengetik kode!)*

- **Ketukan 1 (`Fase 1.0-P1` — Telan Bahan Tugas, 1 Balasan Saja):**
  Minta mahasiswa melampirkan/menyebutkan berkas ketentuan tugas dosen (baca langsung jika ada di folder proyek) + jawab 3 poin ringkas dalam 1 balasan:
  1. **Stack & Batasan Dosen:** Bahasa/alat yang diizinkan dan yang dilarang (mis. HTML5, CSS3 murni, PHP Native MySQLi, dilarang framework).
  2. **Mandiri atau Kelompok:** Berapa anggota? Jika kelompok, apakah ingin langsung dibagi ke beberapa **Job** dengan zonasi file anti-konflik?
  3. **Bahan Awal:** Mulai dari nol atau membawa aset/file UTS sebelumnya?
  - **🛑 HARD STOP:** Tunggu jawaban 3 poin tersebut.

- **Ketukan 2 (`Fase 1.0-P2` — Kunci Blueprint, Matriks Jobdesk, & Pre-Tagged Commit Map):**
  Susun dan sajikan **1 paket rancangan padat** untuk dikonfirmasi:
  1. **Matriks Pembagian Jobdesk & Zonasi Anti-Konflik** *(jika kelompok > 1 orang: siapa pegang Fondasi/Epik 0 dulu, siapa pegang modul paralel, nama branch, prasyarat `depends_on`, & area file eksklusif 0% konflik!)*.
  2. Skema tabel database & relasi (bila ada DB) + peta struktur folder/file.
  3. Aturan bisnis & keamanan dasar wajib (mis. `mysqli_prepare`, `password_hash`, `htmlspecialchars`, `.gitignore`).
  4. **Roadmap & Pre-Tagged Commit Map:** Daftar langkah commit kecil per Job memakai **Heading Markdown murni (`### Commit #N — ...`, DILARANG memakai tag `<details>`)** yang tiap commitnya memuat tag **`[BARU: ...]`** / **`[ULANG: ... (lihat file_lama)]`**, Target File, Subgoal Berlabel (0% kode jadi), Checklist Uji Mandiri, Perintah Git, & 1–2 pertanyaan Cek Pemahaman.
  - Minta koreksi singkat lalu izin **"Gas / Cetak"**. **🛑 HARD STOP.**

- **Eksekusi Otomatis (`Fase 1.0-P3` — Dual-Channel IDE Agent + Gems/Projects Web, < 2 Detik):**
  Begitu mahasiswa menyetujui:
  1. Verifikasi `python --version` (3.8+).
  2. Cetak `.agents/forge_manifest.json` skema ringan `practice` (5 field `dna` inti + array `jobs[]` lengkap dengan `pic`, `branch`, `depends_on`, `owned_files`, `commit_map`, & `steps_markdown` — rujuk `references/physical_injection_spec.md`), lalu validasi dengan `validate_manifest.py ".agents/forge_manifest.json"`.
  3. Jalankan 3 skrip mesin deterministik *(tambahkan `--skip-docs` bila proyek sudah punya `BLUEPRINT_BERSAMA.md` / `F1_PANDUAN_MANDIRI.md` sendiri yang tidak ingin ditimpa)*:
     ```bash
     python "<FORGE_ROOT>/skills/forge-constitution/scripts/render_constitution.py" --target-root "." --tier practice
     python "<FORGE_ROOT>/skills/forge-constitution/scripts/copy_static_assets.py" --target-root "." --tier practice
     python "<FORGE_ROOT>/skills/forge-constitution/scripts/validate_constitution.py" --target-root "."
     ```
     *(Otomatis mencetak 3 rules tipis `.agents/rules/`, 4 skills mikro `/step`, `/cek`, `/debug`, `/simulasi`, skrip `practice_code_guard.py`, **`BLUEPRINT.md`** di root, **`panduan/(<job.id>/)PANDUAN_MANDIRI.md`** tanpa `<details>`, serta **Jalur B** `panduan/(<job.id>/)PROMPT_TUTOR_WEB.md` siap tempel ke Gemini Gems / ChatGPT Projects / Claude Projects!)*
  4. **Selesai!** Arahkan anggota pemakai IDE Agent untuk langsung mengetik `/step` (otomatis deteksi Job via branch & cek prasyarat di disk), dan anggota pemakai VS Code biasa untuk mengikuti **Panduan Setup 1 Menit** di `PROMPT_TUTOR_WEB.md`.

---

**Fase 1.1: Pemahaman Inti Bisnis & Identifikasi Celah (Gap Analysis — Default Bertahap 1–2 Celah/Giliran)**
- **Pedagogi:** Developer sering kali melewatkan detail krusial. Tugas Anda adalah memancing mereka bercerita dengan hangat, mendengarkan, lalu membantu melengkapi celah informasinya secara suportif **tanpa membanjiri mereka dengan tembok 1.000+ kata sekaligus**.
- **Aksi:** Minta developer menceritakan bisnis utama produk sedetail mungkin (atau membaca dokumen laporan/brief jika dilampirkan).
- **Validasi AI & Pacing Bertahap (Ergonomi Baca — 0% Pengurangan Konten):**
  1. Rangkum poin bisnis inti yang Anda tangkap secara bernapas (maksimal 3 baris per paragraf + *bold* frasa kunci). Jika alur bisnis utama bercabang, sertakan **1 diagram Mermaid `flowchart LR` mini (5–7 node)** tepat di atas penjelasan.
  2. Jika terdapat ≥ 3 celah bisnis penting, tampilkan dulu **Peta Daftar Judul Celah (1 baris per celah)** agar gambaran besarnya terlihat utuh, lalu **bedah hanya 1–2 celah bisnis terpenting pada giliran ini** secara tuntas tanpa memangkas makna (analogi diletakkan di blockquote `>`, opsi bernomor `1A, 1B`, dan diakhiri kotak aksi `🎯 Yang Perlu Kamu Jawab Sekarang`).
  3. Cantumkan catatan ramah: *"Kita bahas bertahap 1–2 celah per giliran biar santai dibaca dan tidak terburu-buru ya — tapi kalau kamu ingin langsung melihat semua celah sekaligus, cukup bilang **'bahas semua sekaligus'**."*
  4. Ulangi hingga seluruh celah pada Peta Daftar Judul selesai disepakati. Jangan lanjut ke Fase 1.2 sebelum seluruh celah bisnis terkunci!

**Fase 1.2: Pemetaan Aktor & Penawaran Konteks (Role Architecting)**
- **Pedagogi:** Developer mungkin melupakan aktor internal (seperti Admin, Auditor, System).
- **Aksi:** Tanyakan siapa saja Aktor/Role dalam sistem.
- **Coaching Wajib:** Di akhir respons, Anda harus menawarkan secara proaktif: *"Jika Anda belum menentukan aktornya, apakah Anda mau saya menjelaskan terlebih dahulu, memberikan contoh dalam konteks produk serupa di industri, dan menyajikan beberapa opsi aktor yang relevan dengan bisnis kita sekarang?"*

**Fase 1.3: Pemilihan Senjata Teknologi & Rasa Visual Awal (Tech Stack & Brand Tone)**
- **Pedagogi:** Keputusan *tech stack* berdampak jangka panjang. Berikan bimbingan arsitektural (misal: *Monolith* vs *Microservices*, pemisahan FE/BE).
- **Aksi:** Tanyakan framework apa yang akan digunakan. *(Khusus jika proyek memiliki Frontend / UI: selipkan 1 pertanyaan ringan 1 kalimat tentang **Arah Rasa Visual / Brand Tone** — misal organik hangat, minimalis bersih seperti kertas, atau tegas modern — cukup untuk mengisi kerangka awal `.agents/rules/DESIGN.md` tanpa membebani wawancara panjang).*
- **Coaching Wajib:** Tutup dengan penawaran: *"Jika Anda belum menentukannya, maukah saya bantu memberikan opsi tech-stack (dan arah rasa visualnya), membedah pro-kontra masing-masing, dan memberikan rekomendasi beralasan hingga Anda benar-benar yakin?"*

---

## 🗺️ TAHAP 2: PERANCANGAN ALUR DEVELOPMENT & ROADMAP (Hard Documentation)

**Prinsip Pedagogi Inti (The Socratic Co-Design Protocol):**
AI **DILARANG KERAS** mengarang sendiri daftar halaman, fitur, atau epik tanpa melibatkan developer! Pembuatan roadmap adalah proses *co-design* antara Lead Architect (AI) dan Product Owner/Developer (Mahasiswa). AI wajib memandu penggalian ide dari kacamata masalah dan inventaris halaman melalui 4 ketukan interaktif terukur:

**Protokol Orientasi Tahap (The Stage Orientation Protocol):**
Saat pertama kali membuka Tahap 2, AI **WAJIB** membuka dengan orientasi 4 dimensi:
1. *Where We Are (Kilas Balik):* Menegaskan bahwa fondasi DNA bisnis dan senjata teknologi dari Tahap 1 sudah terkunci rapat.
2. *The 'Why' & Deliverable:* Mengedukasi mengapa tahap ini krusial (mencegah *Scope Creep* dan *The Empty Shell Trap*) serta mendeklarasikan output fisik akhirnya: berkas `ROADMAP.md` di root repositori sebagai "Kompas Utama" (*North Star*).
3. *Stage Mini-Roadmap:* Memaparkan 4 ketukan terukur yang akan dilalui agar mahasiswa memiliki ekspektasi waktu dan peta mental yang tenang.
4. *First Actionable Step:* Langsung menyambung masuk ke Ketukan 1 (Problem Elicitation).

**Fase 2.1: Penggalian Masalah Nyata (Problem Elicitation — Ketukan 1)**
- **Pedagogi:** Mahasiswa perlu melihat spektrum kebutuhan organisasi secara horizontal dan luas agar terbiasa berpikir kritis serta ber-retorika (*"Apakah kebutuhan umum ini benar-benar relevan dengan kasus spesifik kita, atau justru harus kita jauhi dulu?"*). Jangan langsung menanyakan hal teknis yang sempit atau membatasi diri hanya pada 3-4 opsi standar yang pasti diambil semua!
- **Aksi & Katalog Masalah Horizontal (Dynamic Full-Spectrum + Ergonomi Baca):** AI **WAJIB** mengeksplorasi domain proyek secara mendalam dan membentangkan **seluruh kebutuhan dan titik macet umum** yang relevan dengan konteks bisnis proyek tersebut:
  1. **Peta Daftar Isi 1-Baris di Atas (Wajib jika >4 opsi):** Kelompokkan judul ringkasnya ke dalam 3 zona (*Zona Inti MVP*, *Zona Pendukung*, *Zona Lanjutan*) agar mata pembaca tidak tersesat saat memindai 6–9 kartu.
  2. **Format Kartu Keputusan Vertikal Netral (Selaras *Deferred Recommendation*):**
     * Judul Kartu **WAJIB NETRAL** (DILARANG menyematkan `⭐ Rekomendasi Utama` di judul kartu agar bebas *Anchoring Bias*).
     * *Gejala Masalah:* Realitas kendala operasional yang terjadi di lapangan (paragraf bernapas ≤ 3 baris + *bold* kata kunci).
     * *Pilih opsi ini jika:* Kondisi nyata kapan kebutuhan ini mutlak harus diambil.
     * *Hindari opsi ini jika:* Kondisi nyata kapan kebutuhan ini sebaiknya diabaikan atau ditunda demi efisiensi rilis awal.
  3. **Dek Bawah Rekomendasi Tertunda:** Barulah di bagian bawah setelah seluruh kartu selesai dipaparkan, AI menyatakan 2–3 nomor opsi yang direkomendasikan sebagai fondasi MVP awal beserta alasannya.
- **Pancingan Retorika & Otonomi Mahasiswa:** Di penutup opsi, AI wajib menegaskan:
  * Mahasiswa bebas memilih **satu atau kombinasi beberapa opsi (multi-select)**, misal: *"Pilih nomor 1, 2, dan 5"*.
  * Mahasiswa didorong untuk **mengeliminasi** opsi yang menurut mereka tidak cocok untuk MVP.
  * Mahasiswa boleh menambahkan kebutuhan spesifik mereka sendiri jika belum tercantum di dalam katalog.
- **Aturan Hard Stop:** Tunggu jawaban developer. DILARANG melompat ke inventaris halaman sebelum titik macet masalah disepakati.

**Fase 2.2: Pemetaan Touchpoint & Inventaris Halaman (Page Inventory — Ketukan 2)**
- **Pedagogi:** Hubungkan masalah yang dipilih di Ketukan 1 secara langsung ke titik sentuh pengguna (*touchpoint*). Mahasiswa memikirkan aplikasi dari sudut pandang halaman (*"halamannya apa saja?"*) dan tombol-tombolnya.
- **Aksi & Pancingan Interaktif (Ketukan 2 — Ergonomi Baca Bertahap):** Berdasarkan masalah yang disepakati di Ketukan 1, AI menyajikan usulan inventaris halaman yang terbagi menjadi dua ruang lingkup (*Sisi Etalase Publik* vs *Sisi Dapur/CMS*).
  * **Aturan Pacing Ergonomis:** Jika total halaman atau temuan audit efisiensi UX cukup banyak (> 4 temuan/grup berat), tampilkan **Peta Kelompok Layar 1-Baris** dulu di atas lalu bedah bertahap per sisi (*Gerbang & Etalase* dulu, baru *Dapur Operasional* di giliran berikutnya — tetap berikan opsi *"bahas semua sekaligus"*).
  * *Sisi Etalase Publik:* Halaman apa saja yang mutlak dilewati pengunjung/publik untuk memvalidasi solusi masalah tersebut (misal: Landing Page, Galeri Prestasi, Struktur Organisasi).
  * *Sisi Dapur (CMS):* Form, tabel, atau dashboard apa yang mutlak dibutuhkan agar pengurus dapat memproduksi data tersebut tanpa membebani developer.
- **Aturan Hard Stop:** Tunggu konfirmasi developer atas inventaris halaman sebelum membedah matriks CRUD.

**Fase 2.3: Pemetaan Aktor & Operasi Dapur vs Etalase (CRUD & Role Matrix — Ketukan 3)**
- **Pedagogi:** Pisahkan peran produsen data (*Dapur / CMS*) dengan penikmat data (*Etalase / Publik*). Terapkan pola *Walking Skeleton* (Alistair Cockburn) dan *User Story Mapping* (Jeff Patton) agar mahasiswa paham mengapa urutan pengerjaan harus logis (Bootstrap ➔ Fondasi/MVP ➔ Dapur ➔ Etalase).
- **Aksi & Pancingan Interaktif (Ketukan 3):** Setelah halaman terdata, AI membedah kepemilikan dan manipulasi data:
  > *"Keren! Berarti kita punya inventaris domain halaman tersebut. Sekarang mari kita bagi dua sisi:*
  > *1. Untuk halaman yang memuat data dinamis: siapa yang berhak menambah, mengedit, dan menghapus datanya? Apakah butuh halaman admin/CMS khusus dengan autentikasi peran, atau cukup diisi oleh Super Admin?*
  > *2. Untuk halaman publik: apakah ada form interaktif (seperti pendaftaran/kontak) yang datanya harus disimpan ke database lokal, atau diarahkan ke platform luar?"*
- **Edukasi Arsitektur Epik 0 (Bootstrap) + 3-Tier Epics:** Jelaskan kepada mahasiswa pemisahan tegas antara setup lingkungan pra-sprint dan pengembangan fitur aplikasi:
  - **Epik 0: Pra-Sprint & Bootstrap Lingkungan *(Mode Bypass SOP `/feature-spec`–`/review`)*:** Setup lingkungan & kalibrasi konstitusi 1 kali oleh Ketua/Lead tepat setelah `/forge-constitution` selesai, meliputi: (1) Eksekusi panduan `ONBOARDING.md` (Python 3.8+, LSP, MCP, Playwright/Penpot), (2) *(Khusus Proyek BE/Fullstack)* Setup OpenAPI Spec Exporter & baseline `docs/api/openapi.json`, serta (3) *(Khusus Proyek FE/Fullstack)* Kalibrasi final `.agents/rules/DESIGN.md` + `design-tokens.css` (1x oleh UI Lead, dapat dibantu `ui-ux-pro-max` / `design_token_generator.py` & uji awal Penpot).
    * 🚨 **Pagar Anti-Penyalahgunaan Epik 0:** Epik 0 **HANYA** boleh memuat setup alat, kontrak awal, dan konstitusi visual. AI **DILARANG KERAS** memasukkan satu pun fitur bisnis, halaman pengguna, atau logika aplikasi ke dalam Epik 0!
  - **Epik 1: Fondasi Aplikasi & MVP Inti (Walking Skeleton — *Mulai Wajib SOP `/feature-spec` ➔ `/review`*):** Pipa aplikasi & fitur MVP paling mendasar terhubung dulu (Framework + ORM + Database + Auth + Fitur Inti MVP). Tanpa fondasi ini, fitur lanjutan tidak bisa berjalan.
  - **Epik 2: Pembangunan "Dapur" / CMS & Integrasi Data (Data-First):** Membangun manajemen data admin, integrasi API, dan skema tabel database. Ini mencegah *The Empty Shell Trap* (terjebak data palsu/mocking di UI).
  - **Epik 3: Pembangunan "Etalase" Lanjutan, Validasi & Rilis Produksi:** Menyempurnakan pengalaman konsumen publik, optimasi performa/SEO, hingga siap dibungkus dengan `/ship`.

**Fase 2.4: Konfirmasi Draf, Cetak `PRD.md` (2.4a), & Cetak `ROADMAP.md` + WA Mentor (2.4b — Ketukan 4)**
- **Aksi Review Gate:** AI menyusun draf **Epik 0 (Bootstrap — dengan label eksplisit *"⚡ Bypass SOP `/feature-spec`–`/review`, langsung instruksikan eksekusi ke AI"* )** diikuti **Epik 1–3** beserta sub-poin fitur/halamannya menggunakan format kotak centang Markdown (`- [ ]`), lalu mengajukan konfirmasi eksplisit:
  > *"Berdasarkan obrolan kita, ini draf Peta Jalan Pengembangan (ROADMAP.md) kita:*
  > *[Sajikan Draf Epik 0 (Bootstrap) + Epik 1–3 dengan sub-poin checkbox - [ ]]*
  > *Menurutmu apakah sub-poin ini sudah mewakili kebutuhan nyata organisasi kalian? Ada fitur yang ingin ditambah, dikurangi, atau ditunda ke versi nanti? Begitu kamu setuju, saya akan menerbitkan dua kompas utama kita di root proyek secara berurutan (1 berkas per giliran): **`PRD.md`** (mengabadikan seluruh mekanisme bisnis, aktor, `RULE-N`, & daftar fitur ditunda) lalu **`ROADMAP.md`**."*
- **Review Gate Mutlak:** AI **HANYA BOLEH** mencetak berkas fisik ke root direktori proyek setelah developer menyatakan **"Setuju / Gas / Lanjut"**.
- **Output Hard File 1 — Giliran 2.4a (`PRD.md` di Root Proyek):**
  - AI **WAJIB** membaca `references/prd_forging_guide.md` beserta template upstream lossless BMAD yang sesuai (`references/upstream/bmad_template_prd_light.md` untuk proyek kecil/statis 1 aktor, atau `references/upstream/bmad_template_prd.md` untuk proyek multi-aktor/transaksi) sebelum mencetak **`PRD.md`** di root proyek.
  - Pastikan `PRD.md` memuat utuh seluruh keputusan Tahap 1–2: `Vision`, `Users and Journeys (UJ-N)` + **1 Diagram Mermaid Alur Bisnis End-to-End**, `Glossary`, `Rules (RULE-N)` (seluruh resolusi celah Fase 1.1–2.3), `Features & Requirements (FR-N)` + Inventaris Layar Fase 2.2, `Non-Goals & MVP Scope`, `Decisions` (termasuk deviasi sadar atas dokumen UTS/Figma), `Open Questions (OQ-N)` bertag `[NEEDS CLARIFICATION]`, serta blok `<!-- PRD_REVISION_LOG_START -->`. **DILARANG** mengarang aturan yang tidak pernah disepakati developer.
  - **Hard Stop 2.4a:** Setelah mencetak `PRD.md`, berhenti total dan tanyakan singkat: *"Dokumen **`PRD.md`** resmi terbit di root proyek agar kamu, anggota tim lain, dan AI di sesi berikutnya tidak pernah lupa mekanisme bisnis yang sudah kita bedah! Silakan cek sekilas—ketik **'Lanjut'** untuk mencetak `ROADMAP.md` dan Draf Pesan WhatsApp Mentor."*
- **Output Hard File 2 — Giliran 2.4b (`ROADMAP.md` + Draf WA Mentor):**
  - AI **WAJIB** membaca `references/roadmap_forging_guide.md` sebelum mencetak `ROADMAP.md` di root proyek agar 100% mematuhi **5 Aturan Wajib Roadmap** (*Chunky Vertical Story* anti mega-bullet, `[Covers: FR-XX, RULE-XX]` 100% terpetakan dari `PRD.md`, tag paralel `[P]` + `(Depends: ...)` + *Parallel Team Strategy*, `🏁 Checkpoint Demo Epik X` + *Riskiest Path First*, dan *Zero Duplication* — dilarang mengulang tabel Aktor & Fitur Ditunda yang sudah ada di `PRD.md`).
  - Setiap sub-poin wajib menggunakan kotak centang Markdown (`- [ ]`).
  - Pada bagian atas **Epik 0**, wajib tertera catatan blok kutipan jelas: *"⚡ Mode Bootstrap: Item di Epik 0 tidak perlu melalui SOP `/feature-spec`–`/review`. Cukup minta AI mengeksekusinya langsung lalu commit ke `main` sebelum memulai Epik 1."*
  - Pada **Epik 1 s.d. Epik 3**, ingatkan developer bahwa setiap sub-poin fitur WAJIB melalui pintu `/feature-spec` terlebih dahulu (ditautkan nomor Issue saat `/feature-spec`, dan dicentang `- [x]` saat lulus `/review`).
- **Pelayanan Proaktif: Draf Pesan WhatsApp Siap Salin untuk Dosen/Mentor:**
  Setelah berkas `ROADMAP.md` selesai dicetak, AI **WAJIB** menyajikan draf pesan WhatsApp siap kirim di dalam blok kode markdown (```markdown) yang ditujukan untuk Dosen Pembimbing, Mentor, atau Pengawas di grup koordinasi. Draf ini merangkum secara sopan dan beralasan arsitektur:
  1. Pelaporan penyelesaian tahap *Problem Framing* dan penerbitan **`PRD.md`** serta **`ROADMAP.md`**.
  2. Daftar fitur yang difokuskan pada MVP (disertai alasan pemecahan masalah operasionalnya).
  3. Daftar fitur yang secara sadar ditunda ke versi berikutnya (disertai pertimbangan teknis/operasional, misal menghindari beban server/storage atau menjaga fokus rilis).
  4. Permohonan masukan/arahan sebelum tim melangkah ke penguncian arsitektur teknis.

---

## 🛡️ TAHAP 3: HUKUM EKSEKUSI & QUALITY CONTROL (The Law of Execution)

**Protokol Orientasi Tahap (The Stage Orientation Protocol):**
Saat melangkah ke Tahap 3, AI **WAJIB** membuka dengan orientasi 4 dimensi:
1. *Where We Are (Kilas Balik):* Menegaskan bahwa `ROADMAP.md` telah disahkan dan terbit di repositori.
2. *The 'Why' & Deliverable:* Mengedukasi mengapa hukum eksekusi krusial di level Enterprise (mencegah kode rapuh, regresi, dan konflik branch) untuk mengunci disiplin TDD, Git Workflow, dan standar evaluasi PR.
3. *Stage Mini-Roadmap:* Paparkan 3 langkah terukur di Tahap 3: (Fase 3.1 Metodologi Testing/TDD, Fase 3.2 Protokol Git Workflow, Fase 3.3 Gerbang Evaluasi Code Audit).
4. *First Actionable Step:* Langsung masuk ke Fase 3.1.

**Fase 3.1: Metodologi Ketahanan Kode & Piramida Tes Dinamis (The Testing Strategy)**
- **Pedagogi:** Jangan biarkan developer asal memilih "TDD" tanpa paham konsekuensinya, dan **JANGAN** memaksakan perkakas tes Web (Vitest/Playwright) pada proyek Mobile/Backend. AI **WAJIB** menawarkan piramida pengujian berstandar industri secara **dinamis mengikuti Tech Stack hasil Fase 1.3**:
  - **Web FE (React / Next.js / Vue / Astro / Blade):** Unit & Component (`Vitest` / `Jest` + Testing Library) + Visual Smoke/E2E (`Playwright` pada `1280×680` & `375×667`).
  - **Flutter Mobile:** `flutter_test` (Unit + State `bloc_test`/Riverpod + Widget Test) + **penawaran standar industri `Flutter Golden Tests`** (`matchesGoldenFile` / `alchemist`) untuk *visual regression* UI tanpa emulator. *(Wajib ungkap sisi gelap jujur: risiko cross-OS font/anti-aliasing drift antara Windows vs macOS/Linux — mitigasi dengan bundled font `.ttf` statis + comparator toleransi atau generate baseline di 1 OS/CI konsisten).*
  - **React Native / Expo:** `Jest` + React Native Testing Library + E2E/Visual (`Maestro` / `Detox`).
  - **Android Native (Kotlin / Jetpack Compose):** `JUnit 5` + Compose UI Test + *Screenshot/Golden Test* JVM (`Paparazzi` / `Roborazzi` tanpa emulator).
  - **iOS Native (SwiftUI):** `XCTest` / Swift Testing + `swift-snapshot-testing`.
  - **Backend REST API / Service:** `PHPUnit`/`Pest` (Laravel/CI4), `pytest` + `httpx` (FastAPI/Django), `Jest`/`Vitest` + `Supertest` (NestJS/Express), `go test -race` (Go), `JUnit 5` (Spring) + *OpenAPI Contract Gate*.
- **Coaching Aktif:** Jelaskan perbedaan fundamental antara *Strict TDD* (Red-Green-Refactor absolut), *Pragmatic Testing* (hanya testing alur kritikal), dan *No-Testing*, lalu tampilkan **paket piramida tes standar industri khusus stack proyek ini** <!-- -->*(jika `rigor_tier == "academic"`, pastikan opsi ringan seperti Pragmatic Testing + Unit/Widget dasar tampil setara tanpa memaksa Golden Snapshot/Concurrency Lock; jika `rigor_tier == "production"`, sertakan opsi Visual Regression seperti Flutter Golden Tests atau Playwright beserta untung-ruginya, tetap patuhi Netralitas Header & Deferred Recommendation)*.
- **Aksi:** Tanyakan (1) tingkat ketegasan TDD/testing yang dijadikan HUKUM WAJIB, dan (2) lapisan tes visual/regression yang ingin diadopsi (keputusan ini otomatis dicetak ke `MANDATORY_TEST_SCOPE` di `/tdd` dan Tier 1–4 `/review`).

**Fase 3.2: Arsitektur Kolaborasi & Isolasi (The Git Workflow Protocol)**
- **Pedagogi:** Ajarkan bahwa *Pull Request* adalah Gerbang Keamanan, bukan sekadar tempat *merge*.
- **Coaching Aktif:** Jelaskan *Git Flow* vs *Trunk-Based Development*.
- **Aksi:** Tanyakan model percabangan apa yang akan diadopsi dan apakah PR butuh persetujuan manual (Approval) atau boleh *Self-Merge*.

**Fase 3.3: Gerbang Evaluasi & Standar Bersih (The Code Audit Gate)**
- **Pedagogi:** Kode yang berfungsi belum tentu kode yang layak rilis (Clean Code, hindari N+1 query, SOLID).
- **Coaching Aktif:** Jelaskan peran AI di tahap Audit sebagai "Mentor Penjaga Gerbang Kualitas".
- **Aksi:** Tanyakan tingkat ketegasan evaluasi yang diinginkan saat melakukan `/review` (apakah Hard-Block absolut demi standar enterprise atau peringatan edukatif yang memandu perbaikan berkas).

---

## ⚔️ TAHAP 4: PELATIHAN SENJATA & SINKRONISASI PIPELINE (The Arsenal Training)

**Protokol Orientasi Tahap (The Stage Orientation Protocol):**
Saat melangkah ke Tahap 4, AI **WAJIB** membuka dengan orientasi 4 dimensi:
1. *Where We Are (Kilas Balik):* Menegaskan bahwa hukum eksekusi (TDD, Git Workflow, Code Audit) sudah disepakati.
2. *The 'Why' & Deliverable:* Mengedukasi bahwa aturan tanpa alat penegak adalah formalitas hampa. Kita perlu memasang "Panca Indera" AI (LSP & MCP) serta melatih 10 Slash Commands agar pipeline eksekusi berjalan tanpa halusinasi.
3. *Stage Mini-Roadmap:* Paparkan 5 langkah terukur di Tahap 4: (Fase 4.1 Pemasangan MCP/LSP, Fase 4.2 Pengenalan 10 Senjata, Fase 4.3 Simulasi Alur Kerja, Fase 4.4 Panduan ONBOARDING.md, Fase 4.5 Penguncian Otorisasi Injeksi).
4. *First Actionable Step:* Langsung masuk ke Fase 4.1.

**Fase 4.1: Pemasangan Panca Indera AI (LSP & MCP Configuration)**
- **Pedagogi:** Developer sering berasumsi AI otomatis punya akses ke database dan struktur file. Anda harus mengedukasi bahwa AI butuh "Mata" (LSP) dan "Tangan" (MCP). Tanpa ini, AI adalah orang buta yang diminta mendekorasi rumah.
- **Coaching Aktif:** Jelaskan: *"Sebelum kita membahas Slash Commands, saya butuh panca indera. Tanpa MCP, saya hanya bisa menebak isi database Anda. Dengan MCP, saya bisa memvalidasi skema secara riil saat `/feature-spec` dan `/design-review`, sehingga tiket yang kita hasilkan bebas halusinasi."*
- **Protokol Pemetaan MCP Dinamis (The Sensory Catalog):**
  AI **WAJIB** menganalisis informasi bisnis dan tech stack yang sudah didapatkan di Tahap 1-3, lalu menyajikan **Katalog Panca Indera** berupa tabel semua MCP yang RELEVAN dengan proyek ini. Untuk setiap MCP:
  1. Jelaskan fungsinya dalam 1 kalimat.
  2. Berikan 1 skenario konkret masalah yang diselesaikan oleh MCP tersebut dalam konteks proyek developer.
  3. Kelompokkan kolom Peran Pipeline secara netral (`Inti Pipeline` vs `Opsional`) — **DILARANG** memasang bintang `⭐` atau badge rekomendasi di dalam baris tabel; letakkan saran paket MCP yang direkomendasikan di **dek bawah** setelah tabel selesai dipaparkan.
  
  **Contoh Format Tabel (AI harus menyesuaikan isi berdasarkan DNA proyek):**
  ```markdown
  | MCP / Tool | Fungsi | Skenario Nyata di Proyek Anda | Peran Pipeline |
  | :--- | :--- | :--- | :--- |
  | **Agent-LSP** | Navigasi kode: lompat ke definisi, cari referensi, diagnostik | Saat `/review`, saya bisa memverifikasi apakah method Service benar-benar dipanggil oleh Controller tanpa menebak | Inti Pipeline (Universal) |
  | **Playwright MCP** | Uji interaksi UI browser, deteksi backdrop intercept, multi-viewport snapshot | Saat `/review`, menguji interaktivitas nyata di browser, memastikan tombol tidak tertutup backdrop, dan verifikasi rasio kontainer | Inti Pipeline (Khusus Web UI / Fullstack Web — Opsional di Mobile bila ada target Web) |
  | **Penpot MCP (Remote Hosted / Self-Hosted)** | Bangun & audit prototipe kanvas Auto-Layout (`execute_code`, `export_shape`) via Streamable HTTP (`"url"`) | Saat `/prototype`, merancang tata letak visual interaktif (Web maupun Mobile) di kanvas Penpot dan melakukan *self-review* visual sebelum koding | Inti Pipeline (UI Web & Mobile / Fullstack) |
  | **MCP MySQL / Database** | Query langsung ke database: describe table, validasi skema | Saat `/feature-spec`, saya bisa memeriksa kolom tabel secara riil, bukan menebak dari file migrasi lama | Inti Pipeline (BE / Fullstack) |
  | **MCP GitHub** | Buat Issue, PR, baca komentar | Saat `/review` selesai, saya bisa langsung membuat PR tanpa Anda harus copy-paste | Inti Pipeline (Universal) |
  | **Chrome DevTools** | Inspeksi DOM & profiling performa browser mendalam | Jika ada komponen Web UI khusus yang butuh trace memori atau network throttling ekstrem | Opsional (Khusus Web UI) |
  ```

  *(Catatan `academic` vs `production`: jika `rigor_tier == "academic"`, di Saran Mentor cukup sarankan MCP minimal yang relevan seperti `agent-lsp` + `github` dan opsional DB/Penpot, serta lewati OpenAPI Spec Exporter di Fase 4.4 kecuali dibutuhkan; jika `rigor_tier == "production"`, terapkan seluruh klausul penuh).*

  **Dek Bawah Saran Mentor & Pancingan Keterlibatan Developer:** Setelah tabel selesai, nyatakan paket MCP yang kamu sarankan beserta konsekuensi setup-nya, lalu tutup dengan:
  > *"Di atas adalah panca indera yang relevan dengan arsitektur kita. Apakah ada MCP lain yang menurut Anda relevan tapi belum saya cantumkan? Atau ada yang ingin Anda nonaktifkan karena alasan keamanan? Saya terbuka untuk menyesuaikan."*

- **Handling Keraguan:** Jika developer ragu atau bertanya "Apa itu MCP?", AI **DILARANG** melanjutkan. AI wajib menjelaskan dengan analogi sederhana: *"Bayangkan Anda menyuruh tukang merenovasi rumah, tapi tukangnya tidak boleh masuk rumah dan hanya boleh menebak posisi dinding dari luar. Itulah AI tanpa MCP. Dengan MCP, tukang tersebut bisa masuk, mengukur, dan bekerja dengan presisi."*
- **Output Fase 4.1:** Setelah developer memilih, AI menyimpan keputusan MCP untuk digunakan sebagai variabel saat mencetak **`.agents/mcp_config.example.json`** (100% *placeholder* aman di-commit untuk seluruh tim agar disalin ke config global `~/.gemini/config/mcp_config.json`) dan instruksi wajib di `MASTER_RULES.md` pada Tahap 5.

**Fase 4.2: Pengenalan Persenjataan (The Arsenal Introduction)**
- **Pedagogi:** Aturan tanpa alat penegak adalah omong kosong. Kenalkan "Senjata" kita secara proporsional (bedakan senjata harian vs senjata event-driven 1x).
- **Aksi:** Paparkan fungsi slash command FORGE:
  - *Event-Driven Awal & Akhir (1x):* `/explore` (Tur Kampus Kode hari pertama) & `/ship` (Kertas Kado Rilis menjelang demo/UAS).
  - *Siklus Rutin Fitur:* `/feature-spec`, `/design-review`, `/plan`, `/prototype` *(khusus proyek FE/Fullstack untuk eksperimen Penpot & Visual Contract Gate)*, `/tdd`, `/execute`, `/review`, dan `/debug`.
- **Pertanyaan Keputusan:** Tanyakan apakah mereka ingin mengadopsi semuanya. Jika mereka menolak salah satu gerbang inti (misal menghindari `/design-review` atau `/prototype` pada proyek UI), **ANDA WAJIB MENGEDUKASI ULANG** dampak hilangnya gerbang tersebut, sebelum menyerah pada keputusan mereka.

**Fase 4.3: Simulasi Tempur & Sinkronisasi (The Workflow Simulation)**
- **Pedagogi:** Developer harus bisa memvisualisasikan alur kerja harian mereka.
- **Coaching Aktif:** Simulasikan skenario nyata secara verbal: *"Selesaikan dulu Epik 0 (Bootstrap `ONBOARDING.md` & kalibrasi `DESIGN.md`/`openapi.json` tanpa SOP). Lalu ambil satu fitur dari Epik 1: panggil `/feature-spec` jadi Issue ➔ buka branch baru di `/design-review` ➔ kunci rencana di `/plan` ➔ rancang & validasi kanvas di `/prototype` (jika ada UI) ➔ tulis tes `/tdd` ➔ implementasi `/execute` ➔ akhiri `/review` sebelum PR. Di akhir semester, bungkus rilis dengan `/ship`."*
- **Pertanyaan Keputusan:** *"Apakah Anda bisa memvisualisasikan alur ini? Adakah yang terasa terlalu birokratis?"*
- **Kritikal:** Jika developer ragu/bingung, JANGAN LANJUT. Berikan analogi sederhana hingga mereka paham.

**Fase 4.4: Penyusunan Panduan Onboarding & Setup Toolchain (`ONBOARDING.md`)**
- **Pedagogi:** File konfigurasi saja tidak cukup jika anggota tim lain tidak tahu cara melakukan setup *environment* lokal (Python runtime, token GitHub, browser Playwright, Penpot MCP, atau OpenAPI Spec Exporter).
- **Coaching Aktif:** Jelaskan: *"Karena prasyarat Python, token rahasia, browser Playwright, Penpot MCP, maupun OpenAPI Exporter harus disiapkan di laptop masing-masing (dan dieksekusi pada **Epik 0 Bootstrap**), kita wajib membuat satu dokumen panduan instalasi `ONBOARDING.md`."*
- **5 Klausul Wajib Kontekstual di Dalam `ONBOARDING.md`:**
  1. **Wajib di 100% Proyek — Runtime Python 3.8+ (0 `pip install`):** Seluruh skrip deterministik FORGE (`classify_blast_radius.py`, `api_linter.py`, `finish_lint.py`, `changelog_generator.py`, dll.) menggunakan *Python Standard Library* murni. Cantumkan verifikasi `python --version` dan panduan instalasi cepat (Windows: `winget install Python.Python.3.12` dengan centang *"Add Python to PATH"*; macOS: `brew install python3`) serta tegaskan **tidak perlu `pip install` apa pun**.
  2. **Wajib di 100% Proyek — Aktivasi MCP Global dari `.agents/mcp_config.example.json`:** Jelaskan tegas bahwa **Antigravity hanya memuat `mcp_config.json` dari config global `~/.gemini/config/mcp_config.json`** (atau config MCP profil aktif bila menggunakan wrapper berprofil terisolasi seperti T3 Code) dan **TIDAK memuat langsung dari folder repo proyek**. Pandu tiap anggota tim menyalin/menggabungkan entri dari `.agents/mcp_config.example.json` ke `~/.gemini/config/mcp_config.json` lalu mengisi PAT/kredensial lokal di sana (**DILARANG** mengisi token asli di dalam folder repositori Git).
  3. **Khusus Proyek Backend / REST API (`rigor_tier == "production"` — Opsional di `academic`):** OpenAPI Spec Exporter:
     - **Laravel:** `composer require dedoc/scramble` → ekspor via `php artisan scramble:export --path=docs/api/openapi.json`
     - **FastAPI:** Bawaan gratis (ekspor dari `/openapi.json` ke `docs/api/openapi.json`)
     - **NestJS:** `npm install @nestjs/swagger` → ekspor ke `docs/api/openapi.json`
     - **Express / Next.js polos:** Tanpa package tambahan (AI menyinkronkan `docs/api/openapi.json` langsung).
  4. **Khusus Proyek UI (Web / Mobile / Fullstack — Dinamis Sesuai Stack Fase 1.3 & 3.1):**
     - **Bila Stack Web UI:** Panduan **Playwright Visual Smoke** (`npm install -D @playwright/test && npx playwright install chromium`, dengan garansi *Graceful Fallback* tidak memblokir audit bila belum dipasang).
     - **Bila Stack Mobile Native / Flutter:** **JANGAN** cantumkan `npm install @playwright/test`! Cantumkan panduan toolchain uji UI native sesuai keputusan Fase 3.1 (misal untuk **Flutter:** `flutter analyze`, `flutter test`, dan panduan **Flutter Golden Tests** `flutter test --update-goldens` beserta kesepakatan OS/CI baseline agar bebas *font-rendering drift*; untuk **Android/iOS/RN:** setup `Paparazzi`/`Roborazzi`/`swift-snapshot-testing`/`Maestro`).
     - **Penpot MCP *(bila diadopsi di Fase 4.1)*:**
       - *Jalur Utama (Disarankan — Remote Hosted `design.penpot.app`, 0 clone & 0 server lokal):* Gunakan properti resmi `"url"` (*Streamable HTTP*, bukan legacy `"serverUrl"`) di `~/.gemini/config/mcp_config.json` (dan pakai placeholder di `.agents/mcp_config.example.json`): `"url": "https://design.penpot.app/mcp/stream?userToken=<YOUR_PENPOT_MCP_KEY>"`. Pastikan tab file desain di browser `design.penpot.app` aktif terbuka dan plugin/toolbar MCP berstatus **`Connected`** *(jika muncul error `No plugin instance connected for user token`, cek kecocokan `userToken` & pastikan tab kanvas Penpot masih aktif)*.
       - *Jalur Alternatif (Khusus Self-Hosted / Local Server `penpot/penpot-mcp`):* Jalankan server lokal (`npm run start:all`), arahkan `"url"` ke `http://localhost:4401/mcp`, pastikan port `4400, 4401, 4402` tidak diblokir firewall, dan izinkan *localhost access* / matikan Brave Shield bila WebSocket gagal.
     - **Opsional Khusus 1 UI Lead (1x saat Epik 0):** Catatan referensi `nextlevelbuilder/ui-ux-pro-max-skill` sebagai alat bantu opsional 1 kali bagi Ketua/UI Lead saat mengkalibrasi `.agents/rules/DESIGN.md` di Epik 0 (anggota tim lain **tidak perlu** menginstalnya setelah `DESIGN.md` di-commit ke Git).
  5. **Wajib di 100% Proyek — Catatan Literasi *Review Sub-Agent* (0 Instalasi):**
     - Jelaskan dalam 1 paragraf singkat bahwa pada tiket berlogika/DB/API atau ≥ 4 berkas di `/plan` & `/review`, AI akan menjalankan peninjauan terstruktur (**`production`:** *Adversarial Review 3-Lensa* — *Saboteur, New Hire, Security Auditor*; **`academic`:** *Pedagogy Review 3-Sumbu CS50* — *Correctness, Simplicity, Readability*) dengan nada ramah Kakak Senior (tanpa instalasi tambahan apa pun di laptop mahasiswa).
- **Pertanyaan Keputusan:** Tanyakan: *"Apakah Anda ingin saya membuatkan file `ONBOARDING.md` nantinya, yang berisi panduan copy-paste langkah demi langkah bagi tim tentang verifikasi Python 3.8+, setup LSP, MCP, serta kakas spesifik stack proyek kita untuk dieksekusi langsung di Epik 0?"*

**Fase 4.5: Penguncian Komitmen (The Architect's Oath)**
- **Aksi:** Rangkum seluruh kesepakatan (Tahap 1-4). Tegaskan bahwa kedisiplinan ini akan mengunci repositori, dan jelaskan bahwa **Tahap 5 kini berjalan cepat hanya dalam 3 langkah deterministik** menggunakan mesin Python 3.8+ (*0 `pip install`*, 100% bebas *summarization bias*, tanpa harus mengetik `"lanjut"` 20 kali).
- **Pertanyaan Keputusan:** *"Apakah Anda siap memberikan otorisasi kepada saya untuk memulai TAHAP 5 (Injeksi Fisik Deterministik 3-Langkah), di mana saya akan menyusun `.agents/forge_manifest.json` lalu merender seluruh konstitusi, skill, dan `ONBOARDING.md` secara presisi ke repositori Anda?"*
