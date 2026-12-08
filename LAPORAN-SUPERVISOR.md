# Laporan: landing page Pantas Baca (kelas.pantasbaca.com)

**Status: belum live. Iklan belum dijalankan. Menunggu semakan supervisor.**
Versi kod: `60a4d57`, branch `claude/stoic-hopper-7924dp`.

## Pautan dan bahan semakan

| Perkara | Maklumat |
|---|---|
| GitHub | https://github.com/moptimamarketing-source/Testing/tree/claude/stoic-hopper-7924dp |
| Pratonton visual | https://claude.ai/artifact/Kn9QuWkgfDpbWRF3TWVt9y (peribadi kepada pemilik melainkan dikongsi melalui menu Share). Pixel dan Supabase tidak berfungsi dalam pratonton ini. Untuk melihat rupa, teks dan harga sahaja. |
| Link test sebenar | **Belum ada.** Wujud selepas Cloudflare Pages syarikat disambungkan ke repo (alamat `*.pages.dev`). |
| Tangkapan skrin telefon | Lihat bahagian "Tangkapan skrin telefon" di bawah. Fail asal dalam folder `screenshots/` di repo. |

## Arahan supervisor dan status

| # | Arahan | Status |
|---|---|---|
| 1 | Siapkan halaman untuk kelas.pantasbaca.com. Jangan sentuh pantasbaca.com. | Siap dalam kod. Domain belum disambungkan. Laman utama tidak disentuh. |
| 2 | Guna Cloudflare syarikat. Jangan buka akaun Cloudflare atau Supabase baharu. | Dipatuhi. Tiada akaun dibuka. Cloudflare dan Supabase belum disambungkan. |
| 3 | Cawangan ikut senarai di mindaoptima.com/mohon-penilaian (17). | **Separa.** Halaman itu tidak memaparkan senarai tanpa mengisi borang, jadi tidak dapat dibaca secara automatik. Halaman guna 16 outlet + Kelas online = 17 pilihan. Perlu disahkan. |
| 4 | Harga fizikal, pendaftaran, buku, kelas intro. | Siap: Basic RM190, Fast RM360, Super Duper RM540. Pendaftaran RM100. Buku BM RM120, English RM150. Kelas intro RM25, ditambah caj online RM1. |
| 5 | WhatsApp 012-542 6056. | Siap. |
| 6 | Pixel "pantasbaca.com 2026", ID 27598720716492714. Jangan guna Pixel lama. | Siap. Pixel lama tidak digunakan. |
| 7 | Tiada janji tempoh boleh membaca atau jaminan. | Siap. Anggaran tempoh dibuang. Halaman menyatakan "Kami tidak menjanjikan tempoh anak boleh membaca." |

## Tambahan yang dibuat (perlu disemak)

1. **Bar kuki Terima/Tolak.** Laman mindaoptima.com memuat analitik hanya selepas pengunjung menekan Terima. Pixel di halaman ini mengikut cara yang sama.
    - Tolak: tiada Pixel, tetapi borang dan penyimpanan lead berfungsi.
    - Kesan: pengunjung yang menolak tidak dikira dalam pengukuran Pixel.
    - Keputusan Boss: kekalkan atau ubah (`consentRequired` dalam `CONFIG`).
2. **Pautan Dasar Privasi dan Terma & Syarat** ke mindaoptima.com. Ayat pengesahan borang diadaptasi daripada ayat borang mohon penilaian.
3. **Catatan borang tidak lagi menggalakkan maklumat kesihatan.** Dasar Privasi menyatakan maklumat kesihatan memerlukan persetujuan jelas. FAQ keperluan khas kini merujuk perbincangan melalui WhatsApp.

## Bukti ujian (data tiruan, tiada kunci atau data sebenar)

76 ujian automatik lulus, 0 gagal, 0 ralat halaman.

- Satu klik "Teruskan ke WhatsApp" menghasilkan satu rekod dengan medan betul. Klik kali kedua dengan data sama tidak menambah rekod.
- Pixel `Lead` dihantar sekali, dengan ID sama dengan rekod, dan **hanya selepas Terima**. Selepas Tolak, tiada Lead dihantar tetapi lead tetap disimpan.
- WhatsApp tetap terbuka jika pangkalan data gagal. Data disimpan dalam peranti dan dihantar semula kemudian.
- Kod rujukan dalam mesej WhatsApp sepadan dengan kod dalam rekod.
- Paparan sebenar tiada placeholder, tiada anggaran tempoh, dan tiada kata janji atau jaminan.
- Harga, pautan Dasar Privasi dan Terma, 16 cawangan + Kelas online, nombor WhatsApp, canonical dan noindex semuanya betul.

