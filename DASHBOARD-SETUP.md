# Setup Dashboard Monitoring Lead (Cloudflare Pages + Google Sheets)

Dashboard ni **baca sahaja** (read-only) dari Google Sheet "FORM LEADS". Ia
tak ubah apa-apa dalam Sheet. Nombor telefon disembunyikan sebahagian
(contoh `6012******66`) sebelum dihantar ke website — Google Sheet kekal
sebagai satu-satunya "database".

Ada 2 bahagian setup, kedua-duanya awak buat sendiri (kunci/akaun ni bukan
sesuatu saya boleh buat bagi pihak awak):

1. Google Cloud Service Account (kunci baca Google Sheet)
2. Cloudflare Pages (hosting website ni)

---

## Bahagian 1: Google Service Account

1. Pergi ke https://console.cloud.google.com/ dan log masuk dengan akaun
   Google yang sama/berkaitan dengan Google Sheet "FORM LEADS".
2. Buat **projek baru** (contoh nama: `minda-optima-dashboard`), atau guna
   projek sedia ada.
3. Dalam carian atas, taip **"Google Sheets API"**, klik hasil carian,
   tekan **Enable**.
4. Pergi ke **IAM & Admin → Service Accounts** → **Create Service Account**.
   - Nama: `dashboard-reader` (atau apa-apa nama)
   - Tekan **Create and Continue**, lepas tu **Done** (tak perlu bagi role
     khas kat peringkat projek).
5. Klik service account yang baru dibuat tu → tab **Keys** → **Add Key**
   → **Create new key** → pilih **JSON** → **Create**. Satu fail JSON akan
   turun ke komputer awak. **Simpan fail ni dengan selamat, jangan kongsi
   atau commit ke GitHub.**
6. Buka fail JSON tu, cari dua nilai ni:
   - `"client_email"` — contoh: `dashboard-reader@xxx.iam.gserviceaccount.com`
   - `"private_key"` — teks panjang bermula `-----BEGIN PRIVATE KEY-----`
7. **Kongsi Google Sheet "FORM LEADS" dengan email tu** (`client_email` dari
   langkah 6): buka Sheet → **Share** → tampal email tu → beri akses
   **Viewer** (baca sahaja) → **Send**.
8. Ambil **Spreadsheet ID** dari URL Sheet — bahagian panjang antara `/d/`
   dan `/edit`:
   ```
   https://docs.google.com/spreadsheets/d/INI_SPREADSHEET_ID/edit
   ```

Simpan 3 nilai ni (akan diperlukan di Bahagian 2):
- `GOOGLE_SERVICE_ACCOUNT_EMAIL` = client_email
- `GOOGLE_PRIVATE_KEY` = private_key (seluruh teks termasuk `-----BEGIN...`
  dan `-----END...`)
- `GOOGLE_SPREADSHEET_ID` = spreadsheet ID

---

## Bahagian 2: Cloudflare Pages

1. Pergi ke https://dash.cloudflare.com/ → log masuk atau daftar akaun
   percuma.
2. Pergi ke **Workers & Pages** → **Create** → **Pages** → **Connect to
   Git**.
3. Sambungkan akaun GitHub awak, pilih repo
   **moptimamarketing-source/MARKETER-SYAIKHU**, branch
   `claude/lead-dashboard-cloudflare` (atau `main` lepas awak merge).
4. Tetapan build:
   - **Build command**: (kosongkan — tiada build diperlukan)
   - **Build output directory**: `public`
5. Sebelum **Save and Deploy**, pergi ke **Environment variables** →
   tambah 3 variable ni (pilih **Encrypt** untuk yang private key):
   - `GOOGLE_SERVICE_ACCOUNT_EMAIL` = (dari Bahagian 1)
   - `GOOGLE_PRIVATE_KEY` = (dari Bahagian 1 — tampal seluruh teks,
     termasuk baris baru)
   - `GOOGLE_SPREADSHEET_ID` = (dari Bahagian 1)
6. Tekan **Save and Deploy**. Cloudflare akan bagi satu link (contoh
   `marketer-syaikhu-dashboard.pages.dev`) — tu website dashboard awak.

Selepas deploy, buka link tu. Kalau nampak "Gagal muat data", semak:
- Email service account betul-betul dikongsi dengan Sheet (Viewer).
- 3 environment variable tu dieja tepat (termasuk huruf besar/kecil).
- `GOOGLE_PRIVATE_KEY` disalin PENUH, termasuk baris
  `-----BEGIN PRIVATE KEY-----` dan `-----END PRIVATE KEY-----`.

## Nak test di komputer sendiri dulu (pilihan, bukan wajib)

```bash
npm install
npx wrangler pages dev public --compatibility-date=2024-09-23 \
  --binding GOOGLE_SERVICE_ACCOUNT_EMAIL="..." \
  --binding GOOGLE_PRIVATE_KEY="..." \
  --binding GOOGLE_SPREADSHEET_ID="..."
```

## Apa yang BELUM ada (Fasa 2)

- Tambah tab/bulan baru terus dari dashboard (perlukan kebenaran tulis +
  log masuk/kata laluan untuk website, supaya tak sesiapa boleh ubah Sheet
  awak). Boleh dibina lepas Fasa 1 ni jalan dengan selamat.
