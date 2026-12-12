-- Run this in Supabase: SQL Editor -> New query -> paste -> Run. Safe to run again.
create table if not exists public.items (
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  id text not null,
  kind text not null,
  data jsonb not null default '{}'::jsonb,
  created bigint,
  updated_at timestamptz not null default now(),
  primary key (user_id, id)
);

-- Each person can only see and change their own rows.
alter table public.items enable row level security;
drop policy if exists "own rows" on public.items;
create policy "own rows" on public.items
  for all using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- Live updates between your phone and computer.
alter table public.items replica identity full;
do $$ begin
  alter publication supabase_realtime add table public.items;
exception when duplicate_object then null;
end $$;
