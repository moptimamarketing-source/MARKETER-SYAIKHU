# Panduan penerbitan: Supabase, Meta Pixel, Cloudflare

Halaman ialah satu fail statik (`index.html`). Tiada build diperlukan.

## 1. Supabase (sandaran lead)
1. Cipta projek di supabase.com. Pilih kawasan terdekat (Singapore).
2. SQL Editor > New query > tampal isi `supabase/schema.sql` > Run.
3. Settings > API. Salin **Project URL** dan **anon public key**.
4. Dalam `index.html`, isi:
   ```js
   supabase: { url: 'https://XXXX.supabase.co', anonKey: 'eyJ...', table: 'leads' },
   ```
   Gunakan kunci awam sahaja: anon key (bermula `eyJ`) atau publishable key (bermula `sb_publishable_`). Kedua-duanya berfungsi. **Jangan** letak `service_role` atau `secret` key di mana-mana dalam halaman atau repo.
5. Setiap pertanyaan yang sah disimpan sebagai satu baris, termasuk cawangan, tahap bacaan, UTM dan kod pendek yang sama dengan `[Ref: ...]` dalam mesej WhatsApp. Pasukan boleh mengemas kini `status` dan `team_notes` di dashboard (form_submitted, message_received, booked, intro_attended, enrolled).
6. Jika Supabase tidak dapat dicapai, halaman tetap membuka WhatsApp. Lead disimpan dalam peranti ibu bapa dan dihantar semula pada lawatan seterusnya (hanya jika mereka kembali ke halaman).
7. **Sandaran:** semak pelan Supabase anda. Pelan percuma setahu kami tidak mempunyai sandaran automatik; pelan berbayar ada sandaran harian. Jika kekal percuma, eksport CSV (Table Editor > Export) mengikut jadual yang tetap.
8. Data ini ialah data peribadi (nama ibu bapa, umur anak, catatan yang mungkin menyebut keperluan khas). Dasar Privasi mesti menyebutnya.

## 2. Meta Pixel
1. Events Manager > Connect data sources > Web > Meta Pixel. Salin **Pixel ID**.
2. Isi `pixelId: '...'` dalam `index.html`.
3. Peristiwa yang dihantar:
   | Peristiwa | Bila | Jenis |
   |---|---|---|
   | PageView | Halaman dibuka | Standard |
   | FormOpen | Borang dibuka | Custom |
   | StageSelect | Pilih keadaan bacaan | Custom |
   | **Lead** | Borang sah dan butang "Teruskan ke WhatsApp" ditekan | Standard, `eventID` = id lead dalam Supabase |
   | Contact | "Tanya dahulu di WhatsApp" ditekan | Standard |
4. Ingat: **Lead = klik ke WhatsApp**, bukan mesej yang sudah diterima. Bilangan mesej diterima, booking dan enrolment kekal dicatat pasukan (status dalam Supabase).
5. Dasar Privasi perlu menyebut penggunaan Meta Pixel.

## 3. Cloudflare
1. Dashboard Cloudflare > Workers & Pages > Create > Pages > Connect to Git > pilih repo `Testing`.
2. Tetapan: Framework preset **None**, Build command **kosong**, Output directory **/** (akar repo). Pilih branch yang akan diterbitkan.
3. Custom domains > tambah domain atau subdomain halaman (DNS dalam Cloudflare). SSL/TLS: Full.
4. `_headers` dalam repo menetapkan header keselamatan dan memastikan `index.html` sentiasa segar.
5. Sebelum iklan bermula, dalam `index.html`: `mode: 'publish'` dan `previewBar: false`.
6. Halaman ini ditanda `noindex` (tidak muncul di Google). Buang meta `robots` jika anda mahu ia diindeks.

## 4. Mesej WhatsApp (preface)
Edit `waMessage` (borang) dan `waAsk` (butang "Tanya dahulu") dalam `CONFIG`. Token: `{nama} {umur} {tahap} {kelas} {catatan} {rujukan}`. Baris yang tokennya kosong dibuang (contohnya Catatan jika tidak diisi). Kekalkan `[Ref: {rujukan}]` supaya setiap mesej boleh dipadankan dengan baris Supabase.

## 5. Senarai ujian sebelum iklan bermula
Buka halaman dengan `?debug=1` (panel hijau di bucu kiri bawah menunjukkan peristiwa dan status simpan). Baris yang dihantar dengan `debug=1` ditanda `is_test = true`.

**A. Database**
- [ ] Isi borang, tekan "Teruskan ke WhatsApp". Panel menunjukkan `db: lead XXXXXX disimpan (201)`.
- [ ] Di Supabase Table Editor, baris itu ada dengan nama, umur, tahap, cawangan, `utm_*` dan `lead_code` yang sama dengan kod dalam mesej WhatsApp.
- [ ] Tekan butang dua kali dengan data sama: hanya satu baris.
- [ ] Cuba tanpa anon key yang betul atau offline: WhatsApp tetap terbuka, dan baris muncul selepas lawatan seterusnya.
- [ ] Anon tidak boleh membaca: buka `https://XXXX.supabase.co/rest/v1/leads?select=*` dengan header anon key, hasilnya mesti kosong atau ditolak.

**B. Pixel**
- [ ] Pasang sambungan Meta Pixel Helper. Ikon hijau, PageView dikesan.
- [ ] Events Manager > Test events > masukkan URL halaman. Lihat PageView, FormOpen, Lead (dan Contact).
- [ ] `Lead` mempunyai `eventID` yang sama dengan `id` baris Supabase.
- [ ] Uji dalam penyemak imbas dalam aplikasi Facebook/Instagram, bukan hanya Chrome desktop.

**C. WhatsApp**
- [ ] Mesej muncul dalam WhatsApp pasukan dengan format, nama, cawangan dan `[Ref: ... · KOD]` yang betul.
- [ ] Padankan KOD dengan baris di Supabase.

**D. Sebelum iklan**
- [ ] `delete from public.leads where is_test;` di SQL Editor.
- [ ] `mode: 'publish'`, `previewBar: false`.
- [ ] Buka semua URL iklan dalam `ADS-URLS.md` pada telefon sebenar.
