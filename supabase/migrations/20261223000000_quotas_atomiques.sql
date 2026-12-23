-- Audit de robustesse du 23/12/2026 : la limite de 60 réponses par 10 minutes et de 2 000 réponses par audit
-- reposait sur un comptage dans la politique RLS, sans verrou : 70 dépôts simultanés passaient tous.
-- Un déclencheur prend un verrou par questionnaire (pg_advisory_xact_lock) avant de compter : les dépôts d'un même
-- questionnaire sont traités l'un après l'autre et la limite est exacte. La politique RLS reste inchangée
-- (questionnaire ouvert et non expiré).

create or replace function public.limiter_reponses() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  perform pg_advisory_xact_lock(hashtextextended('reponses:' || new.audit_code, 0));
  if (select count(*) from public.reponses_usagers r
      where r.audit_code = new.audit_code and r.recue_le > now() - interval '10 minutes') >= 60 then
    raise exception 'Trop de réponses en peu de temps : réessayez dans quelques minutes.' using errcode = '42501';
  end if;
  if (select count(*) from public.reponses_usagers r where r.audit_code = new.audit_code) >= 2000 then
    raise exception 'Ce questionnaire a atteint le nombre maximal de réponses.' using errcode = '42501';
  end if;
  return new;
end
$$;
revoke all on function public.limiter_reponses() from public;

drop trigger if exists reponses_limite on public.reponses_usagers;
create trigger reponses_limite before insert on public.reponses_usagers
  for each row execute function public.limiter_reponses();
