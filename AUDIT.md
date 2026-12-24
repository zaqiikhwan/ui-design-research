# Audit dashboard: `/better-interface`

Audit ini mengikuti format review dari skill `better-interface` (jakubkrehel/skills) dan memakai
aturan dari 7 skill domainnya. Dijalankan terhadap commit `1f704a0` (versi interaktif pertama, disimpan di `tools/index.before.html`).
Semua angka kontras **diukur dari warna yang benar-benar dirender**, bukan ditebak, memakai
`tools/audit.js` di Chromium headless lewat Playwright. Data mentah: `tools/audit-before.json`
dan `tools/audit-after.json`.

## Scope dan coverage

- **Scope:** seluruh `dashboard/index.html`, termasuk tab Summary, Assigned/Created/Subscribed,
  Activity, dropdown, search, toast, dan empty state. Diuji di 1280px, 640px (setara zoom 200%
  dari 1280), 320px, dan mode dark OS.
- **Stack:** satu file HTML + CSS + JavaScript biasa, tanpa framework. Token warna `oklch()`
  dua tingkat (primitive dan semantic). Tidak ada dokumen konvensi proyek
  (`CONTRIBUTING.md`, `AGENTS.md`, dokumen design system) pada saat audit.

| Domain | Bukti yang diperiksa | Hasil |
| --- | --- | --- |
| Accessibility | Tab walk 40 stop, accessible name semua kontrol, ukuran target, focus ring, landmark, live region | 6 temuan |
| Layout | Overflow di 320/640/1280, teks terpotong, urutan DOM vs visual, RTL toast | 2 temuan |
| Writing | Semua string statis dan string yang dibuat JS, empty state, toast | 3 temuan |
| Typography | Ukuran font terhitung, font yang dimuat, input di mobile | 2 temuan |
| Colors | 23 pasangan teks/latar unik terukur (WCAG 2) | Masuk temuan accessibility (pemilik aturan ambang) |
| UI | Radius bersarang, shadow vs border, hover gating, overscroll | Clear |
| Motion | Semua `transition`, gate reduced-motion, properti yang dianimasikan | 2 temuan |

## Temuan (sebelum perbaikan)

| Severity | Domain | Lokasi | Before | After | Why |
| --- | --- | --- | --- | --- | --- |
| HIGH | Accessibility | `index.html:153` `.search input` | `outline: none` tanpa pengganti; tab walk: `Search | outline=none` | Ring di `.search:focus-within` memakai token fokus, 2px | Kontrol yang bisa difokus keyboard tanpa indikator fokus (trigger, WCAG 2.4.7) |
| HIGH | Accessibility · Colors | `index.html:19,45` token `--color-text-secondary` (`neutral-500`, L 0.55) | Terukur **4.18:1** di nav terpilih (`.count` di `#e6eeff`), **4.38:1** di kartu trial dan segmented "Mentions", **4.18:1** label kartu stat di 320px | `neutral-500` jadi L 0.50, hue dan chroma tetap; ukur ulang semua pasangan | Teks 13–14px di bawah 4.5:1 (trigger, WCAG 1.4.3). Satu token, banyak lokasi, jadi satu perbaikan |
| HIGH | Accessibility · Colors | `index.html:276` `.avatar-lg` | Putih di `oklch(0.62 0.16 25)`: **3.95:1**, teks 18px weight 600 (bukan "large") | Latar L 0.55: terukur ulang ≥4.5:1 | Teks gagal kontras (trigger) |
| HIGH | Layout | `index.html:261` `.act-text p` | `nowrap` + `ellipsis` di 561–1280px; di 640px dua judul aktivitas terpotong, tanpa `title` atau cara melihat versi lengkap | Teks boleh turun 2 baris (`line-clamp: 2`) plus `title` berisi teks lengkap | Teks terpotong tanpa jalan ke nilai penuh (trigger) |
| HIGH | Motion | `index.html:355–361` `.toast` | `transition: opacity, transform` dengan `translateY(-4px)`, tidak di-gate | Gerakan hanya di `prefers-reduced-motion: no-preference`; di reduced motion hanya opacity | Gerakan yang mengabaikan reduced motion (trigger) |
| MEDIUM | Accessibility | `index.html:439` `.shell` | Tidak ada skip link. 30 tab stop (rail, topbar, sidebar) sebelum konten utama | Link "Skip to content" sebagai elemen fokus pertama, menuju `<main id="main">` | WCAG 2.4.1 Bypass Blocks (Level A) |
| MEDIUM | Accessibility | `index.html:710`, `:826` dropdown dan search | Fokus di `<ul role="listbox">` / input, tapi opsi aktif hanya ditandai class `.is-active`. Screen reader tidak tahu opsi mana yang aktif | `aria-activedescendant` menunjuk `id` opsi aktif; opsi diberi `id` unik | WCAG 4.1.2: state tidak terekspos ke teknologi bantu |
| MEDIUM | Accessibility | `index.html:813` `setTab` | Ganti tab mengganti isi tanpa memindah fokus atau mengumumkan apa pun | Fokus pindah ke heading view baru (`tabindex="-1"`), `document.title` diperbarui | Perubahan rute di sisi klien tidak terdengar (pola "Trap and restore focus") |
| MEDIUM | Typography | `index.html:153` input search 14px | Di iOS Safari, input <16px memicu zoom halaman | `font-size: 16px` di ≤560px | Aturan "Inputs at 16px on mobile" |
| MEDIUM | Writing | `index.html:786`, `:806` empty state | `No mentions yet` dan `No items with status “Done”` tanpa langkah selanjutnya | Jelaskan tempat ini apa, dan beri satu aksi: "Show all activity" / "Clear filter" | Empty state harus menunjuk ke depan; empty state hasil filter harus punya jalan keluar |
| MEDIUM | Writing | `index.html:775`, `:892` Mute dan Not now | Langsung bertindak, toast tanpa Undo | Toast dengan tombol **Undo** (toast berisi aksi tetap tampil sampai ditutup, aturan 2.2.1 di skill accessibility) | "Undo beats confirmation" |
| MEDIUM | Writing | `index.html:457–459` Export, Share, Invite | Toast "Exporting summary as CSV…", "Share link copied", "Invite sent…" padahal tidak ada yang terjadi | Export benar-benar mengunduh CSV, Share benar-benar menyalin URL. Invite jujur: "Invites aren’t available in this demo" | Copy yang menyesatkan pengguna |
| LOW | Writing | `index.html:739–740` | `` `${total} open items` ``, `` `${r.due} due today` `` | `Intl.PluralRules` ("1 open item") | "Build strings whole": plural dari aturan locale, bukan ditebak |
| LOW | Typography | `index.html:62` `--font-sans: "Inter"` | Inter dideklarasikan tapi tidak pernah dimuat. Font berbeda di tiap OS | Muat Inter (variable) dari rsms.me | "Load the faces the design uses" |
| LOW | Motion | `index.html:321` `.col > i` | `transition: height`, properti layout | Animasikan `transform: scaleY` pada lapisan bar terpisah, label tetap diam | "Transition only what changes": pakai transform/opacity |

