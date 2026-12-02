-- Minda Optima: student registration leads
-- Run this once in the Supabase SQL editor (free tier project).

create table if not exists public.registrations (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),

  -- parent / guardian
  parent_name text not null,
  parent_phone text not null,
  parent_email text,

  -- child
  child_name text not null,
  child_dob date,
  child_age smallint,

  -- programme
  branch text not null,
  preferred_program text,
  preferred_schedule text,
  notes text,

  -- marketing attribution (so leads can be matched back to the ad)
  source text,              -- e.g. 'facebook', 'google', 'organic'
  utm_source text,
  utm_medium text,
  utm_campaign text,
  utm_content text,
  utm_term text,
  fbclid text,
  gclid text,
  landing_url text,

  -- dedupe / event tracking
  event_id uuid not null default gen_random_uuid(),
  meta_capi_status text,     -- 'sent' | 'failed' | null
  ga4_status text,           -- 'sent' | 'failed' | null

  status text not null default 'new'  -- 'new' | 'contacted' | 'enrolled' | 'rejected'
);

alter table public.registrations enable row level security;

-- Only the server (service role key, used in the API route) can write.
-- No public read/write policy is created on purpose: the service role key
-- bypasses RLS, and anon/public clients should never touch this table directly.

create index if not exists registrations_created_at_idx on public.registrations (created_at desc);
create index if not exists registrations_branch_idx on public.registrations (branch);
