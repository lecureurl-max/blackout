-- BLACKOUT : suppression du compte depuis l'appli (obligatoire pour l'App Store).
-- À coller une fois dans Supabase > SQL Editor > New query, puis « Run ».
-- La fonction n'efface que le compte de la personne connectée qui l'appelle.

create or replace function public.delete_my_account() returns void
language plpgsql security definer set search_path = public, auth as $$
declare u uuid := auth.uid();
begin
  if u is null then raise exception 'not signed in'; end if;
  if to_regclass('public.scores') is not null then execute 'delete from public.scores where uid = $1' using u; end if;
  if to_regclass('public.saves') is not null then execute 'delete from public.saves where uid = $1' using u; end if;
  -- players, friendships, messages et reports sont effacés avec le compte (on delete cascade)
  delete from auth.users where id = u;
end $$;

revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
