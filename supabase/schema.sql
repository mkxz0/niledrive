-- NileDrive Properties: Phase 1 secure schema
create extension if not exists pgcrypto;

create table if not exists public.property_listings (
  id uuid primary key default gen_random_uuid(),
  listing_type text not null check (listing_type in ('sale','rent')),
  property_type text not null check (property_type in ('apartment','villa','house','land','shop','office','building','other')),
  advertiser_role text not null check (advertiser_role in ('owner','authorized','broker','company')),
  title text not null check (char_length(title) between 5 and 120),
  location text not null check (char_length(location) between 3 and 180),
  price numeric(15,2) not null check (price > 0),
  currency text not null default 'EGP' check (currency = 'EGP'),
  area_sqm numeric(10,2) not null check (area_sqm > 0),
  bedrooms integer check (bedrooms between 0 and 100),
  bathrooms integer check (bathrooms between 0 and 100),
  floor text,
  finishing text,
  description text check (char_length(coalesce(description,'')) <= 3000),
  contact_name text not null check (char_length(contact_name) between 2 and 100),
  contact_phone text not null check (char_length(contact_phone) between 7 and 30),
  status text not null default 'pending' check (status in ('pending','approved','rejected','paused')),
  moderation_note text,
  reviewed_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.property_photos (
  id uuid primary key default gen_random_uuid(),
  listing_id uuid not null references public.property_listings(id) on delete cascade,
  storage_path text not null unique,
  original_name text,
  mime_type text not null check (mime_type like 'image/%'),
  size_bytes bigint not null check (size_bytes between 1 and 10485760),
  created_at timestamptz not null default now()
);

create index if not exists property_listings_status_created_idx
  on public.property_listings(status, created_at desc);
create index if not exists property_listings_location_idx
  on public.property_listings(location);
create index if not exists property_photos_listing_idx
  on public.property_photos(listing_id);

create or replace function public.is_pending_listing(p_id text)
returns boolean language sql stable security definer
set search_path = public
as $
  select exists (select 1 from public.property_listings where id::text = p_id and status = 'pending');
$;

grant execute on function public.is_pending_listing(text) to anon, authenticated;

create or replace function public.is_niledrive_admin()
returns boolean language sql stable security definer
set search_path = public
as $$
  select coalesce((auth.jwt() -> 'app_metadata' ->> 'role') = 'admin', false);
$$;

alter table public.property_listings enable row level security;
alter table public.property_photos enable row level security;

drop policy if exists "Public can submit pending listings" on public.property_listings;
create policy "Public can submit pending listings"
on public.property_listings for insert to anon, authenticated
with check (status = 'pending' and moderation_note is null and reviewed_at is null);

drop policy if exists "Public can read approved listings" on public.property_listings;
create policy "Public can read approved listings"
on public.property_listings for select to anon, authenticated
using (status = 'approved');

drop policy if exists "Admins manage all listings" on public.property_listings;
create policy "Admins manage all listings"
on public.property_listings for all to authenticated
using (public.is_niledrive_admin())
with check (public.is_niledrive_admin());

drop policy if exists "Public can attach photos to pending listings" on public.property_photos;
create policy "Public can attach photos to pending listings"
on public.property_photos for insert to anon, authenticated
with check (
  public.is_pending_listing(listing_id::text)
  and storage_path like 'submissions/' || listing_id::text || '/%'
);

drop policy if exists "Admins manage listing photos" on public.property_photos;
create policy "Admins manage listing photos"
on public.property_photos for all to authenticated
using (public.is_niledrive_admin())
with check (public.is_niledrive_admin());

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('property-submissions','property-submissions',false,10485760,
        array['image/jpeg','image/png','image/webp'])
on conflict (id) do update set public=false, file_size_limit=10485760,
  allowed_mime_types=array['image/jpeg','image/png','image/webp'];

drop policy if exists "Public upload listing photos" on storage.objects;
create policy "Public upload listing photos"
on storage.objects for insert to anon, authenticated
with check (
  bucket_id = 'property-submissions'
  and (storage.foldername(name))[1] = 'submissions'
  and public.is_pending_listing((storage.foldername(name))[2])
);

drop policy if exists "Admins read listing photos" on storage.objects;
create policy "Admins read listing photos"
on storage.objects for select to authenticated
using (bucket_id = 'property-submissions' and public.is_niledrive_admin());

drop policy if exists "Admins update listing photos" on storage.objects;
create policy "Admins update listing photos"
on storage.objects for update to authenticated
using (bucket_id = 'property-submissions' and public.is_niledrive_admin())
with check (bucket_id = 'property-submissions' and public.is_niledrive_admin());

drop policy if exists "Admins delete listing photos" on storage.objects;
create policy "Admins delete listing photos"
on storage.objects for delete to authenticated
using (bucket_id = 'property-submissions' and public.is_niledrive_admin());

-- Set the user's app_metadata.role to "admin" from Supabase Dashboard only.
-- Never expose the service_role key in this repository or browser code.
