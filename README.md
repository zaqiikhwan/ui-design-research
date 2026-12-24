# UI Design Research

Riset singkat tentang cara membuat UI dengan bantuan AI, berawal dari sebuah postingan Threads,
plus contoh dashboard yang dibangun dengan aturan desain dari agent skills.

**Preview dashboard:** https://zaqiikhwan.github.io/ui-design-research/dashboard/
· **Break harness:** https://zaqiikhwan.github.io/ui-design-research/dashboard/harness.html

| Light | Dark | Mobile |
| --- | --- | --- |
| ![Desktop](screenshots/dashboard-desktop.png) | ![Dark](screenshots/dashboard-dark.png) | ![Mobile](screenshots/dashboard-mobile.png) |

## Isi repo

| File | Isi |
| --- | --- |
| [RISET.md](RISET.md) | Riset lanjutan: standar SKILL.md dan DESIGN.md, design system "agent-first", peta tool AI untuk UI, peran design engineer, rencana belajar 8 minggu |
| [AUDIT.md](AUDIT.md) | Audit dashboard dengan format `/better-interface`: 15 temuan (5 HIGH), kontras terukur sebelum/sesudah, bug yang hanya ketemu lewat tes |
| [RANGKUMAN-SKILLS.md](RANGKUMAN-SKILLS.md) | Rangkuman aturan dari skill interfaces.dev (layout, tipografi, warna, UI, accessibility, motion, writing, workflow) |
| [skills/helium-dashboard-ui/SKILL.md](skills/helium-dashboard-ui/SKILL.md) | Skill design system untuk dashboard ini (format agentskills.io), supaya agent berikutnya mengikuti token dan komponen yang sama |
| [dashboard/](dashboard/) | `index.html` (dashboard) dan `harness.html` (skenario data terburuk) |
| [tools/](tools/) | Script audit kontras, tes interaksi, dan skenario untuk Playwright |

## Konteks