Tidak dimasukkan sebagai temuan (dicek dan aman): hover sudah di-gate `@media (hover: hover)`,
tidak ada `transition: all`, semua kontrol punya accessible name, tidak ada overflow horizontal
di 320/640/1280px, menu dan hasil search punya `overscroll-behavior: contain`, radius segmented
(2px + 4px = 6px) konsisten, ring progres selalu disertai angka dan label (tidak hanya warna).

Target kecil ("View all" 73×20, "Not now" 57×21, "See plans" 21px tinggi) memenuhi
pengecualian spacing WCAG 2.5.8 karena tidak ada target lain dalam radius 24px, jadi dicatat
sebagai rekomendasi dan diperbesar dengan padding, bukan temuan.

## Status yang tidak ada di kode

Skill `state-machine` meminta daftar state dari cabang kode yang benar-benar ada. Dashboard ini
punya state `empty` (filter tanpa hasil) dan `typical`, tapi **tidak punya** `loading`, `error`,
atau `stale`, karena datanya statis. Ini dicatat sebagai *missing*, tidak dibuat-buat. Untuk
aplikasi sungguhan yang mengambil data dari API, ketiga state itu wajib dirancang.

## Verdict (sebelum)

`Block`: 5 temuan HIGH.

---

# Sesudah perbaikan

Semua 15 temuan di atas diperbaiki. Hasil ukur ulang dengan metode yang sama:

| Kondisi | Pasangan teks lulus | Gagal | Overflow horizontal | Teks terpotong tanpa jalan balik |
| --- | --- | --- | --- | --- |
| 1280px, sebelum | 20 | 3 | 0 | 0 |
| 640px, sebelum | 17 | 2 | 0 | 2 |
| 320px, sebelum | 17 | 2 | 0 | 1 |
| **1280px, sesudah** | **24** | **0** | 0 | 0 |
| **640px, sesudah** | **20** | **0** | 0 | 0 |
| **320px, sesudah** | **20** | **0** | 0 | 0 |
| **Dark, sesudah** | **26** | **0** | 0 | 0 |

Pasangan paling tipis sesudah perbaikan: inisial avatar "Y" 5.05:1, `.count` di nav terpilih
5.16:1 (sebelumnya 4.18), avatar Mira 5.26:1 (sebelumnya 3.95), tombol utama di dark 5.27:1.

Tab walk: 40 dari 40 stop punya ring `solid 2px` dari `--color-focus`. Input search sendiri
tetap `outline: none`, tapi ring-nya digambar oleh `.search:focus-within` di kotak luarnya
(terlihat di screenshot). Stop pertama sekarang "Skip to content".

## Perbaikan tambahan di luar audit

Bukan temuan dari audit, tapi dikerjakan karena masuk aturan skill:

