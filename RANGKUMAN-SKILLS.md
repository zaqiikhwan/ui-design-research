# Rangkuman aturan desain dari jakubkrehel/skills

Sumber: https://github.com/jakubkrehel/skills (lisensi MIT). Isi di bawah adalah parafrase
dari SKILL.md di repo itu. Empat file aslinya (layout, typography, colors, UI) ada di folder
`sumber/`. Bagian 5–8 merangkum skill accessibility, motion, writing, dan skill workflow.

Prinsip umum keempat skill: **pakai token dan konvensi proyek dulu**. Angka-angka di bawah
hanya titik awal kalau proyek belum punya sistem sendiri. Sebuah temuan harus berupa
kegagalan yang bisa ditunjukkan (teks terpotong, overlap, kontras gagal), bukan sekadar
"beda selera".

---

## 1. Layout (`better-layout`)

| Aturan | Isi singkat |
| --- | --- |
| Kelompokkan pakai jarak | Urutan prioritas: jarak, lalu latar belakang, garis pemisah paling akhir. Jarak antar-grup minimal 2× jarak di dalam grup (8px di dalam → ≥16px antar-grup). |
| Kontrol beda dari konten | Elemen yang bisa diklik harus punya latar, border, garis bawah, atau posisi khusus (toolbar). |
| Rata ke tepi yang sama | Pilih sedikit garis tepi, taruh semua elemen di situ. Satu langkah spacing per level nesting (default 16px). |
| Logical properties | Pakai `margin-inline-start`, `padding-inline-end`, `text-align: start` supaya layout aman di-mirror untuk bahasa RTL. |
| Urut berdasarkan kepentingan | Yang penting di atas dan di tepi awal. Dalam satu baris: identitas di depan, metadata dan aksi di belakang. Urutan visual = urutan DOM. |
| Satu aksi utama per tampilan | Lebih dari 3 aksi sekunder → masukkan ke menu. |
| Beri petunjuk konten tersembunyi | Item berikutnya "mengintip" 16–32px di tepi scroll, atau ada tombol expand. Teks terpotong harus bisa dibaca lengkap. |
| Jarak antar-kontrol | 12px antar-tombol yang punya border/fill. 24px antar-tombol teks/ikon tanpa border. |
| Breakpoint dari konten | Bukan dari ukuran device. Pertahankan layout lebar sampai benar-benar tidak muat. Untuk komponen, pakai container query. |
| Tentukan anak yang menyusut | `flex-shrink: 0` di ikon/avatar (supaya lingkaran tidak gepeng). `min-width: 0` di anak yang berisi teks, `minmax(0, 1fr)` di grid. |
| Siap untuk teks panjang | Jangan pakai `width`/`height` tetap di kotak berisi teks. Uji dengan teks Jerman. |

Bug umum yang dicek: `100vw` (bikin scroll horizontal), `100vh` di mobile (pakai `100dvh`),
header sticky tanpa `scroll-padding-block-start`.

## 2. Tipografi (`better-typography`)

| Aturan | Isi singkat |
| --- | --- |
| Sedikit font, ukuran, weight | Jarang lebih dari 3 font. Setiap ukuran/weight tambahan melemahkan hierarki. |
| Weight minimum | Di bawah 18px pakai weight ≥400. Weight 100–300 hanya untuk ≥28px. |
| Type scale bernama | Pasangkan ukuran + line-height + weight jadi satu "peran". Di tim, beri nama sesuai fungsi (`text-body-sm`). |
| Line-height per peran | Display 1.1, heading 1.2–1.3, body 1.5–1.6. Selalu tanpa satuan. Teks ≥3 baris minimal 1.4. |
| Letter-spacing | Heading ≥24px: -0.01em s/d -0.02em. Label huruf besar ≤14px: 0.05em. Body: 0. Pakai `em`. |
| Panjang baris | Teks panjang 60–75 karakter per baris. |
| Wrapping | `text-wrap: balance` untuk judul, `pretty` untuk paragraf, `nowrap` untuk badge. |
| Angka tabular | `font-variant-numeric: tabular-nums` untuk timer, counter, harga, kolom angka. |
| Tanda baca tipografis | `…` bukan `...`, en dash untuk rentang, tanda kutip melengkung. |
| Input 16px di iOS | Kalau <16px, Safari iOS men-zoom halaman. |
| Ukuran minimum | Body teks panjang 16px. UI: input/menu 14px, caption 13px, jarang di bawah 12px. Pakai `rem`. |
| Font smoothing | `antialiased` sekali di root, bukan per komponen. |

## 3. Warna (`better-colors`)

