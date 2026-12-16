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

## Étape 1 — Installer le pack de skills (10 min)

1. Ouvre la page de téléchargement que Gazzy t'a envoyée. Entre ton email, le code de la formation, coche la case. Télécharge **pack-complet.zip**.
2. Dans Claude (web ou application) : **Réglages > Capacités**, active **Exécution de code et création de fichiers** (parfois appelé « Créer et modifier des fichiers »). Les skills en ont besoin.
3. Va dans **Personnaliser > Plugins** (ou claude.ai/plugins) **> Ajouter > Importer un plugin**, choisis `pack-complet.zip`.
4. Si ton menu affiche encore **Personnaliser > Skills** à la place : importe les zips un par un (un zip par skill), depuis le bouton « + ».

Les menus de Claude changent souvent. Si un intitulé diffère, cherche « Plugins » ou « Skills » dans les réglages.

## Étape 2 — Préparer Claude Code dans le cloud (20 min)

C'est l'étape qui fait perdre le plus de temps le jour J. Fais-la maintenant.

1. **Cloudflare** : crée ton compte, puis ouvre une fois **Workers & Pages** (ça crée ton adresse `xxx.workers.dev`). Note ton **Account ID** (colonne de droite de la page d'accueil du compte).
2. **Token Cloudflare** : **My Profile > API Tokens > Create Token > modèle « Edit Cloudflare Workers »**. Ajoute **D1 : Edit** et **Workers KV Storage : Edit**. Crée-le et copie-le. Il ne s'affiche qu'une fois.
3. **Jamais** dans une conversation, un fichier ou un message. Va sur **claude.ai/code**, ouvre ton environnement cloud (roue dentée), puis :
   - **Network secrets > Add secret** : site `api.cloudflare.com`, en-tête `Authorization`, préfixe `Bearer`, valeur = ton token ;
   - **Environment variables** : `CLOUDFLARE_ACCOUNT_ID=ton-account-id` (ce n'est pas un secret).
4. **GitHub** : sur claude.ai/code, connecte ton compte GitHub quand on te le propose, puis crée un dépôt **privé** vide nommé `mon-app-formation`.

## Étape 3 — Vérifier (5 min)

Dans Claude (chat), colle le prompt **P-0** de `prompts-a-copier.md`. La réponse doit lister les **16 skills** du pack. Il en manque : réimporte le zip.

Dans Claude Code (claude.ai/code, sur ton dépôt), tape :

```
Lance npx wrangler whoami et dis-moi seulement si je suis connecté à Cloudflare (oui/non) et le nom du compte. N'affiche aucun token.
```

Réponse attendue : « oui » et le nom de ton compte. Si c'est « non », envoie la réponse à Gazzy **avant** la session.

## Étape 4 — Ton idée (10 min)

Écris 3 lignes : qui a le problème, combien de fois par mois, ce que ça lui coûte. Pas besoin d'être sûr. On vérifie ensemble.
