---
name: base-de-donnees
description: Choisit D1 ou Supabase selon des règles fixes, écrit le schéma et les migrations, et isole les données de chaque utilisateur. À utiliser quand l'utilisateur dit « base de données », « schéma », « tables », « D1 ou Supabase », ou pendant l'étape 6 de l'orchestrateur.
---

# Base de données

1. **Choix** (pas d'avis, une règle) : D1 par défaut. Supabase **seulement** si au moins un : comptes avec plusieurs rôles, temps réel, règles d'accès par ligne complexes. Écris la règle appliquée dans le carnet (section 11).
2. **Schéma** : une table par objet de la V1, pas plus. Chaque table de données utilisateur a une colonne `proprietaire` (id ou email) **non nulle**.
3. **Migrations** : fichiers numérotés dans `migrations/` (`0002_….sql`). Jamais de modification à la main en production.
   ```bash
   npx wrangler d1 migrations create DB nom_court
   npx wrangler d1 migrations apply DB --local
   npx wrangler d1 migrations apply DB --remote   # seulement après le point de contrôle V1
   ```
4. **Isolation** : chaque requête qui lit ou écrit une donnée utilisateur filtre par `proprietaire = ?` avec la valeur venue de l'accès (cookie signé ou en-tête Cloudflare Access), **jamais** d'un paramètre envoyé par le navigateur.
5. **Preuve** : un test avec deux comptes, A ne voit pas les données de B (noté dans `RAPPORT-QA.md`).
6. Requêtes toujours préparées (`prepare(...).bind(...)`), jamais de texte concaténé.
