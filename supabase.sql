-- Tabelle für die Spielstände. Jede Person sieht und ändert nur ihren eigenen.
create table if not exists public.saves (
  user_id uuid primary key references auth.users on delete cascade,
  data jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.saves enable row level security;
create policy "eigenen Spielstand lesen" on public.saves for select to authenticated using ((select auth.uid()) = user_id);
create policy "eigenen Spielstand anlegen" on public.saves for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "eigenen Spielstand ändern" on public.saves for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

-- Zugriff für angemeldete Personen (bei neuen Projekten nötig)
grant select, insert, update on public.saves to authenticated;

-- Bestenlisten (Schritt 7). Alle dürfen lesen, jede Person schreibt nur ihre eigene Zeile.
create table if not exists public.scores (
  user_id uuid primary key references auth.users on delete cascade,
  name text not null default 'Spieler' check (char_length(name) <= 12),
  dex int not null default 0 check (dex between 0 and 200),
  turm int not null default 0 check (turm between 0 and 10000),
  turm_w int not null default 0 check (turm_w between 0 and 10000),
  week text not null default '',
  ach int not null default 0 check (ach between 0 and 200),
  updated_at timestamptz not null default now()
);
alter table public.scores enable row level security;
create policy "Bestenliste lesen" on public.scores for select to anon, authenticated using (true);
create policy "eigene Zeile anlegen" on public.scores for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "eigene Zeile ändern" on public.scores for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
grant select on public.scores to anon, authenticated;
grant insert, update on public.scores to authenticated;

-- Grösster Fang (Plan 2, Schritt 6). Kann jederzeit ausgeführt werden.
alter table public.scores add column if not exists fish int not null default 0 check (fish between 0 and 1000);

-- Weitere Spielstände je Konto (v227). Der bisherige Spielstand in "saves" bleibt unberührt. Kann gefahrlos mehrmals ausgeführt werden.
create table if not exists public.save_slots (
  user_id uuid not null references auth.users on delete cascade,
  slot text not null check (slot ~ '^s[a-z0-9]{1,12}$'),
  data jsonb not null,
  updated_at timestamptz not null default now(),
  primary key (user_id, slot)
);
alter table public.save_slots enable row level security;
drop policy if exists "eigene Spielstände" on public.save_slots;
create policy "eigene Spielstände" on public.save_slots for all to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
grant select, insert, update, delete on public.save_slots to authenticated;
