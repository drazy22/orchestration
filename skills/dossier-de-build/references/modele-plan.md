# PLAN — instructions numérotées

Chaque ligne : une action, une vérification que n'importe qui peut observer.

| # | Instruction | Vérification |
|---|---|---|
| 1 | Copier le template de l'approche | `npx wrangler dev` puis `curl localhost:8787/health` → `"ok": true` |
| 2 | Créer la base D1 et appliquer la migration | `npx wrangler d1 migrations apply DB --local` sans erreur |
| 3 | Fonction 1 : … | test qui passe / capture |
| … | | |
| n | Déployer | `curl https://…/health` → 200 |
