# Landing page Pantas Baca (Minda Optima): ringkasan untuk semakan

Dokumen ini merumuskan apa yang sudah siap dan apa yang perlu disemak atau dibuat sebelum iklan bermula. Ia boleh dibaca tanpa melihat perbualan asal.

## Yang kami perlukan daripada anda (ringkas)

Balas dengan empat perkara ini, dan landing page boleh terus diuji:

1. **Supabase Project URL** (bentuk `https://xxxx.supabase.co`)
2. **Kunci awam Supabase**: anon public (bermula `eyJ`) atau publishable (bermula `sb_publishable_`). **Jangan kongsi** kunci `service_role` atau `secret`.
3. **Meta Pixel ID**
4. **Domain atau subdomain** yang akan digunakan untuk halaman ini

Selebihnya dalam dokumen ini ialah konteks dan senarai semakan.

## Konteks

- Halaman satu fail (HTML statik, tiada build) untuk iklan Meta bagi kelas **fizikal** Pantas Baca (Bahasa Melayu).
- Cawangan iklan: **Sri Damansara, Ampang, Seri Kembangan**.
- Aliran pengguna: ibu bapa isi borang ringkas (nama, umur anak, keadaan bacaan, kelas atau cawangan), tekan "Teruskan ke WhatsApp", dan WhatsApp (+6012 542 6056) terbuka dengan mesej siap.
- Kod: GitHub `moptimamarketing-source/Testing`, branch `claude/stoic-hopper-7924dp` (belum di-merge ke `main`).
- Pratonton visual: https://claude.ai/artifact/Kn9QuWkgfDpbWRF3TWVt9y (hanya boleh dibuka oleh pemilik melainkan dikongsi).

| Fail | Kegunaan |
|---|---|
| `index.html` | Halaman penuh, dengan `CONFIG` di hujung fail |
| `supabase/schema.sql` | Jadual `leads` dan polisi keselamatan |
| `_headers` | Header keselamatan dan cache untuk Cloudflare Pages |
| `DEPLOY.md` | Panduan penuh Supabase, Pixel, Cloudflare dan senarai ujian |
| `ADS-URLS.md` | URL iklan setiap cawangan dengan UTM |
| `PLACEHOLDERS.md` | Senarai maklumat yang belum disahkan |

## Apa yang sudah siap

- Halaman, harga kelas fizikal (dikemas kini 2 Disember 2026), 16 cawangan dengan alamat, tajuk umum dan tajuk Darjah 1.
- **Simpan lead ke Supabase:** satu baris untuk setiap borang sah. Pengguna awam (anon) hanya boleh menambah baris (RLS), dan tidak boleh membaca, mengubah atau memadam.
- **Kod pendek** pada setiap baris, sama dengan kod dalam mesej WhatsApp: `[Ref: sumber/kempen/varian · KOD]`. Pasukan boleh memadankan mesej dengan baris.
- **Jika Supabase gagal,** WhatsApp tetap terbuka. Lead disimpan dalam peranti ibu bapa dan dihantar semula pada lawatan seterusnya.
- **Meta Pixel:** PageView, FormOpen, StageSelect, **Lead** (`eventID` sama dengan id baris Supabase) dan Contact.
- Mesej preface WhatsApp boleh diedit di `CONFIG.waMessage`.
- **42 ujian automatik lulus**, tetapi menggunakan Supabase dan Pixel **tiruan**. Akaun sebenar belum diuji.

## Senarai semakan

### 1. Supabase
- [ ] Cipta projek, kawasan **Singapore**.
- [ ] Jalankan `supabase/schema.sql` di SQL Editor.
- [ ] Beri Project URL dan kunci awam (lihat bahagian atas).
- [ ] Semak pelan: setahu kami pelan percuma tiada sandaran automatik. Perlukan sandaran (naik taraf atau eksport CSV berkala)?

### 2. Meta Pixel
- [ ] Beri Pixel ID.
- [ ] Ambil perhatian: **Lead = klik ke WhatsApp**, bukan mesej yang sudah diterima. Bilangan mesej diterima, booking dan enrolment dicatat pasukan melalui lajur `status` di Supabase.

### 3. Cloudflare Pages
- [ ] Connect repo. Framework preset **None**, Build command **kosong**, Output directory **/**.
- [ ] Putuskan branch yang diterbitkan: merge ke `main`, atau Pages deploy dari branch ini.
- [ ] Tetapkan domain atau subdomain.
- [ ] Sebelum live, dalam `index.html`: `mode: 'publish'` dan `previewBar: false`.

### 4. Mesej WhatsApp
Teks lalai (`CONFIG.waMessage`):

> Salam Minda Optima, saya ingin tahu lebih lanjut tentang kelas Pantas Baca untuk anak saya.
>
> Nama: …
> Umur anak: …
> Keadaan bacaan: …
> Kelas: …
> Catatan: … (dibuang jika kosong)
>
> Boleh saya dapatkan info yuran, jadual dan kekosongan kelas?
>
> [Ref: …]

- [ ] Luluskan teks ini atau minta ubahan.

### 5. Ujian sebenar
Mengikut `DEPLOY.md` bahagian 5. Buka halaman dengan `?debug=1`: panel hijau di bucu kiri bawah menunjukkan peristiwa dan status simpan. Baris ujian ditanda `is_test = true`.

- [ ] Baris muncul di Supabase dengan data betul (nama, umur, tahap, cawangan, UTM).
- [ ] Kod dalam mesej WhatsApp sepadan dengan `lead_code` pada baris.
- [ ] Meta Pixel Helper dan Events Manager > Test events menunjukkan PageView dan Lead.
- [ ] `eventID` Lead sama dengan `id` baris Supabase.
- [ ] Uji dalam pelayar aplikasi Facebook dan Instagram, bukan hanya Chrome desktop.
- [ ] Padam data ujian: `delete from public.leads where is_test;`

## Perkara bukan teknikal yang masih tertunggak

- **Dasar Privasi dan teks PDPA.** Data peribadi dalam Supabase dan penggunaan Pixel perlu disebut.
- **Foto sebenar** guru bersama anak dan **testimoni** dengan kebenaran ibu bapa. Halaman boleh diterbitkan tanpanya, tetapi lebih lemah dari segi kepercayaan.
- **Kos penghantaran buku.** Laman rasmi menyebut penghantaran tetapi tiada harga, jadi jumlah bulan pertama belum dikira.

## Soalan untuk dijawab

1. Domain atau subdomain apa yang akan digunakan?
2. Boleh merge branch ke `main`, atau Cloudflare deploy dari branch semasa?
3. Siapa yang memantau nombor WhatsApp dan mengemas kini `status` lead di Supabase?
4. Adakah pelan Supabase percuma mencukupi, atau sandaran automatik diperlukan?
