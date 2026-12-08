# URL iklan (Pantas Baca)

Gantikan `[domain-anda]` dengan alamat halaman sebenar selepas ia dihoskan.

Parameter yang digunakan:
- `cawangan`: menetapkan cawangan. Borang terus menunjukkan cawangan itu dengan butang Tukar.
- `v=darjah1`: tajuk iklan Darjah 1. Tanpa parameter ini, tajuk umum digunakan.
- `utm_source`, `utm_campaign`, `utm_content`: digabungkan menjadi kod `[Ref: ...]` dalam mesej WhatsApp. Gunakan nilai tetap (bukan makro dinamik) supaya kod mudah dibaca dalam rekod pertanyaan.
- `utm_medium`: untuk analitik sahaja, tidak masuk dalam mesej.

## Tajuk umum

| Cawangan | URL |
|---|---|
| Sri Damansara | `https://[domain-anda]/?cawangan=sri-damansara&utm_source=meta&utm_medium=paid&utm_campaign=pb-sri-damansara&utm_content=umum` |
| Ampang | `https://[domain-anda]/?cawangan=ampang&utm_source=meta&utm_medium=paid&utm_campaign=pb-ampang&utm_content=umum` |
| Seri Kembangan | `https://[domain-anda]/?cawangan=seri-kembangan&utm_source=meta&utm_medium=paid&utm_campaign=pb-seri-kembangan&utm_content=umum` |

## Tajuk Darjah 1

| Cawangan | URL |
|---|---|
| Sri Damansara | `https://[domain-anda]/?cawangan=sri-damansara&v=darjah1&utm_source=meta&utm_medium=paid&utm_campaign=pb-sri-damansara&utm_content=darjah1` |
| Ampang | `https://[domain-anda]/?cawangan=ampang&v=darjah1&utm_source=meta&utm_medium=paid&utm_campaign=pb-ampang&utm_content=darjah1` |
| Seri Kembangan | `https://[domain-anda]/?cawangan=seri-kembangan&v=darjah1&utm_source=meta&utm_medium=paid&utm_campaign=pb-seri-kembangan&utm_content=darjah1` |

Jika iklan menggunakan platform lain (contohnya TikTok), tukar `utm_source` kepada `tiktok`.

## Kod Ref yang akan muncul dalam mesej WhatsApp

`[Ref: meta/pb-ampang/darjah1 · 7K2M9A]`. Bahagian pertama ialah iklan (sumber/kempen/varian), bahagian kedua ialah kod pendek yang sama dengan lajur `lead_code` dalam Supabase. Padankan kod ini dengan baris di Supabase dan kemas kini `status`: message_received, booked, intro_attended, enrolled. Lihat `DEPLOY.md`.
