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

## 2. Ce qui n'a PAS été testé (et pourquoi)

| Test | Statut | Cause | Qui, quand |
|---|---|---|---|
| Déploiement en ligne des 4 exemples (liens qui s'ouvrent) | **non fait** | token Cloudflare fourni en lecture seule ; aucun sous-domaine workers.dev sur le compte | Claude dès réception d'un token avec écriture, sinon Gazzy ce soir |
| Page de téléchargement en ligne + Turnstile réel | non fait | même cause ; Turnstile non testable en local (désactivé en dev uniquement) | idem |
| Cloudflare Access réel (email non autorisé refusé) | non fait | demande une application Zero Trust sur le compte | Gazzy ce soir |
| Appel IA réel (Claude ou Workers AI) | non fait | pas de clé API Anthropic ; Workers AI demande un compte connecté même en local | après déploiement |
| Orchestrateur de bout en bout sur les 4 carnets dans Claude Code | **non fait** | dépend du déploiement ; durée et quota à mesurer | Gazzy ce soir (checklist) |
| Installation du plugin dans claude.ai avec un compte neuf | non fait | pas d'accès à un compte Claude de test depuis cette session | Gazzy ce soir |
| Network secret Cloudflare + Wrangler dans un environnement cloud | non fait | à confirmer : Wrangler peut exiger `CLOUDFLARE_API_TOKEN` même quand le proxy ajoute l'en-tête | Gazzy ce soir, c'est le point le plus risqué du bloc 3 |
| Mobile (375 px) | non fait | pas de navigateur dans cette session | Gazzy ce soir, sur téléphone |
| Consommation sur un plan Pro | non mesuré | — | Gazzy ce soir |

## 3. Incidents de la nuit
1. **Token Cloudflare collé dans le chat** : utilisable seulement en lecture. À révoquer après la formation.
2. **`api.cloudflare.com` bloqué** par défaut dans l'environnement cloud : ajouté à la liste autorisée (approuvé). Les participants auront le même blocage : le network secret sur cet hôte le lève.
3. **Wrangler en local avec le binding IA** (template D) : `wrangler dev` refuse de démarrer sans connexion Cloudflare. Pour tester en local sans compte, retirer le binding `ai` (fait pour le test 12).
4. **Nom interdit dans le brief** : le skill `scanner-go-nogo` s'appelle `verdict-go-nogo` (« Scanner » figure dans les noms interdits).
5. **Création du dépôt GitHub** refusée depuis cette session (accès limité aux dépôts déjà reliés).

## 4. Temps réels (à remplir ce soir)
| Étape de l'orchestrateur | A | B | C | D |
|---|---|---|---|---|
| 0-3 Discuter (approche → verdict) | | | | |
| 5 Dossier de build | | | | |
| 6-8 Build + accès + QA | | | | |
| 9 Déploiement | | | | |
| Total | | | | |
| % du quota utilisé | | | | |
