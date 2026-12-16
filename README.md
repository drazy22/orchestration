# Module 4 — Développer avec l'IA
## De l'idée à l'app en ligne, pilotée par un orchestrateur

Formation live de 3 heures. Auteur et formateur : Gazzy (Ghazi Mejaat), Growthist / Vixeo Training.
Suite des modules 1 (fondations agents), 2 (brain) et 3 (skills et orchestration).

## Par où commencer (Gazzy)
1. `formateur/05-checklist-veille.md` : ce que tu fais ce soir, dans l'ordre.
2. `formateur/01-deroule-minute.md` et `02-script-formateur.md` : la session.
3. `formateur/04-demo-live.md` : les deux démos et leurs plans B.
4. `tests/repetition-generale.md` : ce qui a été testé, ce qui ne l'a pas été.

## Contenu
| Dossier | Quoi |
|---|---|
| `formateur/` | déroulé, script, corrigés, démos, checklist de la veille, plan des écrans |
| `participants/` | avant la session, cahier d'exercices, prompts, modèle de carnet, 4 carnets d'exemple |
| `skills/` | les 16 skills du pack (un dossier par skill) ; `existants/` pour tes skills perso |
| `templates/` | 4 squelettes d'apps Cloudflare Workers (A copie d'app, B interne, C automatisé, D agentique) |
| `presentation/` | le deck PowerPoint de la session (25 slides, notes formateur) et sa source |
| `demo/avis-prets/` | le projet test construit à partir du template D (V1 complète) |
| `distribution/` | page de téléchargement (Worker) et `build-pack.sh` |
| `tests/` | `test_score.py` (47 tests) + exemples d'entrée du score + compte rendu |

## Commandes
```bash
python3 -m pytest tests/ -q             # tests du score et du coût de la douleur
bash distribution/build-pack.sh         # 16 zips + pack-complet.zip (plugin) + starter/.claude/skills
python3 skills/verdict-go-nogo/scripts/score.py tests/exemples/D-saas-agentique.json --md
```

## Installer le pack
- **Claude (web, desktop)** : `dist/pack-complet.zip` en un seul envoi, via Personnaliser > Plugins > Ajouter > Importer un plugin. Exécution de code activée dans Réglages > Capacités. Si ton interface montre encore Personnaliser > Skills : un zip par skill (`dist/skills/`).
- **Claude Code (cloud)** : les skills chargés dans tes réglages Claude se synchronisent dans Claude Code (même compte). Plus sûr pour une session cloud : copier `dist/starter/.claude/skills/` dans le dépôt du participant (les skills de projet sont lus au démarrage).
- Format vérifié dans la doc Claude le 16/12/2026 : le zip doit contenir le **dossier** du skill (`mon-skill/SKILL.md`), et le nom du dossier doit être égal au champ `name`.

## Déployer un template
```bash
cd templates/saas-agentique
npm install
npx wrangler d1 create saas-agentique          # copier l'id dans wrangler.jsonc
npx wrangler kv namespace create KV            # idem
npx wrangler d1 migrations apply DB --remote
npx wrangler secret put CODE_ACCES_HASH        # printf '%s' 'TON-CODE' | sha256sum
npx wrangler secret put COOKIE_SECRET          # openssl rand -hex 32
npx wrangler deploy
curl -s https://<nom>.<sous-domaine>.workers.dev/health
```

## Distribution (page de téléchargement)
```bash
cd distribution/worker && npm install
npx wrangler d1 create pack-formation && npx wrangler kv namespace create KV && npx wrangler r2 bucket create pack-formation
# copier les id dans wrangler.jsonc, renseigner EMAIL_FORMATEUR et TURNSTILE_SITEKEY
npx wrangler d1 migrations apply DB --remote
npx wrangler secret put CODE_FORMATION_HASH    # printf '%s' 'CODE_FORMATION' | sha256sum
npx wrangler secret put LIEN_SECRET            # openssl rand -hex 32
npx wrangler secret put TURNSTILE_SECRET       # depuis Cloudflare > Turnstile
npx wrangler secret put RESEND_API_KEY         # optionnel : sans lui, pas d'email, les liens s'affichent quand même
npx wrangler deploy
cd ../.. && bash distribution/build-pack.sh --envoyer
```
`CODE_FORMATION` et `EMAIL_FORMATEUR` ne sont jamais écrits en dur : le code n'existe qu'en empreinte (secret), l'email est une variable.

## Dépôt GitHub privé
Cette session n'a pas pu créer le dépôt (accès GitHub limité aux dépôts déjà reliés). Sur github.com : New repository > `formation-orchestrateur` > **Private** > Create, puis relie-le à ton projet Claude et demande à Claude d'y pousser ce dossier.

## Règles de droits
Aucun texte, nom, exemple ou grille repris des formations achetées. Les règles de méthode (règle des 3 fois, niveaux de preuve, test des réponses) sont réécrites. Le skill de score s'appelle `verdict-go-nogo`.

## Secrets
Jamais dans le code, Git ou une conversation. `wrangler secret put`, `.dev.vars` ignoré par Git, `.dev.vars.example` sans valeurs.
