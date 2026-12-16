# CLAUDE.md — SaaS automatisé

Template de l'approche **C** · mode d'accès par défaut : **public + comptes**.

## Commandes
- Installer : `npm install`
- Local : `cp .dev.vars.example .dev.vars` (remplir), `npm run db:local`, puis `npx wrangler dev`
- Santé : `curl -s localhost:8787/health`
- Base en ligne : `npx wrangler d1 create <nom>` (copier l'id dans wrangler.jsonc), puis `npm run db:remote`
- Déployer : `npx wrangler deploy`

## Secrets attendus
- aucun

Commande : `npx wrangler secret put NOM`. Jamais dans le code, Git ou la conversation. `/health` affiche seulement « rempli / vide ».

## Règles
1. Construire uniquement la V1 de docs/PRD.md.
2. Toute donnée utilisateur porte une colonne `proprietaire`, et chaque requête filtre dessus côté serveur.
3. Requêtes SQL préparées (`prepare().bind()`).
4. Ne pas toucher au middleware d'accès sans retester un essai accepté et un essai refusé.
5. Chaque étape finit par une vérification observable notée dans RAPPORT.md.

## Spécifique à ce template
- Les crons Cloudflare sont en heure UTC : 7 h UTC = 8 h à Paris en hiver, 9 h en été.
- Emails réels seulement avec un domaine vérifié chez Resend. Avant : mode test.
- Pas d'IA au cœur : des règles et des tâches planifiées.
