# Riset lanjutan: UI dengan AI, dan skill yang tetap dibutuhkan

Dokumen ini melanjutkan `README.md`. Isinya ada tiga: ekosistem tool dan standar yang muncul di
sekitar "AI bikin UI", apa yang ditemukan saat dashboard hasil AI benar-benar diaudit, dan
rencana belajar yang bisa langsung dipakai.

Isi dari sumber luar diparafrasekan, bukan dikutip langsung. Tanggal mengikuti tanggal terbit
artikel sumbernya.

## 1. Standar yang muncul: instruksi untuk agent ditulis sebagai file

Ada dua format yang sekarang paling sering dipakai untuk "mengajari" coding agent soal UI.

### Agent Skills (`SKILL.md`)

- Formatnya: satu folder berisi `SKILL.md` dengan frontmatter YAML (`name` dan `description`
  wajib), lalu instruksi dalam Markdown. Folder boleh berisi `scripts/`, `references/`, dan
  `assets/` ([spesifikasi](https://agentskills.io/specification)).
- Agent memuat skill bertahap: hanya nama dan deskripsi (~100 token) saat mulai, isi penuh saat
  skill dipakai, file tambahan hanya kalau perlu. Spesifikasinya menyarankan `SKILL.md` di bawah
  500 baris ([agentskills.io](https://agentskills.io/specification)).
- Dirilis Anthropic sebagai standar terbuka pada Desember 2025, dan sekarang dibaca oleh puluhan
  tool, termasuk Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, dan Kiro
  ([AgentsCamp](https://agentscamp.com/guides/skills/agent-skills-open-standard),
  [devtoollab](https://devtoollab.com/blog/agent-skills-open-standard-guide)).
- Skill interfaces.dev yang dipakai di repo ini adalah contoh nyatanya: 17 folder, total ±2.000
  baris aturan, plus file referensi per topik.

### DESIGN.md (Google Stitch)

- Satu file Markdown di root proyek yang berisi token (warna, tipografi, spacing, radius) dan
  penjelasan alasan di balik nilainya, supaya agent menghasilkan UI yang konsisten
  ([Better Stack](https://betterstack.com/community/guides/ai/design-md-ai/)).
- Diperkenalkan di Google Stitch, dan draft spesifikasinya dibuka sebagai open source pada
  21 April 2026 ([uithings](https://uithings.com/design-md),
  [Vincent Ngo](https://vincentngo.github.io/en/blog/google-open-sources-design-md/)).

**Bedanya:** DESIGN.md menjawab "seperti apa tampilannya" (token dan gaya). SKILL.md bisa
menjawab itu juga, plus "bagaimana cara kerjanya" (komponen mana yang dipakai, langkah verifikasi,
aturan yang sering dilanggar). Di repo ini saya pakai SKILL.md:
[`skills/helium-dashboard-ui/SKILL.md`](skills/helium-dashboard-ui/SKILL.md).

### Design system "agent-first"

- Seorang designer menceritakan audit design system di perusahaannya: dari ±200 file, ditemukan
  62 warna dan gaya font yang aktif dipakai, dan hanya sekitar 20% yang cocok dengan design system
  resminya. Satu warna abu-abu punya tiga nama token berbeda, dan penomoran abu-abu di Figma
  berlawanan arah dengan di kode ([Mikibin Design](https://mikibindesign.substack.com/p/retrofitting-an-agent-first-design)).
- Pelajarannya: agent mengikuti apa yang tertulis di kode. Kalau nama token di kode
  membingungkan, agent akan salah dengan percaya diri. Karena itu token harus dinamai sesuai
  peran (`--color-text-secondary`), bukan warna (`--gray-15`). Ini sama dengan aturan dua
  tingkat token di skill `better-colors`.
- Lowongan kerja sudah mulai menyebut istilah ini. Contohnya, posisi Head of Product Design di
  Altana diminta membangun design system yang "agent-first"
  ([Built In](https://builtin.com/job/head-product-design/9563200)).

## 2. Peta tool AI untuk UI

Ringkasan dari beberapa perbandingan yang terbit tahun 2026. Tool di bidang ini cepat berubah,
jadi cek ulang sebelum memilih.

| Tool | Cocok untuk | Catatan |
| --- | --- | --- |
| Google Stitch | Eksplorasi banyak arah visual, gratis | Asal format DESIGN.md |
| Figma Make | Prototipe berkode bagi tim yang sudah di Figma | Tinggal di tempat designer bekerja |
| Claude Design | Prototipe yang terikat ke design system berkode | |
| v0 (Vercel) | Komponen React / aplikasi Next.js | |
| Lovable | Web app lengkap dengan backend bawaan | Punya MCP server first-party |
| Bolt | Prototipe cepat | |
| Wonder | Canvas desain yang terhubung 1:1 ke React + Tailwind, bisa diserahkan ke coding agent lewat MCP | Tool yang dipakai Faiz di postingan Threads |

Sumber: [Mowgli](https://mowgli.ai/blog/figma-make-vs-stitch-vs-claude-design-vs-v0-vs-lovable),
[MCP.Directory](https://mcp.directory/blog/claude-design-vs-stitch-vs-v0-vs-lovable-vs-figma-make-2026),
[NxCode](https://www.nxcode.io/resources/news/vibe-design-tools-compared-stitch-v0-lovable-2026),
[aiwizard](https://www.aiwizard.ai/wonder).

Satu pengujian yang memberi prompt sama ke 8 generator UI menyimpulkan bahwa draf pertama
sekarang sama-sama bagus. Bedanya baru terasa setelah itu: iterasi, konsistensi design system
di banyak layar, dan apakah hasilnya bisa diedit
([Superdesign](https://superdesign.dev/blog/i-tested-8-ai-ui-generators)). Audit di bawah
menunjukkan hal yang sama.

## 3. Apa yang terlewat dari UI hasil AI: angka dari repo ini

Dashboard di repo ini dibuat dengan pola yang sama seperti postingan Faiz: AI membuat UI dari
gambar referensi. Hasil pertamanya terlihat rapi di screenshot. Lalu diaudit dengan aturan
`better-interface` ([AUDIT.md](AUDIT.md)):

- **15 temuan, 5 di antaranya HIGH**, padahal semua sudah lolos "terlihat bagus".
- **3 pasangan kontras gagal WCAG** (4.18:1, 4.38:1, 3.95:1 dari minimum 4.5:1). Selisihnya
  tidak terlihat mata, tapi pengukuran menangkapnya. Perbaikannya cukup satu token
  (`neutral-500` dari L 0.55 ke 0.50).
- **Input search tanpa indikator fokus**, sehingga pengguna keyboard tidak tahu di mana posisinya.
- **6 bug baru ketemu saat dirender atau diklik**, bukan saat membaca kode. Contohnya: atribut
  `hidden` kalah oleh CSS, grafik hilang total di mode high-contrast Windows, dan angka 4 digit
  keluar dari lingkarannya.
- **State `loading` dan `error` tidak ada sama sekali.** AI membuat tampilan saat semuanya
  berjalan lancar, dan tidak membuat tampilan saat ada yang gagal.

Kesimpulannya: membuat tampilan sekarang murah, tapi memastikan tampilan itu benar tetap butuh
orang yang tahu apa yang harus dicek dan bisa mengotomatiskan pengecekannya.

## 4. Peran yang naik: design engineer

- Lowongan di Anthropic, Vercel, Cursor, Linear, dan sejenisnya sekarang meminta designer membuat
  prototipe langsung dalam kode (HTML, CSS, JS) dan terbiasa memakai coding agent
  ([AI Goodies](https://aigoodies.substack.com/p/design-job-requirements-2026)).
- Survei musim semi 2026 menyebut sekitar 44% designer sudah menghabiskan lebih dari separuh
  waktunya mengerjakan kode buatan AI
  ([Metaintro](https://www.metaintro.com/blog/are-designers-the-new-software-engineers-ai-coding-era-2026)).
- Definisi yang paling praktis: design engineer mengubah keputusan antarmuka menjadi software yang
  jalan. Caranya bisa dengan menjelaskan perilaku ke AI, memeriksa hasilnya, mengedit kode, dan
  mengujinya. Yang dinilai adalah antarmuka yang berfungsi, bukan menulis setiap baris sendiri
  ([UX News](https://ux-news.com/what-design-engineers-actually-do/)).

Untuk software engineer, arahnya sama dari sisi sebaliknya: engineer yang paham aturan UI
(kontras, fokus, layout yang tahan teks panjang, motion) menjadi orang yang bisa me-review
keluaran AI, bukan sekadar menerimanya.

## 5. Rencana belajar 8 minggu (untuk mahasiswa / SE junior)

Setiap minggu menghasilkan sesuatu yang bisa ditaruh di GitHub.

| Minggu | Fokus | Hasil |
| --- | --- | --- |
| 1 | HTML semantik + accessibility dasar. Baca `better-accessibility` | Satu halaman yang bisa dipakai penuh dengan keyboard, dengan skip link dan landmark |
| 2 | Warna dan kontras. Baca `better-colors`, pelajari OKLCH | Token dua tingkat (primitive + semantic), light dan dark, semua pasangan diukur |
| 3 | Tipografi dan layout. Baca `better-typography`, `better-layout` | Type scale berperan, layout yang lulus di 320px dan dengan teks Jerman |
| 4 | Komponen interaktif yang benar: dropdown/listbox, combobox, dialog, toast | Komponen dengan pola ARIA APG, diuji dengan keyboard |
| 5 | Motion. Baca `better-motion` | Animasi dengan reduced-motion, press scale, enter/exit yang tepat |
| 6 | Testing UI otomatis dengan Playwright | Tes interaksi + audit kontras seperti `tools/` di repo ini, jalan di CI |
| 7 | Bekerja dengan agent: pasang `jakubkrehel/skills`, minta agent membuat layar, lalu audit dengan `/better-interface` | Laporan before/after seperti `AUDIT.md` |
| 8 | Tulis skill sendiri untuk design system proyekmu (format agentskills.io) | `SKILL.md` yang dipakai agent di proyek nyata |

Urutannya sengaja dimulai dari dasar, bukan dari tool AI: kalau tidak paham aturannya, laporan
audit dari agent pun sulit dinilai benar atau salahnya.
