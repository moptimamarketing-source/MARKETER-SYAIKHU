# Minda Optima Link Hub

A self-hosted "link in bio" page (like Linktree), branded for Minda Optima,
with built-in click tracking per link, a staff-only analytics dashboard,
and an admin panel to manage links without touching code.

## What it does

- `/` — the public link hub page visitors see. No login required.
- `/r/[slug]` — every link on the page actually points here first. It logs
  the click (timestamp, referrer, user agent, a hashed IP) then redirects
  to the real destination.
- `/login` — staff login with a single shared password (no accounts/emails).
- `/dashboard` — analytics: clicks per link, filterable by 3/7/14/30 days,
  this month, last month, a specific month, a custom date range, or
  all-time ("Maksimum").
- `/admin` — add, edit, reorder, activate/deactivate, and delete links.

Both `/dashboard` and `/admin` require the same staff login.

Link content and click data live in a Postgres database (Supabase)
managed with Prisma.

## Getting started

1. Copy `.env.example` to `.env` and fill in:
   - `DATABASE_URL` — your Supabase Postgres connection string (use the
     "Transaction pooler" one, port 6543).
   - `AUTH_SECRET` — generate with
     `node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"`
   - `STAFF_PASSWORD` — the shared password staff use to log in.
2. Create the tables: open your Supabase project → **SQL Editor** → paste
   the contents of `prisma/setup.sql` → run it once. (This container's
   network can't reach Postgres directly, so this step can't be automated
   from here — see "Why a SQL file?" below.)
3. Install and run:
   ```bash
   npm install
   npm run db:seed   # adds example links
   npm run dev
   ```
4. Open `http://localhost:3000` for the public link hub, `/login` to sign
   in, then `/dashboard` or `/admin`.

### Why a SQL file instead of `prisma db push`?

`prisma db push`/`migrate` need a direct Postgres (TCP) connection, which
isn't reachable from this sandboxed environment. `prisma/setup.sql` was
generated once with `npx prisma migrate diff --from-empty --to-schema-datamodel prisma/schema.prisma --script`
(no DB connection needed) and checked in so it can be run manually in the
Supabase SQL Editor. If your own machine or CI *can* reach the database
directly, you can just run `npm run db:push` instead and skip the SQL file.

## Managing links

Admins manage links themselves at `/admin` — no code or redeploy needed.
`prisma/seed.ts` is only for the initial example links and is safe to
re-run (it upserts by slug).

## Staff access

There are no individual accounts — every staff member uses the same
`STAFF_PASSWORD` to log in at `/login`, which unlocks both `/dashboard`
and `/admin`. To change it, update `STAFF_PASSWORD` wherever the app is
deployed (and tell staff the new password) — everyone's existing login
session stays valid until it expires (7 days) or they log out.

## Deploying to production (e.g. Vercel)

1. Push this repo to GitHub (already done) and import it in Vercel.
2. Set environment variables in Vercel: `DATABASE_URL`, `AUTH_SECRET`,
   `STAFF_PASSWORD` (same values as your `.env`, or rotate them for prod).
3. Deploy. Since the tables were already created via `prisma/setup.sql`,
   no extra migration step is needed at deploy time.
4. Visit `/admin` on the live URL to add your real links.

## Security & privacy notes

- Click tracking never stores a visitor's raw IP address — only a
  one-way SHA-256 hash truncated to 16 hex characters (`lib/hash.ts`),
  kept only to roughly distinguish repeat visits, not identify anyone.
- Staff sessions are a signed, httpOnly cookie (JWT via `jose`), verified
  on every request to `/dashboard` and `/admin` by `proxy.ts`.
  `STAFF_PASSWORD` is compared with a constant-time hash comparison
  (`lib/password.ts`), not stored anywhere in the database.
- Treat `STAFF_PASSWORD`, `AUTH_SECRET`, and `DATABASE_URL` as secrets —
  never commit them (`.env` is gitignored).

## Branding

Colors are currently a placeholder palette (`app/globals.css`, the
`:root` variables) and the avatar is a plain "MO" initial. Swap in the
real Minda Optima logo and brand colors once available.
