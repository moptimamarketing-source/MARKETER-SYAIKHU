# Minda Optima Link Hub

A self-hosted "link in bio" page (like Linktree), branded for Minda Optima,
with built-in click tracking per link.

## What it does

- `/` — the public link hub page visitors see.
- `/r/[slug]` — every link on the page actually points here first. It logs
  the click (timestamp, referrer, user agent, a hashed IP) then redirects
  to the real destination.
- `/dashboard` — a simple analytics view: clicks per link, last 7 days,
  last 30 days, and total.

All link content and click data live in a database managed with Prisma.

## Getting started (local dev)

```bash
npm install
cp .env.example .env
npm run db:push
npm run db:seed
npm run dev
```

Then open `http://localhost:3000` for the link hub and
`http://localhost:3000/dashboard` for analytics.

## Managing links

Edit `prisma/seed.ts` (slug, title, destination URL, icon, order) and
re-run `npm run db:seed` — it upserts, so existing slugs get updated.
For day-to-day editing without redeploying, you can also open
`npm run db:studio` (Prisma Studio) and edit the `Link` table directly.

## Deploying to production

The dev setup uses SQLite (a local file), which is fine locally but
**will not persist** on serverless hosts like Vercel (each request can run
in a fresh, ephemeral filesystem). Before deploying:

1. Create a persistent Postgres database (e.g. [Neon](https://neon.tech),
   [Supabase](https://supabase.com), or Railway — all have free tiers).
2. In `prisma/schema.prisma`, change:
   ```prisma
   datasource db {
     provider = "postgresql"
     url      = env("DATABASE_URL")
   }
   ```
3. Set `DATABASE_URL` to the Postgres connection string in your hosting
   provider's environment variables (never commit it).
4. Run `npx prisma db push` once against that database, then
   `npm run db:seed`.
5. Deploy (e.g. `vercel`).

## Privacy note

Click tracking never stores a visitor's raw IP address — only a one-way
SHA-256 hash truncated to 16 hex characters (`lib/hash.ts`), kept only to
roughly distinguish repeat visits, not identify anyone.
