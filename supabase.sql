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
