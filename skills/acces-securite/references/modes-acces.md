# Les 3 modes d'accès

## Public
Tout le monde voit l'app. Obligatoire avant : Turnstile sur les formulaires, pages légales, Web Analytics. **Point de contrôle humain** avant de passer en public.

## Privé par email (Cloudflare Access)
1. Tableau de bord Cloudflare > Zero Trust > Access > Applications > ajouter une application « self-hosted » sur le nom d'hôte du Worker (par ex. `conges.mondomaine.workers.dev` ou un domaine perso).
2. Politique : action « Allow », règle « Emails » avec la liste des adresses autorisées. Méthode de connexion : code à usage unique par email.
3. Récupère le « Application Audience (AUD) Tag » et le nom de l'équipe (`<equipe>.cloudflareaccess.com`).
4. Dans le Worker : `ACCESS_EQUIPE` et `ACCESS_AUD` en variables. Le template vérifie la signature du jeton `Cf-Access-Jwt-Assertion` : un appel qui contourne Access est refusé (403).
5. Preuve : navigation privée avec un email non autorisé → refus de Cloudflare ; `curl` direct sans jeton → 403.

L'interface Zero Trust change souvent : suivre la doc Cloudflare du jour si un menu a bougé.

## Code d'accès (bêta)
1. Choisis un code (au moins 10 caractères). Calcule son empreinte : `printf '%s' 'LE-CODE' | sha256sum`.
2. `npx wrangler secret put CODE_ACCES_HASH` (l'empreinte) et `npx wrangler secret put COOKIE_SECRET` (une longue chaîne aléatoire : `openssl rand -hex 32`).
3. Le code se communique **à part** (message privé), jamais dans le carnet ni le rapport.
4. Preuve : mauvais code → 401 ; bon code → cookie posé, accès à l'app ; sans cookie → redirection vers la page de code.
