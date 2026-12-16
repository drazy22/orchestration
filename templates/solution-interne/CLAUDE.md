# CLAUDE.md — Solution interne

Template de l'approche **B** · mode d'accès par défaut : **privé par email (Cloudflare Access)**.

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
- Le Worker refuse (403) toute requête sans jeton Cloudflare Access valide, même si quelqu'un contourne Access.
- Variables à régler dans wrangler.jsonc : `ACCESS_EQUIPE`, `ACCESS_AUD`, `GERANT_EMAILS` (liste séparée par des virgules).
- Mise en place d'Access : voir le skill acces-securite, references/modes-acces.md.
- RGPD : données de salariés = données personnelles. Base légale (intérêt légitime / obligation légale), durée de conservation et information des salariés à écrire avant usage réel.