[Faiz Intifada (@faizintifada)](https://www.threads.com/@faizintifada/post/DhVCMm2lARI) membuka
landing page browser Helium, menemukan design system-nya, lalu membuat dashboard dengan gaya itu
lewat satu prompt di Wonder. Riset ini menelusuri bahan-bahannya.

### Helium Prism
- Komponen UI Svelte milik browser Helium (tipografi, tombol, input, loading state, ikon, shimmer).
- Demo: https://prism.helium.computer · Kode: https://github.com/imputnet/helium-prism
- Lisensi **GPL-3.0**. Kalau kodenya dipakai di aplikasi yang didistribusikan, aplikasi itu juga
  harus GPL. Pembuatnya menyebut library ini tidak dirancang untuk dipakai di luar Helium.

### Wonder
- Tool desain AI di https://wonder.so. Prompt menghasilkan layar UI di canvas yang terhubung 1:1
  ke kode React + Tailwind.
- Punya MCP server dan plugin untuk Cursor, Claude Code, dan Codex
  ([aquila-lab/wonder-plugins](https://github.com/aquila-lab/wonder-plugins)).

### interfaces.dev/skills
- 19 agent skills buatan Jakub Krehel untuk coding agent (Claude Code, Codex, Gemini, Grok).
- Pasang: `npx skills add jakubkrehel/skills`
- Sumber: https://interfaces.dev/skills · https://github.com/jakubkrehel/skills (MIT)
- Kelompok: dasar desain (`better-*`), membangun UI (`build-design`, `variant`, `state-machine`,
  `break`, `explain-interface`), design system, review (`interface-review`, `viewport-audit`),
  dan workflow (`upskill`, `afk`).

Rangkuman aturannya: [RANGKUMAN-SKILLS.md](RANGKUMAN-SKILLS.md).

## Kaitannya dengan skill software engineer

- **Membuat UI makin murah.** Dashboard seperti ini bisa jadi dari satu prompt, jadi kemampuan
  menyusun UI dari nol tidak lagi jadi pembeda.
- **Nilainya pindah ke penilaian.** Yang dicari adalah orang yang bisa menjelaskan kenapa hasil AI
  bagus atau jelek: hierarki tipografi, kontras, spacing, accessibility.
- **Design system untuk agent.** Design system sekarang juga harus bisa dibaca AI
  (lihat `/setup-design-system`).
- **Workflow berbasis agent.** Menulis skill sendiri, menyambungkan MCP, dan me-review hasil agent.
- **Paham lisensi.** Contohnya Prism yang GPL-3.0.

Buktinya dari repo ini ada di [AUDIT.md](AUDIT.md): dashboard yang terlihat rapi ternyata punya
5 masalah HIGH, dan 6 bug baru ketemu saat dirender atau diklik. Pembahasan lengkapnya di [RISET.md](RISET.md).

## Dashboard

`dashboard/index.html` adalah satu file HTML + CSS tanpa framework yang meniru gaya dashboard
hasil Faiz. Kode Helium Prism tidak dipakai, hanya gayanya yang ditiru. Data di dalamnya hanya contoh.

Aturan yang diterapkan, antara lain:
- Token warna `oklch()` dua tingkat (primitive dan semantic). Komponen hanya memakai semantic.
- Satu tombol berwarna solid per tampilan.
- Type scale dengan line-height per peran, `tabular-nums` di semua angka.
- Shadow untuk elevasi, `border: 1px solid transparent` untuk forced-colors mode.
- Ikon SVG `currentColor` dengan stroke 1.5px. Hover dibungkus `@media (hover: hover)`.
- Logical properties (`inline-start`/`end`), `min-width: 0` dan `flex-shrink: 0` di tempat yang tepat.
- Tanpa scroll horizontal di 320, 390, 768, 1024, dan 1280px.

Interaksi dengan data dummy (JavaScript biasa, tanpa library):
- Dropdown periode (7/14/30 hari, kuartal) mengubah kartu Overview dan Workload.
- Dropdown proyek (Browser Core, Mobile, Website) mengubah grafik Team performance dengan animasi.
- Dropdown sprint (22, 21, 20) mengubah Sprint capacity.
- Filter All/Mentions/Comments dan tombol View all di Recent activity, plus menu ⋯ per baris.
- Tab Assigned/Created/Subscribed menampilkan daftar 16 work item dengan filter status; tab Activity menampilkan semua aktivitas.
- Search (Ctrl/⌘ K) mencari work item dan orang, dengan navigasi panah dan Enter.
- Search memilih item atau orang dan membuka dialog detail. Dialog item punya "Mark as done" dengan Undo.
- New work item menambah item baru ke daftar dan aktivitas, dengan aksi "Open" di toast.
- Export mengunduh CSV sungguhan. Share menyalin link. Mute dan "Not now" punya Undo.
- Tombol gelap/terang di rail kiri (default mengikuti OS, pilihan disimpan).
- Link `#item-HLM-391` langsung membuka dialog item itu.
- Semua kontrol bisa dipakai dengan keyboard. Ada skip link, dan fokus pindah saat ganti tab.
- Menu dan tombol yang tidak dibuat untuk demo ini bilang terus terang bahwa fiturnya tidak ada.

Hasil audit sesudah perbaikan: semua pasangan teks lulus WCAG AA di 1280, 640, 320px dan dark;
23/23 tes interaksi lulus; tidak ada overflow di 4 skenario data terburuk. Detail di [AUDIT.md](AUDIT.md).

Cara menjalankan: buka `dashboard/index.html` langsung di browser.

## Struktur

```
README.md
RISET.md                 riset lanjutan dan rencana belajar
AUDIT.md                 audit /better-interface, sebelum dan sesudah
RANGKUMAN-SKILLS.md      rangkuman aturan desain (parafrase)
skills/                  skill design system untuk dashboard ini
dashboard/index.html     contoh dashboard
dashboard/harness.html   skenario data terburuk (skill break)
tools/                   audit kontras, tes interaksi, skenario (Playwright)
screenshots/             hasil render
sumber/                  SKILL.md asli dari jakubkrehel/skills + LICENSE (MIT)
```
