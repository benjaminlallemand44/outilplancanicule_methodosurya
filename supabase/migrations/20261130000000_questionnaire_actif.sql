-- Vérification d'un lien de questionnaire dès son ouverture (page du répondant, sans compte).
-- Répond seulement oui ou non pour un code donné : l'audit existe, son questionnaire est ouvert et non expiré.
-- Ne révèle rien d'autre (ni nom, ni contenu) ; les codes sont tirés au hasard (16 caractères hexadécimaux).
create or replace function public.questionnaire_actif(p_code text)
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (select 1 from public.audits a
                 where a.code = p_code and a.questionnaire_ouvert and a.questionnaire_expire_le > now());
$$;
revoke all on function public.questionnaire_actif(text) from public;
grant execute on function public.questionnaire_actif(text) to anon, authenticated;
