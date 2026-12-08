# NileDrive Properties — buyer-first and AI pre-screening

1. Create a Supabase project and keep its database password private.
2. Run all of `supabase/schema.sql` in Supabase SQL Editor. It adds AI report fields, RLS policies and a private photo bucket. Public visitors can read only approved listings and photos.
3. Deploy `supabase/functions/moderate-listing/index.ts` as the Edge Function `moderate-listing`.
4. Add `OPENAI_API_KEY` as a Supabase Edge Function secret. Supabase supplies `SUPABASE_URL` and `SUPABASE_SERVICE_ROLE_KEY` to Edge Functions; if your deployment requires manual configuration, set service-role only in Supabase secrets. Optional `OPENAI_MODERATION_MODEL` defaults to `gpt-6.2-astra`.
5. Create the admin user in Supabase Authentication and run this once after replacing the email:
```sql
update auth.users set raw_app_meta_data=coalesce(raw_app_meta_data,'{}'::jsonb)||'{"role":"admin"}'::jsonb where email='YOUR_ADMIN_EMAIL';
```
Sign out and in again to refresh the JWT.
6. Set `assets/js/supabase-config.js` to the project URL and public anon/publishable key. Never put OpenAI or service-role keys in website files.
7. Test submission, AI report, manual approval and public buyer display.

AI screening checks completeness, consistency, obvious spam and relevance of photos. It cannot prove ownership, verify identity/title deeds, establish legal status or reliably determine market value. It never approves or publishes. If AI is unavailable, the listing stays pending for manual review. Add CAPTCHA/rate limits and phone verification before scaling public submissions.
