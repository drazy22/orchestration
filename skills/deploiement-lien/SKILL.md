---
name: deploiement-lien
description: Déploie l'app sur Cloudflare, vérifie /health en ligne, et rend le lien de test avec son mode d'accès, en s'arrêtant avant tout passage en public. À utiliser quand l'utilisateur dit « déploie », « mets en ligne », « donne-moi le lien », ou à l'étape 9 de l'orchestrateur.
---

# Déploiement et lien

1. Pré-requis : `tests-qa` sans échec, `acces-securite` cochée. Sinon, on ne déploie pas.
2. Connexion Cloudflare : `npx wrangler whoami`. Non connecté : donne la marche à suivre (`references/connexion-cloudflare.md`). **Ne demande jamais le token dans la conversation.**
3. Base et secrets en ligne :
   ```bash
   npx wrangler d1 migrations apply DB --remote
   npx wrangler secret list        # noms seulement
   ```
   Un secret manquant : donne la commande `npx wrangler secret put NOM` à taper par le participant.
4. Déploie : `npx wrangler deploy`. Récupère l'URL affichée.
5. Vérifie en ligne : `curl -s <url>/health` doit répondre `"ok": true`, puis relance `smoke_test.sh` du skill `tests-qa` sur l'URL en ligne avec le bon mode.
6. **POINT DE CONTRÔLE** : si le mode est **public**, arrête-toi et demande un « oui » explicite avant de déployer. Privé ou code : continue.
7. Rends le lien, le mode d'accès (le code se communique à part), et mets à jour la section 10 du carnet (lien, base, mode, date du test).

Toute dépense (domaine payant, plan payant) : **point de contrôle**, jamais de décision seul.
