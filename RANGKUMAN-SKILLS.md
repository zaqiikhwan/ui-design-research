# Rangkuman aturan desain dari jakubkrehel/skills

Sumber: https://github.com/jakubkrehel/skills (lisensi MIT). Isi di bawah adalah parafrase
dari empat SKILL.md: better-layout, better-typography, better-colors, better-ui.
File aslinya ada di folder `sumber/`.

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

---

## Cara belajar yang disarankan

1. Ambil satu UI hasil AI (misalnya dashboard dari Wonder/v0/Claude).
2. Cek satu skill per sesi pakai tabel "Before you finish" di file aslinya.
3. Catat temuan yang benar-benar bisa ditunjukkan, perbaiki, bandingkan sebelum/sesudah.

Contoh penerapan semua aturan di atas: `dashboard/index.html`.
