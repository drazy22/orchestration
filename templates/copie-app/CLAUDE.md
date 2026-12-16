# CLAUDE.md — Copie d'app

Template de l'approche **A** · mode d'accès par défaut : **public + comptes**.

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
- Comptes : lien magique par email (Resend) à construire en V1 si le PRD le demande. Table `comptes` prête.
- Interdit : nom, textes, visuels ou code de l'app de référence.
