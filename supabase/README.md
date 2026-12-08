# NileDrive Properties — Phase 1 setup

## Selected product rules
- All property categories across Egypt; sale and rent.
- Every new listing is inserted as `pending`; publication requires an admin approval.
- Standard listings are free.
- Arabic and English UI.

## 1. Create Supabase project
Create a project at https://supabase.com. Keep the database password private.

## 2. Install the database schema
Open **SQL Editor** in Supabase and run the complete file `supabase/schema.sql`.

This creates:
- `property_listings` and `property_photos`
- Row Level Security policies
- A private `property-submissions` Storage bucket (10 MB per image)
- Admin-only moderation and photo access

## 3. Create the admin account
In Supabase **Authentication → Users**, create/invite your own account.
In Supabase SQL Editor, replace the email and run this one-time statement:

```sql
update auth.users
set raw_app_meta_data = coalesce(raw_app_meta_data, '{}'::jsonb) || '{"role":"admin"}'::jsonb
where email = 'YOUR_ADMIN_EMAIL';
```

The required JWT claim is `app_metadata.role = admin`. Do not use user-editable `user_metadata` for authorization. Sign out and back in after changing the claim. The service role key must remain server-side and must never be committed.

## 4. Connect the static site
Copy `assets/js/supabase-config.example.js` to `assets/js/supabase-config.js` and set:
- Project URL
- Publishable/anon key

The publishable/anon key is intended for browser use only because RLS enforces access. Never add a service_role key.

## 5. Deploy
Commit the config file and wait for the GitHub Pages workflow to finish.
- Submission page: `/properties.html` and `/ar/properties.html`
- Admin page: `/admin.html`

## Security model
- Public visitors can create pending listings and upload images to a private bucket.
- Public visitors cannot approve, edit, delete, or read pending listings/photos.
- Only authenticated users with `app_metadata.role = admin` can moderate listings and access submitted photos.
- Approval is an explicit admin action; no listing is published automatically.

## Phase 1 boundary
The admin panel provides sign-in, pending queue, approve/reject/pause and basic editing/deletion. Public searchable listing cards and full listing detail pages are Phase 2. Do not treat the service as live until the Supabase project is configured, SQL is applied, an admin is provisioned, and the production flow is tested.
