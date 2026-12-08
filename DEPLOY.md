# Panduan penerbitan: Supabase, Meta Pixel, Cloudflare

Halaman ialah satu fail statik (`index.html`). Tiada build diperlukan. Alamat sasaran: **kelas.pantasbaca.com**. Laman utama `pantasbaca.com` tidak diubah.

Peraturan semasa daripada supervisor:
- Guna akaun Cloudflare dan Supabase syarikat yang **sedia ada**. Jangan buka akaun baharu.
- Jangan terbitkan atau jalankan iklan sehingga supervisor meluluskan.
- Jangan kongsi kunci atau akses dalam group.

## 1. Supabase (sandaran lead)
1. Dalam akaun Supabase syarikat, tentukan projek yang akan digunakan (supervisor yang memutuskan). Jalankan `supabase/schema.sql` di SQL Editor. Ia mencipta jadual `leads` sahaja.
2. Settings > API: salin **Project URL** dan **kunci awam** (anon `eyJ...` atau publishable `sb_publishable_...`). Jangan sentuh atau salin `service_role` / `secret`.
3. Isi dalam `index.html`:
   ```js
   supabase: { url: 'https://XXXX.supabase.co', anonKey: 'eyJ...', table: 'leads' },
   ```
4. Setiap borang yang sah menjadi satu baris: nama, umur anak, keadaan bacaan, kelas atau cawangan, catatan, UTM, dan kod pendek (`lead_code`) yang sama dengan `[Ref: ... · KOD]` dalam mesej WhatsApp. Pasukan boleh menukar `status` dan `team_notes` di dashboard.
5. Jika Supabase gagal, WhatsApp tetap terbuka dan lead dihantar semula pada lawatan seterusnya dari peranti yang sama.
6. Semak sandaran projek yang dipilih (pelan percuma setahu kami tiada sandaran automatik).

## 2. Meta Pixel
- Pixel: **"pantasbaca.com 2026", ID 27598720716492714** (sudah dalam `CONFIG.pixelId`). Jangan guna Pixel lama.
- **Persetujuan kuki:** seperti laman mindaoptima.com, Pixel hanya dimuat selepas pengunjung menekan Terima. Tolak = tiada Pixel, tetapi borang dan penyimpanan lead berfungsi. Pautan "Urus kuki" di footer membuka semula pilihan. Tetapkan `consentRequired: false` hanya jika Boss memutuskan sebaliknya.
- Peristiwa: PageView, FormOpen (custom), StageSelect (custom), **Lead** (borang sah dan butang WhatsApp ditekan, `eventID` = id baris Supabase), Contact ("Tanya dahulu"). Tiada nama, umur atau catatan dihantar kepada Meta.
- **Lead = klik ke WhatsApp,** bukan mesej yang sudah diterima.
- Dasar Privasi di mindaoptima.com (kemas kini 7 Dis 2026) menyebut Google Analytics dan Google Ads, tetapi **tidak menyebut Meta Pixel atau halaman ini**. Perlu dikemas kini sebelum iklan.

## 3. Cloudflare Pages (akaun syarikat)
1. Workers & Pages > Create > Pages > Connect to Git > repo `Testing`.
2. Framework preset **None**, Build command **kosong**, Output directory **/**.
3. Pilih branch untuk pratonton (setiap push mendapat URL ujian `*.pages.dev`). Penerbitan ke domain sebenar hanya selepas diluluskan.
4. Custom domain: tambah **hanya** `kelas.pantasbaca.com` (CNAME untuk subdomain `kelas`). Jangan ubah rekod `pantasbaca.com` atau `www`.
5. `_headers` menetapkan header keselamatan dan memastikan `index.html` sentiasa segar.
6. Halaman ditanda `noindex`. Buang meta `robots` jika mahu diindeks Google.

## 4. Mesej WhatsApp
Edit `waMessage` (borang) dan `waAsk` (butang "Tanya dahulu") dalam `CONFIG`. Token: `{nama} {umur} {tahap} {kelas} {catatan} {rujukan}`. Baris yang tokennya kosong dibuang. Kekalkan `[Ref: {rujukan}]`.

## 5. Mod paparan
- Lalai: paparan sebenar (`mode: 'publish'`). Nota dalaman dan bahagian kosong disembunyikan.
- Tambah `#draft` pada URL untuk paparan draf dengan bar semakan (nota kuning dan butang pratonton).
- `?debug=1` memaparkan panel hijau (peristiwa dan status simpan). Baris yang dihantar dengan `debug=1` ditanda `is_test = true`.

## 6. Senarai ujian sebelum iklan
Gunakan URL ujian Cloudflare Pages dengan `?debug=1`.

**A. Pangkalan data**
- [ ] Isi borang, tekan "Teruskan ke WhatsApp". Panel: `db: lead XXXXXX disimpan (201)`.
- [ ] Baris muncul di Supabase dengan data betul dan `lead_code` sepadan dengan kod dalam mesej.
- [ ] Tekan dua kali dengan data sama: hanya satu baris.
- [ ] Offline atau kunci salah: WhatsApp tetap terbuka, baris muncul pada lawatan seterusnya.
- [ ] Anon tidak boleh membaca jadual.

**B. Pixel dan kuki**
- [ ] Tanpa menekan Terima: Pixel Helper tidak menunjukkan Pixel.
- [ ] Tekan Terima: PageView dikesan.
- [ ] Events Manager > Test events: PageView, FormOpen, Lead (dan Contact).
- [ ] `eventID` Lead = `id` baris Supabase.
- [ ] Tekan Tolak: tiada Lead baharu dihantar.
- [ ] Uji dalam pelayar aplikasi Facebook dan Instagram.

**C. WhatsApp**
- [ ] Mesej muncul di WhatsApp +6012 542 6056 dengan format betul dan kod sepadan.

**D. Sebelum iklan**
- [ ] `delete from public.leads where is_test;`
- [ ] Dasar Privasi dikemas kini (Meta Pixel dan halaman ini).
- [ ] Buka semua URL dalam `ADS-URLS.md` pada telefon sebenar.
- [ ] Kelulusan supervisor dan Boss.