- **Dark theme** (`better-colors`): nilai sendiri per token, chroma aksen diturunkan, semua
  pasangan diukur ulang (26/26 lulus). Satu mekanisme: `data-theme` di `<html>`, default dari
  preferensi OS, pilihan disimpan di `localStorage`. Transisi dimatikan selama ganti tema
  (`better-motion`).
- **Press scale 0.96** di tombol (`better-motion`).
- **Dialog detail item dan orang** memakai `<dialog>` native dengan `showModal()`, jadi fokus
  terkunci, Escape menutup, dan fokus kembali ke pemicu (`better-accessibility`).
- **Deep link** `#item-HLM-391` membuka dialog item.

## Bug yang ditemukan oleh tes, bukan oleh membaca kode

Ini bagian paling berguna dari prosesnya: semua bug di bawah lolos dari review kode dan baru
ketahuan saat dirender atau diklik.

| Ditemukan oleh | Bug | Perbaikan |
| --- | --- | --- |
| Tes interaksi | `.recap { display: flex }` mengalahkan atribut `hidden`, jadi "Not now" tidak menyembunyikan apa pun | Aturan global `[hidden] { display: none !important; }` |
| Tes interaksi | Deep link `#item-…` hanya jalan saat load pertama, tidak saat hash berubah | Listener `hashchange`; hash dihapus saat dialog ditutup |
| Mode forced-colors | Semua grafik (bar, progress, ring, legenda) hilang, karena mode itu menghapus `background` | `forced-color-adjust: none` khusus grafik, warna sistem `Highlight`/`Canvas`, dan pola arsir untuk "Planned" supaya tidak bergantung warna |
| Break harness | Nama 11 huruf ("Maximiliane") menabrak label kolom sebelahnya di grafik | `min-width: 0` + ellipsis + `title` |
| Break harness | Angka 4 digit ("4,565") keluar dari lingkaran 32px | Notasi ringkas `Intl` ("4.6K"), angka penuh di `title` dan teks screen reader |
| Audit kontras v1 | Script audit awal hanya membaca latar dari elemen induk, jadi label persen di atas bar dilaporkan 1.11:1 (salah) | Latar dihitung dari semua lapisan di titik teks (`elementsFromPoint`), lalu audit "sebelum" diukur ulang dengan metode baru |

## Break harness

`dashboard/harness.html` menampilkan dashboard asli di iframe dengan 4 skenario data lewat
`?__data=` (skill `break`). Dilihat sekali di 390px dan 1280px:

| Skenario | Yang terlihat | Pemilik |
| --- | --- | --- |
| `long`: nama 37 huruf, judul 110 huruf, string 85 huruf tanpa spasi | Judul aktivitas turun 2 baris lalu dipotong, `title` berisi teks lengkap. Nama di grafik dipotong dengan ellipsis. Tidak ada overflow. **Panel profil Mira tidak ikut berubah** karena HTML-nya statis, bukan dari data | `better-layout` (sudah diperbaiki), panel: dicatat |
| `de`: string sepanjang bahasa Jerman | Label dropdown ("Letzte 7 Tage") melebar dengan rapi, tidak ada yang terpotong | Clear |
| `huge`: angka 5–6 digit | Kartu stat muat ("18,510"). Ring workload memakai "4.6K" | `better-typography` (sudah diperbaiki) |
| `empty`: tanpa item dan aktivitas | Empty state aktivitas dan daftar muncul dengan penjelasan dan aksi. **Kartu stat tetap 12/15/20 dan recap tetap "7 items"**, karena angkanya diambil dari data periode, bukan dihitung dari item | Dicatat: angka ringkasan tidak konsisten dengan data |

## Verifikasi (sesudah)

Lulus:
- `tools/audit.js` di 1280, 640, 320px dan dark: 0 pasangan gagal, 0 overflow, 0 error JS.
- Tab walk 40 stop: semua punya ring fokus yang terlihat.
- `tools/make_interactions.py`: **23/23 PASS**, 0 error JS (`tools/interactions-result.json`).
- `tools/make_scenarios.py`: 8 render (4 skenario × 2 lebar), tidak ada teks yang keluar dari
  kotaknya. Satu-satunya elemen "melewati viewport" adalah tab terakhir di strip tab yang memang
  bisa digeser, dengan efek pudar sebagai petunjuk.
- Mode forced-colors dan reduced-motion diemulasikan lewat Playwright.

Not verified:
- Screen reader sungguhan (NVDA/VoiceOver). Hanya dicek dari atribut ARIA.
- iOS Safari sungguhan untuk zoom input; dicek dari ukuran font terhitung.
- Zoom 200% diperkirakan dengan viewport 640px, bukan zoom browser.
- Font Inter dari rsms.me diblokir saat tes otomatis supaya hasil stabil, jadi angka kontras
  diukur dengan font fallback. Warna tidak bergantung pada font, tapi lebar teks bisa sedikit beda.

## Verdict (sesudah)

`Approve`: tidak ada temuan HIGH tersisa. Semua domain diperiksa. Catatan terbuka: panel
profil dan angka ringkasan masih statis (lihat Break harness), dan state `loading`/`error`
belum ada karena datanya bukan dari API.
