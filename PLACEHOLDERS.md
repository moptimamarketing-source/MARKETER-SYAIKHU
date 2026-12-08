# Senarai placeholder dan cara menerbitkan

Semua nilai yang belum disahkan diisi dalam objek `CONFIG` di hujung `index.html`, atau bertanda kuning `[ ... ]` dalam halaman.

## Mod paparan
- `CONFIG.mode = 'draft'`: tunjuk placeholder dan nota dalaman.
- `CONFIG.mode = 'publish'` dan `CONFIG.previewBar = false`: semua nota dalaman, placeholder dan bahagian kosong disembunyikan.
- Bar semakan di atas halaman ada butang "Pratonton versi terbit" untuk melihat rupa versi terbit tanpa mengubah fail.
- Ujian pantas pada pelayan sendiri: `?mode=publish`, `?v=darjah1`, `?cawangan=online`.

## Wajib sebelum pelancaran awam
| Item | Di mana | Jika kosong dalam versi terbit |
|---|---|---|
| Nombor WhatsApp pasukan | `CONFIG.waNumber` | Sudah diisi: +6012 542 6056 |
| Senarai cawangan | `CONFIG.outlets` (16 outlet) | Sudah diisi daripada senarai rasmi operasi, termasuk alamat dan waktu operasi |
| Cawangan untuk setiap iklan | Parameter URL `?cawangan=<id>`, contohnya `seri-kembangan` | Tanpa parameter, pengunjung memilih sendiri dalam borang |
| Foto sebenar (guru bersama anak, suasana kelas, aktiviti menunggu, kelas fizikal, sesi online) | `CONFIG.photos` | Slot foto disembunyikan. Hero menjadi satu lajur jika foto utama tiada |
| Video testimoni dan petikan sebenar | `CONFIG.video`, `CONFIG.testimonials` | Seksyen testimoni disembunyikan |
| Harga kelas fizikal (yuran pakej, pendaftaran RM100, buku RM120, anggaran tempoh) | `CONFIG.packages`, `CONFIG.registration`, `CONFIG.book` | Sudah diisi daripada laman rasmi, 2 Disember 2026. Jika ada nilai kosong dalam versi terbit, perbandingan diganti ayat ringkas dan CTA |
| Kos penghantaran buku | Tiada dalam `CONFIG` | Laman rasmi menyebut penghantaran tetapi tiada harga. Sahkan sama ada ada caj berasingan |
| Teks persetujuan PDPA dan pautan Dasar Privasi | Dalam borang dan footer | Nota disembunyikan. Teks asas kekal |
| Logo rasmi | `CONFIG.logo` | Wordmark sementara digunakan |
| Supabase Project URL dan anon key | `CONFIG.supabase` | Lead TIDAK disimpan. Hanya WhatsApp berfungsi. Lihat `DEPLOY.md` |
| ID Meta Pixel | `CONFIG.pixelId` | Pixel tidak dimuatkan |
| Teks preface mesej WhatsApp (luluskan) | `CONFIG.waMessage`, `CONFIG.waAsk` | Guna teks lalai dalam fail |

## Perlu disahkan dalaman
- Maklumat masa sengaja tidak dipaparkan di halaman (waktu operasi, tempoh sesi, 12 minit, 3 pusingan, 1 jam 30 minit), kerana laman rasmi Minda Optima juga tidak memaparkannya. Data waktu outlet boleh diminta semula jika perlu.
- Julat umur 4 tahun 6 bulan hingga 10 tahun.
- Anggaran tempoh pakej (6–7, 3–4 dan 1–2 bulan).
- Kelayakan dan latihan guru, masa respons pasukan di WhatsApp.
- Kad pakej tidak memaparkan bilangan sesi dan kekerapan kelas kerana laman rasmi tidak memaparkannya.
- Anggaran tempoh ditulis sebagai "Anggaran tempoh" (Basic 6–8, Fast 5–6, Super Duper 3–4 bulan) dengan nota bahawa ia bergantung pada perkembangan anak. Laman rasmi menulis "Lancar Membaca 6-8 bulan", yang bunyinya seperti janji hasil.
- Laman rasmi menulis "Yuran Pakej Fast" pada kad Super Duper. Halaman ini guna "Super Duper". Betulkan di laman rasmi.
- Harga kelas online tidak dipaparkan. Halaman menyatakan "Untuk kelas online, tanya pasukan kami melalui WhatsApp".
- Zon A / Zon B / Luar zon ialah data dalaman syarikat dan sudah dibuang daripada halaman.
- Alamat Maxim: perkataan "One-Bedroom Apartment" daripada senarai dibuang kerana ia nampak seperti tajuk penyenaraian peta. Sahkan alamat paparan yang betul.
- Telefon semua outlet ialah 012-542 6056 (sama dengan nombor WhatsApp). Footer memaparkan "Telefon dan WhatsApp".
- Kod cawangan untuk URL iklan: `sri-gombak`, `taman-melawati`, `setapak`, `kl-traders-square`, `setiawangsa`, `wangsa-maju`, `selayang`, `ampang`, `sri-damansara`, `putrajaya-presint-15`, `bandar-baru-bangi`, `seri-kembangan`, `kajang-prima-saujana`, `bandar-seri-putra`, `shah-alam-seksyen-7`, dan `online`.

## Teknikal
- Sambungkan fungsi `track()` kepada GTM atau Meta Pixel.
- UTM (`utm_source`, `utm_campaign`, `utm_content`) dimasukkan dalam mesej WhatsApp sebagai `[Ref: ...]`.
- Klik WhatsApp bukan lead. Pertanyaan yang benar-benar diterima, booking, kehadiran intro dan enrolment direkod oleh pasukan.