| Aturan | Isi singkat |
| --- | --- |
| Ukur, jangan tebak | Jangan pernah melaporkan nilai kontras yang tidak diukur. |
| Sistem = ramp | Satu ramp netral, satu ramp aksen, dan hanya ramp status yang benar-benar dipakai. |
| Setiap step punya tugas | Latar halaman, hover, border, fill solid, teks. Jangan bikin step yang tidak dipakai. |
| Dua tingkat token | Primitive dinamai warna (`--blue-600`) dan tidak dipakai langsung di komponen. Semantic dinamai peran (`--color-text-secondary`) dan hanya ini yang dipakai komponen. |
| Token sesuai perannya | Jangan pinjam token border untuk warna teks walau nilainya pas. |
| Satu warna, satu arti | Hue yang berjarak <15° dianggap warna yang sama. Warna tidak boleh jadi satu-satunya pembawa makna (tambah ikon/label). |
| Satu tombol berwarna per tampilan | Warna di latar tombol, bukan di teks. |
| Default format | Untuk sistem baru, `oklch()`. Gradien default `in oklab`. |
| Dark mode | Bukan sekadar membalik urutan ramp. Turunkan chroma aksen, ukur ulang kontras. |

## 4. UI polish (`better-ui`)

| Aturan | Isi singkat |
| --- | --- |
| Radius bersarang | Radius luar = radius dalam + padding (+ border). Kalau padding >24px, perlakukan sebagai permukaan terpisah. |
| Optical alignment | Tombol dengan ikon: kurangi 2px padding di sisi ikon. Ikon play digeser ke arah ujungnya. |
| Shadow untuk elevasi, border untuk struktur | Border yang cuma untuk efek kedalaman → ganti layered `box-shadow`. Tambah `border: 1px solid transparent` supaya tetap ada tepi di forced-colors mode. |
| Outline gambar | `1px` inset, `oklch(0 0 0 / 0.1)` di light, `oklch(1 0 0 / 0.1)` di dark. Jangan pakai warna bertint. |
| Hover hanya di perangkat yang bisa hover | Bungkus dengan `@media (hover: hover)`, kalau tidak hover "nyangkut" di HP. |
| Scroll di overlay | `overscroll-behavior: contain` di dialog, drawer, menu. |
| Stroke ikon ikut weight teks | 1.5px untuk teks weight 400 sampai 2.5px untuk weight 700. Satu library ikon per permukaan. |
| Satu SVG per ikon | Pakai `currentColor`, state lewat CSS. Outline = default, fill = aktif. |

## 5. Accessibility (`better-accessibility`)

| Aturan | Isi singkat |
| --- | --- |
| Kriteria, bukan selera | Temuan harus menyebut kriteria WCAG 2.2 A/AA atau tugas nyata yang gagal. Sisanya rekomendasi. |
| Elemen native dulu | `<button>` untuk aksi, `<a href>` untuk navigasi. Jangan `<div onClick>`. Kurangi ARIA, jangan ditambah. |
| Ring fokus terlihat | Pakai `:focus-visible`. `outline: none` hanya boleh kalau ada pengganti yang kontrasnya ≥3:1. |
| Keyboard penuh | Escape menutup overlay, panah di dalam widget, Tab antar-widget. Combobox pakai `aria-activedescendant`. |
| Kunci dan kembalikan fokus | Pakai `<dialog>` + `showModal()`. Saat ganti rute di klien, pindahkan fokus ke heading dan ubah `document.title`. |
| Target minimal 24×24px | Disarankan 44px di layar sentuh, 40px di desktop. |
| Warna bukan satu-satunya petunjuk | Status perlu ikon atau teks juga. Teks 4.5:1, teks besar 3:1, batas komponen 3:1. |
| Reduced motion | Gerakan, skala, dan blur hanya kalau pengguna tidak meminta reduced motion. Fade opacity boleh tetap. |
| Live region | `role="status"` untuk toast, render region kosong dulu baru isi teksnya. Toast yang berisi aksi tetap tampil sampai ditutup. |
| Struktur | Satu `<main>`, heading yang jelas, skip link kalau ada navigasi berulang sebelum konten. |
| Zoom | Harus tetap bisa dipakai di 320px dan zoom 200%. Jangan `user-scalable=no`. |

## 6. Motion (`better-motion`)

