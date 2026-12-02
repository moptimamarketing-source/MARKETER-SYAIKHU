# Minda Optima Link Hub

A self-hosted "link in bio" page (like Linktree), branded for Minda Optima,
with built-in click tracking per link, a staff-only analytics dashboard,
and an admin panel to manage links without touching code.

## What it does

- `/` — the public link hub page visitors see. No login required.
- `/r/[slug]` — every link on the page actually points here first. It logs
  the click (timestamp, referrer, user agent, a hashed IP) then redirects
  to the real destination.
- `/login` — staff login.
- `/dashboard` — **staff-only** analytics: clicks per link, filterable by
  3/7/14/30 days, this month, last month, a specific month, a custom date
  range, or all-time ("Maksimum"). Requires login.
- `/admin` — **admin-only**: add, edit, reorder, activate/deactivate, and
  delete links. Requires an ADMIN account (STAFF accounts can view
  `/dashboard` but not `/admin`).

All link content, click data, and staff accounts live in a database
managed with Prisma.

## Getting started (local dev)

```bash
npm install
cp .env.example .env
```

Edit `.env`:
- `AUTH_SECRET` — generate one with
  `node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"`
- `ADMIN_EMAIL` / `ADMIN_PASSWORD` — your first admin login (only used the
  first time you seed).

```bash
npm run db:push
npm run db:seed
npm run dev
```

Then open `http://localhost:3000` for the public link hub,
`http://localhost:3000/login` to sign in, and from there
`/dashboard` (analytics) or `/admin` (manage links).

## Managing links

Day-to-day, admins manage links themselves at `/admin` — no code or
redeploy needed. `prisma/seed.ts` is only for the initial example links
and is safe to re-run (it upserts by slug).

## Managing staff accounts

The first account comes from `ADMIN_EMAIL` / `ADMIN_PASSWORD` in `.env`
via `npm run db:seed`. To add more staff or admins afterwards:

```bash
npm run create-user -- someone@mindaoptima.com "their-password" STAFF
npm run create-user -- another-admin@mindaoptima.com "their-password" ADMIN
```

(Omit the role, or pass anything other than `ADMIN`, to create a STAFF
account — STAFF can view `/dashboard` but not `/admin`.)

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
3. Set these as environment variables on your hosting provider (never
   commit them): `DATABASE_URL` (Postgres connection string), `AUTH_SECRET`,
   `ADMIN_EMAIL`, `ADMIN_PASSWORD`.
4. Run `npx prisma db push` once against that database, then
   `npm run db:seed` to create the first admin and example links.
5. Deploy (e.g. `vercel`).

## Security & privacy notes

- Click tracking never stores a visitor's raw IP address — only a
  one-way SHA-256 hash truncated to 16 hex characters (`lib/hash.ts`),
  kept only to roughly distinguish repeat visits, not identify anyone.
- Staff sessions are a signed, httpOnly cookie (JWT via `jose`), verified
  on every request to `/dashboard` and `/admin` by `proxy.ts`. Passwords
  are hashed with scrypt (`lib/password.ts`) — never stored in plain text.
- Change `ADMIN_PASSWORD` to something strong before deploying, and treat
  `AUTH_SECRET` like any other secret.

## Branding

Colors are currently a placeholder palette (`app/globals.css`, the
`:root` variables) and the avatar is a plain "MO" initial. Swap in the
real Minda Optima logo and brand colors once available.
