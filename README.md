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
Ce dépôt est une **marketplace de plugins** (`.claude-plugin/marketplace.json`, nom `growthist-formation`). Le plugin `formation-orchestrateur` est le dépôt lui-même (`source: "./"`, manifeste `.claude-plugin/plugin.json`) et charge les 16 dossiers de `skills/`.
- **Claude (web, desktop)** : Personnaliser > Plugins > Ajouter > Ajouter une marketplace > `drazy22/orchestration`, puis ajouter « Formation — De l'idée à l'app en ligne ». Exécution de code activée dans Réglages > Capacités. Le plugin suit le compte : Cowork et Claude Code l'ont aussi.
- **Claude Code** : `/plugin marketplace add drazy22/orchestration` puis `/plugin install formation-orchestrateur@growthist-formation` (en une ligne depuis v2.1.275 : `/plugin install formation-orchestrateur --marketplace drazy22/orchestration`).
- **Le dépôt doit rester public** pour que les participants puissent l'ajouter. En privé, seuls ceux qui ont accès au dépôt sur GitHub peuvent l'ajouter.
- **Pas de `version`** dans `plugin.json` exprès : les participants suivent les commits de `main`. Ne pas en ajouter, sinon une correction poussée sans changer la version n'arrive chez personne.
- **Plan B** : `dist/pack-complet.zip` (`build-pack.sh`), via Personnaliser > Plugins > Ajouter > Importer un plugin. Ne pas installer les deux.
- Vérifier après une modification : `claude plugin validate .`
- Mise à jour côté participant : Claude Code `claude plugin marketplace update growthist-formation && claude plugin update formation-orchestrateur@growthist-formation` ; claude.ai : Gérer les marketplaces > Rechercher des mises à jour.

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