| Aturan | Isi singkat |
| --- | --- |
| Lebih sedikit motion | Pertanyaan pertama: perlu animasi atau tidak? Sering jawabannya tidak. |
| Frekuensi menentukan | Interaksi yang sering (ketik, hover baris, menu harian) instan atau ≤150ms. Animasi ekspresif untuk momen jarang. |
| Durasi ikut ukuran | Tooltip 150ms, dropdown 250ms, modal/panel 350–450ms. Exit lebih pendek dari enter. |
| Easing | Enter/exit `ease-out`, loop `linear`. Tanpa library: `cubic-bezier(0.2, 0, 0, 1)`. Spring tanpa bounce. |
| Skala | Dropdown mulai dari 0.96–0.97, modal dari 0.98–0.99. Tekan tombol: 0.96 selama 150ms. |
| Transisi, bukan keyframes | Untuk state interaktif, karena transisi bisa berbalik di tengah jalan. |
| Properti yang dianimasikan | `transform`, `opacity`, `filter`, `clip-path`. Jangan `transition: all`. |
| Ganti tema | Matikan semua transisi selama satu frame, kalau tidak semua warna ikut beranimasi. |
| Pelan-pelan dulu | Putar ulang animasi di 1/10 kecepatan sebelum dianggap selesai. |

## 7. Writing (`better-writing`)

| Aturan | Isi singkat |
| --- | --- |
| Inventaris dulu | Catat kata benda dan kata kerja yang sudah dipakai. Satu hal satu nama. |
| Nada ikut taruhan | Empty state boleh hangat. Error dan aksi destruktif tenang, polos, tanpa candaan. |
| Bangun kalimat utuh | Jangan `"You have " + n + " messages"`. Pakai aturan plural locale dan `Intl`. |
| Tombol diawali kata kerja | "Save draft", "Delete project". Bukan "OK" atau "Yes/No". |
| Link menjelaskan tujuan | Bukan "Click here". "Learn more" perlu akhiran kalau ada lebih dari satu. |
| Error = instruksi | Katakan cara memperbaikinya, di dekat bagian yang rusak. Tanpa "Oops" dan tanda seru. |
| Undo lebih baik dari konfirmasi | Untuk aksi yang bisa dibalik dan sering dilakukan. Konfirmasi hanya untuk yang tidak bisa dibalik. |
| Empty state menunjuk ke depan | Jelaskan tempat ini apa dan beri satu aksi. Empty state hasil filter punya jalan keluar. |

## 8. Skill workflow

| Skill | Gunanya |
| --- | --- |
| `better-interface` | Menjalankan 7 skill di atas berurutan (accessibility dulu, motion terakhir), lalu menggabungkan jadi satu laporan dengan severity HIGH/MEDIUM/LOW, maksimal 15 temuan, dan verdict `Block`/`Approve`. Ada daftar "escalation trigger" yang otomatis HIGH. |
| `interface-review` | Sama, tapi hanya untuk perubahan di branch/PR, dan membedakan temuan baru dari yang sudah ada. |
| `break` | Merender satu komponen dengan data terburuk (teks panjang, angka besar, kosong) di satu halaman, dilihat sekali, dicatat apa yang rusak. |
| `state-machine` | Merender setiap state komponen (loading, empty, error, dsb.) dengan switcher. State yang tidak ada di kode dicatat sebagai *missing*, tidak dibuat-buat. |
| `variant` | Membuat beberapa versi komponen untuk dibandingkan. |
| `viewport-audit` | Screenshot di setiap lebar dari HP sampai desktop, perbaiki yang rusak. |
| `build-design` | Membangun UI dari frame Figma (lewat Figma MCP) atau screenshot, memakai token proyek. |
| `explain-interface` | Menjelaskan cara sebuah efek atau situs dibuat. |
| `setup-design-system` | Membuat skill yang mengajari agent design system proyekmu. Contohnya di repo ini: `skills/helium-dashboard-ui/SKILL.md`. |
| `upskill` | Membaca sesi agent sebelumnya dan mengusulkan skill/hook yang akan menghemat waktu. |
| `afk` | Agent bekerja di branch lokal selama kamu pergi dan meninggalkan laporan. |

Prinsip yang berulang di semua skill: **bukti, bukan selera**. Temuan harus bisa ditunjukkan
(diukur, dirender, atau diklik), dan cek yang tidak bisa dijalankan ditulis "Not verified",
bukan dianggap lulus.

---

## Cara belajar yang disarankan

1. Ambil satu UI hasil AI (misalnya dashboard dari Wonder/v0/Claude).
2. Cek satu skill per sesi pakai tabel "Before you finish" di file aslinya.
3. Catat temuan yang benar-benar bisa ditunjukkan, perbaiki, bandingkan sebelum/sesudah.

Contoh penerapan semua aturan di atas: `dashboard/index.html`, dengan laporan audit lengkap di `AUDIT.md`.
