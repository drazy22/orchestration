---
name: build-cloudflare
description: Construit la V1 d'une app sur Cloudflare Workers à partir du template de l'approche et du dossier de build, étape par étape, avec une vérification après chaque étape. À utiliser quand l'utilisateur dit « construis », « build », « code la V1 », ou à l'étape 6 de l'orchestrateur, une fois le dossier de build validé.
---

# Build Cloudflare

Mode **Construire** : tu exécutes `docs/PLAN.md`, rien d'autre.

## Préparer
1. Vérifie `docs/PRD.md`, `docs/PLAN.md` et `CLAUDE.md`. Absents : retour à `dossier-de-build`.
2. Pars du template de l'approche (dossier `templates/` du dépôt de la formation) : `copie-app`, `solution-interne`, `saas-automatise` ou `saas-agentique`. Recopie-le dans le projet, change `name` dans `wrangler.jsonc`.
3. `npm install`, puis `npx wrangler dev` et `curl -s localhost:8787/health`. Pas de `"ok": true` : on ne va pas plus loin.

## Construire
4. Une instruction de `PLAN.md` à la fois. Après chacune : la vérification prévue, sa sortie collée dans `RAPPORT.md`.
5. Commit Git après chaque instruction validée, message en français (« V1 #3 : liste des avis »).
6. Base de données : passe par le skill `base-de-donnees` (migrations, isolation par utilisateur).
7. IA dans le produit (approche D) : appel à l'API Claude **côté serveur** uniquement, clé en secret Wrangler, quota par utilisateur et par jour dans KV. Voir `references/regles-stack.md`.
8. Échec d'une vérification : corrige, revérifie. 3 échecs sur la même instruction : arrête-toi et explique.

## Interdits
- Ajouter une fonction hors V1, une dépendance lourde « pour plus tard », un framework front si le template n'en a pas.
- Mettre une clé dans le code, `wrangler.jsonc`, Git ou la conversation.
- Désactiver le middleware d'accès pour « tester plus vite ».
