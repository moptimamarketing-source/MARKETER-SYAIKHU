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
| Yuran bulanan, bilangan sesi, kekerapan kelas setiap pakej | `CONFIG.packages` | Perbandingan pakej diganti ayat ringkas dan CTA |
| Kos bulan pertama dan bulan seterusnya | `CONFIG.fees` | Sama seperti di atas |
| Teks persetujuan PDPA dan pautan Dasar Privasi | Dalam borang dan footer | Nota disembunyikan. Teks asas kekal |
| Logo rasmi | `CONFIG.logo` | Wordmark sementara digunakan |

## Perlu disahkan dalaman
- 1 jam 30 minit, 3 pusingan dan sekitar 12 minit (kelas online): ditanda "sahkan" dalam mod draf.
- Tempoh sesi fizikal, kekerapan seminggu dan tempoh giliran individu fizikal: baris disembunyikan dalam versi terbit.
- Julat umur 4 tahun 6 bulan hingga 10 tahun.
- Anggaran tempoh pakej (6–7, 3–4 dan 1–2 bulan).
- Kelayakan dan latihan guru, masa respons pasukan di WhatsApp.
- Waktu outlet disahkan sebagai waktu operasi dan waktu kelas. Dipaparkan di footer ("Waktu operasi dan kelas") dan dalam baris "Waktu kelas" pada kad kelas fizikal. "Tempoh sesi" fizikal masih placeholder: Isnin–Khamis ialah 1 jam 30 minit, tetapi Sabtu dan Ahad lebih panjang, jadi sahkan bagaimana sesi hhujung minggu disusun.
- Zon A / Zon B / Luar zon ialah data dalaman syarikat dan sudah dibuang daripada halaman.
- Alamat Maxim: perkataan "One-Bedroom Apartment" daripada senarai dibuang kerana ia nampak seperti tajuk penyenaraian peta. Sahkan alamat paparan yang betul.
- Telefon semua outlet ialah 012-542 6056 (sama dengan nombor WhatsApp). Footer memaparkan "Telefon dan WhatsApp".
- Kod cawangan untuk URL iklan: `sri-gombak`, `taman-melawati`, `setapak`, `kl-traders-square`, `setiawangsa`, `wangsa-maju`, `selayang`, `ampang`, `sri-damansara`, `putrajaya-presint-15`, `bandar-baru-bangi`, `seri-kembangan`, `kajang-prima-saujana`, `bandar-seri-putra`, `shah-alam-seksyen-7`, dan `online`.

## Teknikal
- Sambungkan fungsi `track()` kepada GTM atau Meta Pixel.
- UTM (`utm_source`, `utm_campaign`, `utm_content`) dimasukkan dalam mesej WhatsApp sebagai `[Ref: ...]`.
- Klik WhatsApp bukan lead. Pertanyaan yang benar-benar diterima, booking, kehadiran intro dan enrolment direkod oleh pasukan.