**Belum diuji dengan akaun sebenar:** Supabase, Pixel (Events Manager), pelayar dalam aplikasi Facebook dan Instagram, penerimaan di WhatsApp pasukan, dan domain sebenar.

## Sangkut dan keputusan yang diperlukan

| # | Perkara | Siapa |
|---|---|---|
| 1 | **Supabase:** Project URL dan kunci awam (anon `eyJ...` atau publishable `sb_publishable_...`) daripada projek syarikat yang sedia ada, dan keputusan projek mana digunakan. Skrip jadual `leads` ada dalam `supabase/schema.sql`. Tanpa ini lead **tidak disimpan**. Jangan kongsi kunci `service_role` atau `secret`, dan jangan hantar dalam group. | Supervisor |
| 2 | **Cloudflare Pages:** sambungkan repo untuk mendapat URL ujian sebenar. Domain `kelas.pantasbaca.com` ditambah hanya selepas diluluskan (CNAME untuk subdomain `kelas` sahaja). | Pengurus akaun Cloudflare |
| 3 | **Dasar Privasi** menyebut Google Analytics dan Google Ads, tetapi tidak menyebut **Meta Pixel** atau halaman baharu ini. Perlu dikemas kini sebelum iklan. | Boss / undang-undang |
| 4 | **Senarai 17 cawangan:** sahkan bahawa 16 outlet + Kelas online ialah senarai yang dimaksudkan. | Supervisor |
| 5 | **"Caj online RM1":** dipaparkan seperti diberi. Sahkan maksudnya dan sama ada kelas intro RM25 untuk kelas fizikal. | Supervisor |
| 6 | **Kos penghantaran buku:** halaman menyebut penghantaran dibayar sekali tanpa harga. Ada caj berasingan? | Supervisor |
| 7 | **Foto sebenar** (guru bersama anak, suasana kelas, aktiviti menunggu) dan **testimoni** dengan kebenaran ibu bapa. Halaman boleh live tanpanya, tetapi hero teks sahaja dan tiada bukti sosial. | Pasukan |
| 8 | **Kuki:** kekalkan Terima/Tolak seperti laman utama, atau ubah. | Boss |
| 9 | **Sandaran Supabase:** semak pelan projek (pelan percuma setahu kami tiada sandaran automatik). | Supervisor |
| 10 | Siapa memantau WhatsApp dan mengemas kini `status` lead di Supabase. | Pasukan |

## Selepas diluluskan

1. Sambungkan Supabase (isi URL dan kunci awam dalam `CONFIG.supabase`).
2. Sambungkan Cloudflare Pages dan jalankan senarai ujian dalam `DEPLOY.md` bahagian 6 dengan `?debug=1`.
3. Padam data ujian (`delete from public.leads where is_test;`).
4. Kemas kini Dasar Privasi.
5. Kelulusan supervisor dan Boss, kemudian sambungkan domain dan mulakan iklan. URL iklan ada dalam `ADS-URLS.md`.

## Tangkapan skrin telefon

Versi sebenar halaman pada iPhone 14, cawangan contoh Ampang. Fail asal dalam folder `screenshots/`.

<table>
<tr>
<td align="center"><img src="screenshots/1-hero-bar-kuki.png" width="190"><br>1. Lawatan pertama, dengan bar kuki</td>
<td align="center"><img src="screenshots/2-hero.png" width="190"><br>2. Bahagian atas halaman</td>
<td align="center"><img src="screenshots/3-cara-kelas.png" width="190"><br>3. Cara kelas berjalan</td>
<td align="center"><img src="screenshots/4-pakej.png" width="190"><br>4. Pakej dan yuran</td>
</tr>
<tr>
<td align="center"><img src="screenshots/5-pakej-bawah-intro.png" width="190"><br>5. Bulan pertama, buku dan kelas intro</td>
<td align="center"><img src="screenshots/6-faq.png" width="190"><br>6. Soalan lazim</td>
<td align="center"><img src="screenshots/7-borang.png" width="190"><br>7. Borang</td>
<td></td>
</tr>
</table>

## Fail dalam repo

`index.html` (halaman, dengan `CONFIG` di hujung), `supabase/schema.sql`, `_headers`, `DEPLOY.md`, `ADS-URLS.md`, `PLACEHOLDERS.md`, `BRIEF-SUPERVISOR.md`, `screenshots/`.
