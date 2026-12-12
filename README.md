# Luma

Personal dashboard (goals, work, finance, self development, habits, notes) as an installable web app.
Data syncs between devices through your own free Supabase project and keeps working offline.

## Setup (once)

1. **Supabase**: create a free project at supabase.com.
   - SQL Editor → New query → paste `supabase.sql` → Run.
   - Project Settings → API → copy the **Project URL** and the **anon public** key.
2. **GitHub Pages**: this repo → Settings → Pages → Source: *Deploy from a branch* → Branch `main`, folder `/ (root)` → Save.
   After a minute the app is live at `https://<your-username>.github.io/luma-dashboard/`.
3. **Supabase redirect**: Authentication → URL Configuration → set Site URL to the address above.
4. Open the app, tap your avatar (or the status pill), paste the URL and key, then create an account.
   Confirm the email, come back and sign in. Use the same email on every device.

## Install on iPhone

Open the app address in Safari → Share → Add to Home Screen. It opens full screen, like an app.

## Notes

- The anon key is meant to be public; row level security keeps each person's data private.
- Changes made offline wait on the device and sync when you are back online.
- After editing files, change `V` in `sw.js` so installed copies update.
