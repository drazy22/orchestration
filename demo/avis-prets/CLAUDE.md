# CLAUDE.md — Avis prêts (projet test du module 4, issu du template saas-agentique)

Template de l'approche **D** · mode d'accès par défaut : **code d'accès (bêta)**.

## Commandes
- Installer : `npm install`
- Local : `cp .dev.vars.example .dev.vars` (remplir), `npm run db:local`, puis `npx wrangler dev`
- Santé : `curl -s localhost:8787/health`
- Base en ligne : `npx wrangler d1 create <nom>` (copier l'id dans wrangler.jsonc), puis `npm run db:remote`
- Déployer : `npx wrangler deploy` (depuis un environnement cloud avec network secret : `npx wrangler deploy -c wrangler.sans-assets.jsonc`, cf. tests/repetition-generale.md incident 6)
- En ligne : https://avis-prets.growthist.workers.dev

## Secrets attendus
- `CODE_ACCES_HASH`
- `COOKIE_SECRET`
- `ANTHROPIC_API_KEY`

Commande : `npx wrangler secret put NOM`. Jamais dans le code, Git ou la conversation. `/health` affiche seulement « rempli / vide ».

## Règles
1. Construire uniquement la V1 de docs/PRD.md.
2. Toute donnée utilisateur porte une colonne `proprietaire`, et chaque requête filtre dessus côté serveur.
3. Requêtes SQL préparées (`prepare().bind()`).
4. Ne pas toucher au middleware d'accès sans retester un essai accepté et un essai refusé.
5. Chaque étape finit par une vérification observable notée dans RAPPORT.md.

## Spécifique à ce template
- L'IA est appelée côté serveur seulement (`/api/brouillon`). Quota par session et par jour dans KV (`QUOTA_IA_JOUR`).
- `MODELE_IA` dans wrangler.jsonc : vérifier l'identifiant du modèle dans la doc Anthropic le jour du build.
- L'agent ne publie rien : il crée un brouillon `a_valider`, l'humain le passe en `valide`.
- Plafond de dépense mensuel à régler dans la console de l'API avant la bêta.
- Limite : 5 essais de code par IP toutes les 15 minutes.
