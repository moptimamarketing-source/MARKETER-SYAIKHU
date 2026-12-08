-- Minda Optima: jadual lead untuk landing page Pantas Baca.
-- Jalankan sekali di Supabase: SQL Editor > New query > tampal > Run.
--
-- Keselamatan:
--  * Halaman guna anon key (public). Anon HANYA boleh menambah baris (insert).
--  * Anon tidak boleh membaca, mengubah atau memadam. Data hanya boleh dilihat melalui dashboard Supabase.
--  * Jangan letak service_role key dalam index.html.

create table if not exists public.leads (
  id               uuid primary key,                       -- dijana oleh halaman, juga dihantar sebagai eventID Meta Pixel
  created_at       timestamptz not null default now(),
  lead_code        text not null check (char_length(lead_code) between 4 and 12),  -- kod pendek dalam mesej WhatsApp
  parent_name      text not null check (char_length(parent_name) between 2 and 100),
  child_age        text not null check (char_length(child_age) between 1 and 60),
  reading_level    text not null check (char_length(reading_level) between 1 and 120),
  class_mode       text not null check (class_mode in ('fizikal', 'online')),
  branch_id        text check (branch_id is null or char_length(branch_id) <= 60),
  branch_name      text check (branch_name is null or char_length(branch_name) <= 100),
  notes            text check (notes is null or char_length(notes) <= 1000),
  page_variant     text check (page_variant in ('umum', 'darjah1')),
  ad_ref           text check (ad_ref is null or char_length(ad_ref) <= 200),
  utm_source       text check (utm_source is null or char_length(utm_source) <= 100),
  utm_medium       text check (utm_medium is null or char_length(utm_medium) <= 100),
  utm_campaign     text check (utm_campaign is null or char_length(utm_campaign) <= 100),
  utm_content      text check (utm_content is null or char_length(utm_content) <= 100),
  referrer         text check (referrer is null or char_length(referrer) <= 200),
  page_path        text check (page_path is null or char_length(page_path) <= 200),
  user_agent       text check (user_agent is null or char_length(user_agent) <= 300),
  consent_version  text check (consent_version is null or char_length(consent_version) <= 40),
  is_test          boolean not null default false,         -- true jika dihantar dengan ?debug=1

  -- Diisi oleh pasukan di dashboard, bukan oleh halaman:
  status             text not null default 'form_submitted'
                     check (status in ('form_submitted', 'message_received', 'booked', 'intro_attended', 'enrolled', 'not_suitable', 'lost')),
  status_updated_at  timestamptz,
  team_notes         text
);

create index if not exists leads_created_idx  on public.leads (created_at desc);
create index if not exists leads_campaign_idx on public.leads (utm_campaign, utm_content);
create index if not exists leads_code_idx     on public.leads (lead_code);

-- Rekod masa apabila pasukan menukar status
create or replace function public.leads_touch() returns trigger
language plpgsql as $$
begin
  if new.status is distinct from old.status then
    new.status_updated_at := now();
  end if;
  return new;
end $$;

drop trigger if exists leads_touch on public.leads;
create trigger leads_touch before update on public.leads
  for each row execute function public.leads_touch();

-- Row Level Security: anon hanya boleh insert
alter table public.leads enable row level security;
revoke all on public.leads from anon, authenticated;
grant insert on public.leads to anon;

drop policy if exists "anon boleh tambah lead" on public.leads;
create policy "anon boleh tambah lead" on public.leads
  for insert to anon
  with check (status = 'form_submitted' and team_notes is null and status_updated_at is null);

-- Ujian pantas selepas menjalankan skrip (di SQL Editor, sebagai pemilik projek):
--   select count(*) from public.leads;
--   select lead_code, parent_name, branch_name, utm_campaign, is_test, created_at from public.leads order by created_at desc limit 20;
--   delete from public.leads where is_test;   -- buang data ujian sebelum iklan bermula
