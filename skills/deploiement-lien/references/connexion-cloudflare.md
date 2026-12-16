# Connecter Claude Code à Cloudflare (sans terminal chez soi)

Claude Code dans le cloud ne peut pas ouvrir la fenêtre de connexion `wrangler login`. On utilise un **token API**.

1. Cloudflare > My Profile > API Tokens > Create Token > modèle « Edit Cloudflare Workers ». Ajoute la permission D1 (Edit) si elle n'y est pas. Copie le token (il ne s'affiche qu'une fois).
2. Sur claude.ai/code : ouvre l'environnement cloud > Network secrets > Add secret :
   - Allowed websites : `api.cloudflare.com`
   - En-tête : `Authorization`, préfixe `Bearer`, valeur : le token.
3. Variables d'environnement de l'environnement (pas secrètes) : `CLOUDFLARE_ACCOUNT_ID=<ton id de compte>`.
4. Nouvelle session, puis : `npx wrangler whoami`.

À vérifier la veille par le formateur : Wrangler refuse parfois de démarrer sans `CLOUDFLARE_API_TOKEN` dans l'environnement, même si le proxy ajoute l'en-tête. Contournement à tester : variable `CLOUDFLARE_API_TOKEN=remplace-par-le-proxy` (une valeur factice, le vrai token est ajouté par le proxy). Si ça ne marche pas : mettre le vrai token en variable d'environnement (moins sûr : lisible par quiconque utilise l'environnement) et le révoquer après la formation.
