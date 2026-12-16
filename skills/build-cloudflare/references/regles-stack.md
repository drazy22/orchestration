# Stack Cloudflare de référence

| Besoin | Par défaut | Alternative | Règle |
|---|---|---|---|
| Héberger | Workers avec assets statiques | Pages | Cloudflare oriente les nouveaux projets vers Workers (Pages reste supporté). Vérifier la doc au moment du build. |
| Code | GitHub privé | — | Toujours |
| Données | D1 (SQLite) | Supabase | Supabase si comptes multi-rôles, temps réel ou règles par ligne complexes |
| Fichiers | R2 | — | Uploads, exports |
| Réglages, quotas | KV | D1 | Quotas IA par utilisateur et par jour |
| Accès privé | Cloudflare Access (code à usage unique par email) | — | Approche B, données sensibles |
| Accès par code | Middleware : hash du code en secret, cookie signé, expiration | — | Bêta privée, démo |
| Anti-robot | Turnstile | — | Tout formulaire public |
| IA | API Claude côté serveur, clé en secret Wrangler | Workers AI | Jamais de clé côté navigateur |
| Paiement | Stripe mode test | — | Webhook vérifié côté serveur |
| Emails | Resend ou équivalent | — | Domaine vérifié avant tout envoi réel |
| Mesure | Cloudflare Web Analytics | PostHog | Avant d'ouvrir au public |

Secrets : `npx wrangler secret put NOM` en ligne ; `.dev.vars` en local (ignoré par Git) ; `.dev.vars.example` sans valeurs dans Git.
