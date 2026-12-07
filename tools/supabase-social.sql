-- BLACKOUT · Social : profils publics, amis, messages, signalements
-- Seuls les joueurs avec un compte e-mail (pas les invités) peuvent ajouter des amis et écrire.

create table if not exists public.players (
  uid uuid primary key default auth.uid() references auth.users on delete cascade,
  name text not null default 'Joueur' check (char_length(name) <= 20),
  color int not null default 0 check (color between 0 and 5),
  lvl int not null default 1 check (lvl between 1 and 200),
  code text not null unique check (code ~ '^[A-Z0-9]{4}-[A-Z0-9]{4}$'),
  status text not null default '' check (char_length(status) <= 40),
  seen_at timestamptz not null default now()
);
alter table public.players enable row level security;
drop policy if exists "players lisibles" on public.players;
create policy "players lisibles" on public.players for select to authenticated using (true);
drop policy if exists "player créé par lui-même" on public.players;
create policy "player créé par lui-même" on public.players for insert to authenticated with check (auth.uid() = uid);
drop policy if exists "player modifié par lui-même" on public.players;
create policy "player modifié par lui-même" on public.players for update to authenticated using (auth.uid() = uid) with check (auth.uid() = uid);

create table if not exists public.friendships (
  a uuid not null references auth.users on delete cascade,
  b uuid not null references auth.users on delete cascade,
  requester uuid not null references auth.users on delete cascade,
  status text not null default 'pending' check (status in ('pending','accepted','blocked')),
  blocked_by uuid,
  created_at timestamptz not null default now(),
  primary key (a, b),
  check (a < b)
);
alter table public.friendships enable row level security;
drop policy if exists "amitiés visibles par les deux" on public.friendships;
create policy "amitiés visibles par les deux" on public.friendships for select to authenticated using (auth.uid() in (a, b));
drop policy if exists "demande d'ami" on public.friendships;
create policy "demande d'ami" on public.friendships for insert to authenticated
  with check (auth.uid() = requester and auth.uid() in (a, b) and status = 'pending' and coalesce((auth.jwt()->>'is_anonymous')::boolean, false) = false);
drop policy if exists "réponse à une demande" on public.friendships;
create policy "réponse à une demande" on public.friendships for update to authenticated
  using (auth.uid() in (a, b) and (status <> 'blocked' or blocked_by = auth.uid()))
  with check (auth.uid() in (a, b) and (status <> 'accepted' or requester <> auth.uid()) and (status <> 'blocked' or blocked_by = auth.uid()));
drop policy if exists "retirer un ami" on public.friendships;
create policy "retirer un ami" on public.friendships for delete to authenticated
  using (auth.uid() in (a, b) and (status <> 'blocked' or blocked_by = auth.uid()));

create table if not exists public.messages (
  id bigint generated always as identity primary key,
  sender uuid not null default auth.uid() references auth.users on delete cascade,
  receiver uuid not null references auth.users on delete cascade,
  body text not null check (char_length(body) between 1 and 300),
  kind text not null default 'text' check (kind in ('text','invite')),
  created_at timestamptz not null default now(),
  read_at timestamptz
);
create index if not exists messages_receiver on public.messages (receiver, created_at desc);
create index if not exists messages_sender on public.messages (sender, created_at desc);
alter table public.messages enable row level security;
drop policy if exists "messages visibles par les deux" on public.messages;
create policy "messages visibles par les deux" on public.messages for select to authenticated using (auth.uid() in (sender, receiver));
drop policy if exists "écrire seulement à ses amis" on public.messages;
create policy "écrire seulement à ses amis" on public.messages for insert to authenticated
  with check (sender = auth.uid() and coalesce((auth.jwt()->>'is_anonymous')::boolean, false) = false
    and exists (select 1 from public.friendships f where f.a = least(sender, receiver) and f.b = greatest(sender, receiver) and f.status = 'accepted'));

-- pas plus de 30 messages par minute
create or replace function public.messages_limit() returns trigger language plpgsql as $$
begin
  if (select count(*) from public.messages where sender = new.sender and created_at > now() - interval '1 minute') >= 30 then
    raise exception 'trop de messages';
  end if;
  return new;
end $$;
drop trigger if exists messages_limit on public.messages;
create trigger messages_limit before insert on public.messages for each row execute function public.messages_limit();

-- marquer comme lus les messages reçus d'un ami
create or replace function public.mark_read(p_other uuid) returns void language sql security definer set search_path = public as $$
  update public.messages set read_at = now() where receiver = auth.uid() and sender = p_other and read_at is null;
$$;
revoke all on function public.mark_read(uuid) from public;
grant execute on function public.mark_read(uuid) to authenticated;

create table if not exists public.reports (
  id bigint generated always as identity primary key,
  reporter uuid not null default auth.uid() references auth.users on delete cascade,
  reported uuid not null,
  reason text not null default '' check (char_length(reason) <= 200),
  created_at timestamptz not null default now()
);
alter table public.reports enable row level security;
drop policy if exists "signaler" on public.reports;
create policy "signaler" on public.reports for insert to authenticated with check (reporter = auth.uid());

-- messages et demandes en direct
do $$ begin
  begin alter publication supabase_realtime add table public.messages; exception when others then null; end;
  begin alter publication supabase_realtime add table public.friendships; exception when others then null; end;
end $$;
