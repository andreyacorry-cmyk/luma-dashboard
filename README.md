# Luma

Dashboard pribadi (goals, work, finance, self development, habits, notes) yang dipasang sebagai app di PC dan iPhone.
Data tersinkron langsung antar perangkat lewat Supabase, dan app tetap bisa dipakai offline.

Alamat app: https://andreyacorry-cmyk.github.io/luma-dashboard/

## Siapkan sekali

1. Buat project gratis di https://supabase.com.
2. SQL Editor > New query > tempel isi `supabase.sql` > Run.
3. Authentication > URL Configuration > isi Site URL dengan alamat app di atas.
4. Project Settings > API: salin Project URL dan kunci **anon public** (atau **publishable**) ke `config.js`.
   Jangan pernah memakai kunci `service_role` atau `secret`.
5. Unggah semua file ke repo ini (branch `main`).
6. Buka app, ketuk avatar, pilih **Create account**, lalu konfirmasi lewat email.
7. Setelah akun Anda jadi, matikan pendaftaran baru di Supabase: Authentication > Sign In / Providers > Allow new users to sign up.

## Pasang

- **PC (Edge/Chrome)**: buka alamat app, klik ikon *Install app* di kolom alamat.
- **iPhone (Safari)**: buka alamat app > Share > Add to Home Screen. Buka dari ikon itu, lalu masuk di sana.
- Masuk dengan email yang sama di kedua perangkat.

## Catatan

- Perubahan saat offline menunggu di perangkat dan terkirim ketika online lagi.
- Jika item yang sama diubah di dua perangkat sekaligus, versi yang terakhir terkirim yang dipakai.
- Setelah mengubah file, naikkan `V` di `sw.js` supaya app yang terpasang ikut diperbarui.
## Luma Studio

Folder `studio/` berisi **Luma's Notes Studio** (app studio Instagram), dipindahkan dari Claude artifact.

Alamat: https://andreyacorry-cmyk.github.io/luma-dashboard/studio/

- Centang, catatan, dan pengaturan disimpan di browser perangkat yang dipakai, tidak tersinkron antar perangkat.
- Data Instagram dibaca dari `studio/live.json`. File ini diperbarui tiap jam oleh GitHub Actions (`.github/workflows/instagram.yml`, gratis untuk repo publik) lewat Composio.
  Perlu secret `COMPOSIO_API_KEY` di Settings > Secrets and variables > Actions.
- Tombol "Ask Claude to update" hanya jalan di dalam Claude.
