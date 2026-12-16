# Avant la session — Module 4 « Développer avec l'IA »

Compte 45 minutes, **la veille au plus tard**. Sans ces réglages, tu passeras la session à regarder les autres construire.

## Ce qu'il te faut

| Quoi | Pourquoi | Coût |
|---|---|---|
| Un compte Claude payant (Pro minimum, Max conseillé) | Claude Code dans le cloud, sans rien installer | ton abonnement |
| Un compte GitHub | Le code de ton app y est rangé | gratuit |
| Un compte Cloudflare | Héberger ton app, sa base, son accès | gratuit pour la formation |
| Un téléphone | Tester ton lien comme un vrai utilisateur | — |

Tu n'as **pas besoin** de terminal sur ton ordinateur. Tout passe par le navigateur.

**Abonnement Pro seulement ?** Tu as moins de quota. Pendant le bloc 3, lance l'orchestrateur **sans recherche web** (dis-lui « sans recherche web, je te donne mes preuves ») et garde un seul projet.

**Ton abonnement Claude n'est pas une clé API.** Si ton app appelle l'IA (approche D), il faut une clé de la console Anthropic (payante à l'usage). Sans clé, l'app de démonstration utilise une IA gratuite de Cloudflare.

## Étape 1 — Installer le pack de skills (5 min)

Le pack est un plugin, rangé dans le dépôt GitHub **drazy22/orchestration**. Tu l'ajoutes par son adresse, pas de fichier à télécharger. Bonus : quand Gazzy corrige un skill, tu reçois la correction.

**Dans Claude (web ou application de bureau)**
1. **Réglages > Capacités** : active **Exécution de code et création de fichiers**. Les skills en ont besoin.
2. Va sur **claude.ai/customize/plugins** (menu **Personnaliser > Plugins**, ou **Plugins** dans la barre de gauche selon ta version).
3. **Ajouter > Ajouter une marketplace** (*Add marketplace*), colle : `drazy22/orchestration` et valide.
4. Dans la liste qui apparaît, ouvre **Formation — De l'idée à l'app en ligne** et clique **Ajouter**.

Le plugin est enregistré sur ton compte : il est aussi disponible dans Cowork et dans Claude Code, sans le réinstaller.

**Dans Claude Code (terminal ou claude.ai/code), si tu préfères** : tape dans la session

```
/plugin marketplace add drazy22/orchestration
/plugin install formation-orchestrateur@growthist-formation
```

puis `/reload-plugins`. Pas de clé SSH GitHub sur ta machine et l'installation échoue ? Relance Claude Code avec `CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1`.

**Mettre à jour le pack** (quand Gazzy annonce une correction) :
- Claude web ou appli : **Personnaliser > Plugins > Ajouter > Gérer les marketplaces**, menu de `growthist-formation` > **Rechercher des mises à jour** (*Check for updates*). Tu peux aussi activer **Synchroniser automatiquement**.
- Claude Code : `claude plugin marketplace update growthist-formation` puis `claude plugin update formation-orchestrateur@growthist-formation`, puis relance la session (ou `/reload-plugins`).

**Plan B (si l'ajout par adresse est refusé)** : télécharge **pack-complet.zip** sur la page que Gazzy t'a envoyée, puis **Personnaliser > Plugins > Ajouter > Importer un plugin**. N'installe pas les deux : tu aurais chaque skill en double.

Les menus de Claude changent souvent. Si un intitulé diffère, cherche « Plugins » ou « Marketplace » dans les réglages.

## Étape 2 — Préparer Claude Code dans le cloud (20 min)

C'est l'étape qui fait perdre le plus de temps le jour J. Fais-la maintenant.

1. **Cloudflare** : crée ton compte, puis ouvre une fois **Workers & Pages** (ça crée ton adresse `xxx.workers.dev`). Note ton **Account ID** (colonne de droite de la page d'accueil du compte).
2. **Token Cloudflare** : **My Profile > API Tokens > Create Token > modèle « Edit Cloudflare Workers »**. Ajoute **D1 : Edit** et **Workers KV Storage : Edit**. Crée-le et copie-le. Il ne s'affiche qu'une fois.
3. **Jamais** dans une conversation, un fichier ou un message. Va sur **claude.ai/code**, ouvre ton environnement cloud (roue dentée), puis :
   - **Network secrets > Add secret** : site `api.cloudflare.com`, en-tête `Authorization`, préfixe `Bearer`, valeur = ton token ;
   - **Environment variables** : `CLOUDFLARE_ACCOUNT_ID=ton-account-id` (ce n'est pas un secret).
4. **GitHub** : sur claude.ai/code, connecte ton compte GitHub quand on te le propose, puis crée un dépôt **privé** vide nommé `mon-app-formation`.

## Étape 3 — Vérifier (5 min)

Dans Claude (chat), colle le prompt **P-0** de `prompts-a-copier.md`. La réponse doit lister les **16 skills** du pack. Il en manque : dans **Personnaliser > Plugins > Ajouter > Gérer les marketplaces**, clique **Rechercher des mises à jour** sur `growthist-formation`, puis réessaie.

Dans Claude Code (claude.ai/code, sur ton dépôt), tape :

```
Lance npx wrangler whoami et dis-moi seulement si je suis connecté à Cloudflare (oui/non) et le nom du compte. N'affiche aucun token.
```

Réponse attendue : « oui » et le nom de ton compte. Si c'est « non », envoie la réponse à Gazzy **avant** la session.

## Étape 4 — Ton idée (10 min)

Écris 3 lignes : qui a le problème, combien de fois par mois, ce que ça lui coûte. Pas besoin d'être sûr. On vérifie ensemble.
