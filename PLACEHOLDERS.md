# Status maklumat dan keputusan terbuka

Nilai halaman terletak dalam objek `CONFIG` di hujung `index.html`. Paparan lalai ialah paparan sebenar. Tambah `#draft` pada URL untuk melihat nota dalaman.

## Sudah diisi (arahan supervisor, Disember 2026)
| Item | Nilai |
|---|---|
| Domain | kelas.pantasbaca.com (belum disambungkan) |
| WhatsApp dan telefon | 012-542 6056 |
| Yuran bulanan kelas fizikal | Basic RM190, Fast RM360, Super Duper RM540 |
| Pendaftaran | RM100 |
| Buku | Bahasa Melayu RM120, English RM150 |
| Kelas intro | RM25, ditambah caj online RM1 |
| Pixel | "pantasbaca.com 2026", ID 27598720716492714 (dimuat selepas pengunjung menekan Terima) |
| Dasar Privasi dan Terma | pautan ke mindaoptima.com/dasar-privasi dan /terma-syarat |
| Cawangan | 16 outlet + Kelas online (17 pilihan) |
| Janji tempoh dan jaminan | Tiada. Halaman menyatakan "kami tidak menjanjikan tempoh anak boleh membaca" |

## Belum ada atau perlu keputusan
| Item | Kesan jika kosong |
|---|---|
| URL dan kunci awam Supabase (projek syarikat yang sedia ada) | Lead TIDAK disimpan. Hanya WhatsApp berfungsi |
| Pengesahan senarai 17 cawangan di mindaoptima.com/mohon-penilaian | Halaman guna 16 outlet + Kelas online. Senarai di halaman itu tidak dapat dibaca secara automatik |
| Dasar Privasi: tambah Meta Pixel dan halaman ini | Dasar semasa hanya menyebut Google Analytics dan Google Ads |
| Maksud "caj online RM1" dan sama ada kelas intro RM25 untuk kelas fizikal | Dipaparkan seperti yang diberi: "Kelas intro RM25. Ditambah caj online RM1." |
| Kos penghantaran buku | Halaman menyebut penghantaran dibayar sekali tanpa harga |
| Foto guru bersama anak, suasana kelas, aktiviti menunggu, sesi online (dengan kebenaran) | Hero tanpa foto (teks sahaja) |
| Video dan petikan testimoni sebenar (dengan kebenaran) | Seksyen testimoni tidak dipaparkan |
| Logo rasmi | Wordmark sementara |
| Julat umur 4 tahun 6 bulan hingga 10 tahun | Dipaparkan seperti yang dimaklumkan |
| Cawangan Maxim: alamat "One-Bedroom Apartment" dibuang kerana nampak seperti tajuk peta | Sahkan alamat paparan |

## Teknikal
- Sambungkan fungsi `track()` kepada GTM jika perlu (Pixel sudah terus).
- UTM dimasukkan dalam mesej WhatsApp sebagai `[Ref: ...]`. Lihat `ADS-URLS.md`.
- Klik WhatsApp bukan lead. Pertanyaan yang benar-benar diterima, booking, kehadiran intro dan enrolment dikemas kini oleh pasukan (lajur `status` di Supabase).
- Kod cawangan untuk URL iklan: `sri-gombak`, `maxim`, `taman-melawati`, `setapak`, `kl-traders-square`, `setiawangsa`, `wangsa-maju`, `selayang`, `ampang`, `sri-damansara`, `putrajaya-presint-15`, `bandar-baru-bangi`, `seri-kembangan`, `kajang-prima-saujana`, `bandar-seri-putra`, `shah-alam-seksyen-7`, dan `online`.
