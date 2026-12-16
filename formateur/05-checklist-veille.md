# Checklist de la veille (ce soir)

Coche au fur et à mesure. Note les temps réels dans `tests/repetition-generale.md`.

## Comptes et accès (à faire en premier)
- [ ] Cloudflare : ouvrir une fois **Workers & Pages** (crée le sous-domaine workers.dev)
- [ ] Token Cloudflare avec écriture (modèle « Edit Cloudflare Workers » + D1 Edit + Workers KV Edit), ajouté en **network secret** sur `api.cloudflare.com` dans l'environnement claude.ai/code. **Révoquer le token collé dans le chat le 16/12.**
- [ ] Dans une session Claude Code cloud : `npx wrangler whoami` répond avec ton compte. Si Wrangler exige `CLOUDFLARE_API_TOKEN` : tester une valeur factice (le proxy ajoute le vrai token). Noter ce qui marche : c'est ce que tu diras aux participants.
- [ ] Dépôt GitHub privé `formation-orchestrateur` créé, contenu du dossier poussé (voir README)

## Pack et page de téléchargement
- [ ] `bash distribution/build-pack.sh` → 16 zips + `pack-complet.zip`
- [ ] Déployer la page de téléchargement (README, section « Distribution »), Turnstile réglé, code de la formation choisi
- [ ] Ouvrir la page en navigation privée : bon code accepté, mauvais code refusé, case de consentement obligatoire, ligne visible dans D1
- [ ] Installer le pack **par l'adresse GitHub**, avec un compte Claude neuf, comme un participant : Personnaliser > Plugins > Ajouter > Ajouter une marketplace > `drazy22/orchestration`. Vérifier que le dépôt est **public**. Plan B : `pack-complet.zip` depuis la page de téléchargement
- [ ] P-0 liste 16 skills

## Les 4 exemples de bout en bout
- [ ] Passer A, B, C, D dans l'orchestrateur (P-6), noter le temps de chaque étape
- [ ] A doit prendre **À RETRAVAILLER** et proposer les 3 options. S'il construit sans demander : corriger le SKILL.md
- [ ] B : lien privé ; un email non autorisé est refusé par Access ; `curl` sans jeton → 403
- [ ] C : lien public ; la tâche planifiée tourne (`/health` montre le dernier passage)
- [ ] D : lien avec code ; mauvais code → 401 ; bon code → accès ; brouillon d'IA généré et validé
- [ ] Ouvrir chaque lien **sur téléphone, en navigation privée**
- [ ] Garder les 4 liens déployés : c'est le plan B de demain

## Consommation
- [ ] Une session complète (exemple D, de l'étape 0 à 10) tient-elle dans un plan **Pro** ? Noter le % de quota utilisé.
- [ ] Sinon : la piste courte (orchestrateur sans recherche web) est prête dans `prompts-a-copier.md`

## Volontaires « pièges »
- [ ] STOP : `tests/exemples/piege-stop-creativite.json` (consultant « IA créative »)
- [ ] À RETRAVAILLER : `tests/exemples/piege-retravailler-traiteur.json` (capacité à payer = intuition)

## Envoi aux participants
- [ ] Envoyer `participants/00-avant-la-session.md` + le lien de la page de téléchargement + le code
- [ ] Demander à chacun de te renvoyer la réponse de `wrangler whoami` **avant** la session
