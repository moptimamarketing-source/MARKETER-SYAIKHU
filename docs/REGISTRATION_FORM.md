# Borang Pendaftaran Pelajar (Lead Form)

Landing page + borang pendaftaran anak untuk ibu bapa, dengan tracking
conversion ke Meta Ads dan Google Ads/GA4. Ini adalah modul pertama untuk
sistem Minda Optima (lihat README.md untuk gambaran sistem penuh).

## Stack

- **Next.js** (App Router, TypeScript, Tailwind) — landing page + API route
- **Supabase** (free tier, Postgres) — simpan data pendaftaran
- **Meta Conversions API** + **Meta Pixel** — tracking lead dari iklan Facebook/Instagram
- **GA4 Measurement Protocol** + **gtag.js** — tracking lead untuk Google Analytics/Ads

## Setup

### 1. Supabase

1. Buat 1 project percuma di [supabase.com](https://supabase.com) (guna 1 project je untuk seluruh sistem Minda Optima — tak perlu project berasingan untuk setiap feature).
2. Buka **SQL Editor**, run `supabase/schema.sql` (buat table `registrations`).
3. Dapatkan `SUPABASE_URL` dan `service_role` key dari **Project Settings > API**.

### 2. Meta (Facebook/Instagram) Conversions API

1. Buka **Events Manager** > pilih Pixel anda (atau buat baru).
2. **Settings > Conversions API** > generate access token.
3. Catat Pixel ID dan access token.

### 3. Google (GA4 + Google Ads)

1. GA4: **Admin > Data Streams** > catat Measurement ID (`G-XXXXXXX`).
2. GA4: **Admin > Data Streams > Measurement Protocol API secrets** > buat secret baru.
3. Google Ads (kalau nak conversion tracking Google Ads juga): catat Conversion ID (`AW-XXXXXXXXXX`).

### 4. Environment variables

Salin `.env.example` ke `.env.local` dan isi semua nilai. **Jangan commit `.env.local`.**

### 5. Jalankan secara local

```bash
npm install
npm run dev
```

Buka http://localhost:3000 — borang akan terus live.

### 6. Deploy

Deploy ke [Vercel](https://vercel.com) (free tier pun cukup untuk start):

```bash
npx vercel
```

Masukkan semua environment variables dari `.env.example` dalam Vercel
project settings (Settings > Environment Variables).

## Cara attribution/tracking berfungsi

- Bila borang dihantar, API route (`src/app/api/register/route.ts`):
  1. Simpan data ke table `registrations` dalam Supabase.
  2. Hantar event `Lead` ke Meta Conversions API (server-side, lebih reliable dari pixel browser sahaja).
  3. Hantar event `generate_lead` ke GA4 Measurement Protocol.
  4. Browser juga fire pixel/gtag event yang sama (client-side, redundant untuk reliability).
- `event_id` yang sama digunakan untuk server-side dan client-side event supaya Meta/Google boleh dedupe (tak double count).
- UTM parameters, `fbclid`, `gclid` di-capture dari URL borang supaya setiap lead boleh di-trace balik ke iklan/campaign asal — simpan dalam table `registrations`.

## Apa yang perlu disesuaikan

- `src/lib/branches.ts` — tukar ke senarai cawangan sebenar Minda Optima.
- Borang (`src/app/page.tsx`) — tambah/kurangkan field ikut keperluan sebenar.
- Warna/branding dalam `src/app/globals.css` dan `page.tsx`.
