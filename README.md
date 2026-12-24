# UI Design Research

Riset singkat tentang cara membuat UI dengan bantuan AI, berawal dari sebuah postingan Threads,
plus contoh dashboard yang dibangun dengan aturan desain dari agent skills.

**Preview dashboard:** https://zaqiikhwan.github.io/ui-design-research/dashboard/

| Desktop | Mobile |
| --- | --- |
| ![Desktop](screenshots/dashboard-desktop.png) | ![Mobile](screenshots/dashboard-mobile.png) |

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

Rangkuman aturan dari empat skill (layout, typography, colors, UI polish):
[RANGKUMAN-SKILLS.md](RANGKUMAN-SKILLS.md).

## Kaitannya dengan skill software engineer

- **Membuat UI makin murah.** Dashboard seperti ini bisa jadi dari satu prompt, jadi kemampuan
  menyusun UI dari nol tidak lagi jadi pembeda.
- **Nilainya pindah ke penilaian.** Yang dicari adalah orang yang bisa menjelaskan kenapa hasil AI
  bagus atau jelek: hierarki tipografi, kontras, spacing, accessibility.
- **Design system untuk agent.** Design system sekarang juga harus bisa dibaca AI
  (lihat `/setup-design-system`).
- **Workflow berbasis agent.** Menulis skill sendiri, menyambungkan MCP, dan me-review hasil agent.
- **Paham lisensi.** Contohnya Prism yang GPL-3.0.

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
- New work item menambah item baru ke daftar dan aktivitas. Tombol lain menampilkan toast.
- Semua dropdown bisa dipakai dengan keyboard (panah, Enter, Escape).

Bug yang ditemukan saat render pertama dan sudah diperbaiki: avatar tertutup cover, glyph logo dan
⌘ tidak ada di font, panel kanan terlalu sempit, search dan tab terpotong di mobile.

Cara menjalankan: buka `dashboard/index.html` langsung di browser.

## Struktur

```
README.md
RANGKUMAN-SKILLS.md      rangkuman aturan desain (parafrase)
dashboard/index.html     contoh dashboard
screenshots/             hasil render desktop dan mobile
sumber/                  SKILL.md asli dari jakubkrehel/skills + LICENSE (MIT)
```
