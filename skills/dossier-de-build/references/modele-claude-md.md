# CLAUDE.md — [nom du projet]

## Stack
Cloudflare Workers (assets statiques) · D1 · [KV] · [R2] · GitHub privé.

## Commandes
- Local : `npx wrangler dev`
- Migrations : `npx wrangler d1 migrations apply DB --local` puis `--remote`
- Déploiement : `npx wrangler deploy`
- Santé : `curl <url>/health`

## Règles
1. Construire **uniquement** ce qui est dans docs/PRD.md (V1). Le reste va dans « Plus tard ».
2. Aucun secret dans le code, dans Git ou dans la conversation. `npx wrangler secret put NOM`. `.dev.vars` est ignoré par Git.
3. Ne jamais toucher au middleware d'accès sans le retester (un essai qui passe, un essai refusé).
4. Chaque étape se termine par une vérification observable notée dans RAPPORT.md.
5. Données de test inventées. Aucune donnée réelle.
