# URL iklan (Pantas Baca, kelas fizikal)

Domain halaman: `kelas.pantasbaca.com`. **Belum disambungkan dan iklan belum boleh dijalankan** sehingga supervisor meluluskan. Laman utama `pantasbaca.com` tidak disentuh.

Parameter:
- `cawangan`: menetapkan cawangan. Borang terus menunjukkan cawangan itu dengan butang Tukar.
- `v=darjah1`: tajuk iklan Darjah 1. Tanpa parameter ini, tajuk umum digunakan.
- `utm_source`, `utm_campaign`, `utm_content`: digabungkan menjadi kod `[Ref: ...]` dalam mesej WhatsApp. Gunakan nilai tetap (bukan makro dinamik) supaya kod mudah dibaca.
- `utm_medium`: untuk analitik sahaja, tidak masuk dalam mesej.

## Tajuk umum

| Cawangan | URL |
|---|---|
| Sri Damansara | `https://kelas.pantasbaca.com/?cawangan=sri-damansara&utm_source=meta&utm_medium=paid&utm_campaign=pb-sri-damansara&utm_content=umum` |
| Ampang | `https://kelas.pantasbaca.com/?cawangan=ampang&utm_source=meta&utm_medium=paid&utm_campaign=pb-ampang&utm_content=umum` |
| Seri Kembangan | `https://kelas.pantasbaca.com/?cawangan=seri-kembangan&utm_source=meta&utm_medium=paid&utm_campaign=pb-seri-kembangan&utm_content=umum` |

## Tajuk Darjah 1

| Cawangan | URL |
|---|---|
| Sri Damansara | `https://kelas.pantasbaca.com/?cawangan=sri-damansara&v=darjah1&utm_source=meta&utm_medium=paid&utm_campaign=pb-sri-damansara&utm_content=darjah1` |
| Ampang | `https://kelas.pantasbaca.com/?cawangan=ampang&v=darjah1&utm_source=meta&utm_medium=paid&utm_campaign=pb-ampang&utm_content=darjah1` |
| Seri Kembangan | `https://kelas.pantasbaca.com/?cawangan=seri-kembangan&v=darjah1&utm_source=meta&utm_medium=paid&utm_campaign=pb-seri-kembangan&utm_content=darjah1` |

Jika iklan menggunakan platform lain (contohnya TikTok), tukar `utm_source` kepada `tiktok`.

## Kod Ref dalam mesej WhatsApp

`[Ref: meta/pb-ampang/darjah1 · 7K2M9A]`. Bahagian pertama ialah iklan (sumber/kempen/varian). Bahagian kedua ialah kod pendek yang sama dengan lajur `lead_code` dalam Supabase. Padankan kod ini dengan baris di Supabase dan kemas kini `status`: message_received, booked, intro_attended, enrolled. Lihat `DEPLOY.md`.

## Pixel dan kuki

Pixel "pantasbaca.com 2026" (ID 27598720716492714) hanya dimuat selepas pengunjung menekan **Terima** pada bar kuki, sama seperti laman mindaoptima.com. Pengunjung yang menekan **Tolak** tetap boleh menggunakan borang, tetapi tidak dikira dalam pengukuran Pixel. Lead tetap disimpan dalam Supabase.
