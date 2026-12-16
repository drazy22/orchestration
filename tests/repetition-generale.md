# Répétition générale — compte rendu

Dernière mise à jour : 16/12/2026, nuit (Claude). À compléter par Gazzy ce soir avec les temps réels en ligne.

## 1. Ce qui a été testé, avec la preuve

| # | Test | Où | Résultat | Preuve observée |
|---|---|---|---|---|
| 1 | `tests/test_score.py` | cloud | **47/47 passés** | `47 passed in 0.05s` |
| 2 | Score des 6 carnets d'entrée | cloud | conforme | A 61,5 À RETRAVAILLER · B 84 GO · C 76,5 GO · D 77 GO · piège 55 **STOP** · traiteur 70 À RETRAVAILLER |
| 3 | `cout_douleur.py` exemple D et B | cloud | conforme | 325 €/mois, ×6,6 · 180 €/mois, ×7,2 |
| 4 | Template A `/health` + accueil public | local (wrangler dev 4.173.1) | vu | `{"ok": true, "base": "ok"}`, HTTP 200, page inconnue 404 |
| 5 | Template B : identité (raccourci local) | local | vu | `/api/moi` → email de test, `dev: true` |
| 6 | Template C : tâche planifiée | local | vu | `/__scheduled` puis `/health` montre `dernier_passage_planifie` |
| 7 | Template D : sans code | local | vu | HTTP 302 vers `/acces` |
| 8 | Template D : mauvais code | local | vu | HTTP 401 |
| 9 | Template D : bon code | local | vu | HTTP 303 + cookie, puis accueil 200 |
| 10 | Template D : cookie falsifié | local | vu | HTTP 401 |
| 11 | Template D : limite de tentatives | local | vu | 5e essai → HTTP 429 |
| 12 | Template D : isolation des données | local | vu | brouillon d'une autre session invisible ; validation → 404 |
| 13 | Page de téléchargement : mauvais code | local | vu | HTTP 401 |
| 14 | Page de téléchargement : sans consentement | local | vu | HTTP 400 |
| 15 | Page de téléchargement : bon code | local | vu | liens signés affichés, ligne D1 avec email, consentement exact, formation |
| 16 | Lien de téléchargement | local | vu | HTTP 200, `pack-complet.zip` 80 fichiers ; lien falsifié → 403 ; compteur de téléchargements = 1 |
| 17 | `build-pack.sh` | cloud | vu | 16 zips au format « dossier en haut », plugin `pack-complet.zip` (52 Ko) |
| 18 | `smoke_test.sh` (A public, D code) | local | vu | 3/3 et 4/4 vus |
| 19 | Avis prêts déployé en ligne | https://avis-prets.growthist.workers.dev (16/12, 08 h UTC) | vu | D1 `avis-prets` + KV créés, migration 0001 ✅, `wrangler deploy` depuis l'environnement cloud via network secret |
| 20 | Avis prêts `/health` en ligne | navigateur | vu | `ok: true`, base ok, kv ok, CODE_ACCES_HASH et COOKIE_SECRET « rempli », ia « workers-ai (secours) » |
| 21 | Avis prêts : sans code / mauvais code / bon code | navigateur (fetch) | vu | API sans cookie → 401 « code d'accès requis » ; page → redirection ; mauvais code → 401 « Code incorrect. » ; bon code → 303 + cookie |
| 23 | Template B « conges-8 » en ligne | https://conges-8.growthist.workers.dev | vu | base ok ; sans Access : `/api/moi` → 403 « Accès réservé », accueil 403 ; `/health` ok:false car Access pas réglé (attendu) |
| 24 | Template C « rappel-rdv » en ligne | https://rappel-rdv.growthist.workers.dev | vu | `/health` ok:true, base ok, accueil public affiché, page inconnue 404 ; tâche planifiée pas encore passée |
| 22 | Avis prêts : génération IA réelle | navigateur | vu | avis « pizza froide, 40 min » → réponse en français, statut `a_valider`, quota 17 restants ; Valider → `valide` |

## 2. Ce qui n'a PAS été testé (et pourquoi)

| Test | Statut | Cause | Qui, quand |
|---|---|---|---|
| Déploiement en ligne de l'exemple A | non fait | B et C en ligne (tests 23-24) ; A est l'exemple « À RETRAVAILLER », pas utile en ligne | — |
| Page de téléchargement en ligne + Turnstile réel | non fait | même cause ; Turnstile non testable en local (désactivé en dev uniquement) | idem |
| Cloudflare Access réel (email non autorisé refusé) | non fait | demande une application Zero Trust sur le compte | Gazzy ce soir |
| Appel IA réel avec **Claude** | non fait | pas de clé API Anthropic ; Workers AI réel, lui, est vu (test 22) | Gazzy si clé API |
| Orchestrateur de bout en bout sur les 4 carnets dans Claude Code | **non fait** | dépend du déploiement ; durée et quota à mesurer | Gazzy ce soir (checklist) |
| Installation du plugin dans claude.ai avec un compte neuf | non fait | pas d'accès à un compte Claude de test depuis cette session | Gazzy ce soir |
| Network secret Cloudflare + Wrangler dans un environnement cloud | **vu, avec 1 piège** | marche avec `CLOUDFLARE_API_TOKEN=factice` + `CLOUDFLARE_ACCOUNT_ID` ; mais l'envoi des assets échoue (incident 6) | — |
| Mobile (375 px) | non fait | pas de navigateur dans cette session | Gazzy ce soir, sur téléphone |
| Consommation sur un plan Pro | non mesuré | — | Gazzy ce soir |

## 3. Incidents de la nuit
1. **Token Cloudflare collé dans le chat** : utilisable seulement en lecture. À révoquer après la formation.
2. **`api.cloudflare.com` bloqué** par défaut dans l'environnement cloud : ajouté à la liste autorisée (approuvé). Les participants auront le même blocage : le network secret sur cet hôte le lève.
3. **Wrangler en local avec le binding IA** (template D) : `wrangler dev` refuse de démarrer sans connexion Cloudflare. Pour tester en local sans compte, retirer le binding `ai` (fait pour le test 12).
4. **Nom interdit dans le brief** : le skill `scanner-go-nogo` s'appelle `verdict-go-nogo` (« Scanner » figure dans les noms interdits).
5. **Création du dépôt GitHub** refusée depuis cette session (accès limité aux dépôts déjà reliés).

6. **Network secret + Workers Assets** : `wrangler deploy` échoue en `401` sur `/workers/assets/upload` (le proxy remplace le jeton d'envoi propre aux assets par le jeton API). D1, KV, secrets et l'envoi du Worker passent. Parade : `wrangler.sans-assets.jsonc` + `src/sans_assets.js` (page embarquée dans le Worker). Les participants en cloud auront le même problème sur les templates qui servent `public/`.
7. **Modèle Workers AI retiré** : `@cf/meta/llama-3.1-8b-instruct` renvoie l'erreur 5028 (retiré le 30/05/2026). Remplacé par `@cf/meta/llama-3.3-70b-instruct-fp8-fast` dans la démo et le template D (`MODELE_SECOURS`).
8. **workers.dev injoignable depuis l'environnement cloud** (hôte non autorisé) : les preuves en ligne ont été faites depuis le navigateur.

## 4. Temps réels (à remplir ce soir)
| Étape de l'orchestrateur | A | B | C | D |
|---|---|---|---|---|
| 0-3 Discuter (approche → verdict) | | | | |
| 5 Dossier de build | | | | |
| 6-8 Build + accès + QA | | | | |
| 9 Déploiement | | | | |
| Total | | | | |
| % du quota utilisé | | | | |
