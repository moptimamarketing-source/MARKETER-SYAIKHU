# Landing page Pantas Baca: status untuk semakan (kelas.pantasbaca.com)

Halaman **belum live** dan iklan **belum dijalankan**. Ujian dengan akaun sebenar belum dibuat.

## Apa yang diminta, dan statusnya

| # | Arahan | Status |
|---|---|---|
| 1 | Siapkan halaman untuk kelas.pantasbaca.com, jangan sentuh pantasbaca.com | Siap dalam kod (canonical dan og:url). Domain belum disambungkan |
| 2 | Guna Cloudflare syarikat, jangan buka akaun baharu | Dipatuhi. Tiada akaun baharu dibuka. Cloudflare dan Supabase belum disambungkan |
| 3 | Cawangan ikut mindaoptima.com/mohon-penilaian (17) | 16 outlet + Kelas online = 17 pilihan. **Sahkan**, kerana senarai di halaman itu tidak dapat dibaca secara automatik |
| 4 | Harga | Siap: RM190 / RM360 / RM540, pendaftaran RM100, buku BM RM120, buku English RM150, kelas intro RM25 + caj online RM1 |
| 5 | WhatsApp 012-542 6056 | Siap |
| 6 | Pixel "pantasbaca.com 2026", ID 27598720716492714 | Siap. Pixel lama tidak digunakan |
| 7 | Tiada janji tempoh atau jaminan | Siap. Anggaran tempoh dibuang. Halaman menyatakan "kami tidak menjanjikan tempoh anak boleh membaca" |

## Perkara tambahan yang saya buat (sila semak)

- **Bar kuki Terima/Tolak.** Laman mindaoptima.com memuat analitik hanya selepas Terima, jadi Pixel di halaman ini mengikut cara yang sama. Tolak = tiada Pixel, tetapi borang dan penyimpanan lead berfungsi. Kesan: pengunjung yang menolak tidak dikira dalam pengukuran Pixel. Boleh diubah (`consentRequired`).
- **Pautan Dasar Privasi dan Terma & Syarat** ke mindaoptima.com, dan ayat pengesahan borang mengikut ayat borang mohon penilaian.
- **Catatan borang tidak lagi menggalakkan maklumat kesihatan.** Dasar Privasi menyatakan maklumat kesihatan memerlukan persetujuan jelas. FAQ keperluan khas kini merujuk perbincangan melalui WhatsApp.

## Bukti ujian (data tiruan)

76 ujian automatik lulus, 0 gagal, 0 ralat halaman. Meliputi: satu klik menghasilkan satu rekod dengan medan betul; Pixel Lead hanya selepas Terima dan dengan ID sama dengan rekod; Tolak menghentikan Pixel tetapi lead tetap disimpan; WhatsApp tetap terbuka jika pangkalan data gagal dan data dihantar semula; tiada placeholder, anggaran tempoh atau janji dalam paparan sebenar; harga dan pautan betul.

**Belum diuji dengan akaun sebenar:** Supabase, Pixel (Events Manager), pelayar dalam aplikasi Facebook dan Instagram, penerimaan di WhatsApp pasukan, domain sebenar.

## Sangkut

1. **Supabase:** perlukan Project URL dan kunci awam daripada projek syarikat yang sedia ada, dan keputusan projek mana (jadual `leads` akan ditambah, skrip dalam `supabase/schema.sql`). Tanpa ini lead tidak disimpan.
2. **Cloudflare Pages:** perlu disambungkan ke repo untuk mendapat URL ujian sebenar. Pratonton visual sahaja tersedia setakat ini.
3. **Dasar Privasi** belum menyebut Meta Pixel atau halaman ini.
4. **Foto dan testimoni** berkebenaran belum ada (halaman boleh live tanpanya tetapi lebih lemah).
5. Maksud "caj online RM1", kos penghantaran buku, dan senarai 17 cawangan perlu disahkan.

## Fail

`index.html` (halaman), `supabase/schema.sql`, `_headers`, `DEPLOY.md` (langkah dan senarai ujian), `ADS-URLS.md`, `PLACEHOLDERS.md`. Tangkapan skrin telefon dalam folder `screenshots/`.
