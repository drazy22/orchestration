# Démos en direct — script et plans B

Règle : si un build en direct dépasse **6 minutes** ou casse, tu bascules sur le plan B sans t'excuser : « Je vous montre la version construite hier soir avec exactement le même prompt. »

Les liens du plan B se remplissent ce soir pendant la répétition (`05-checklist-veille.md`).

---

## Démo 1 — « Congés 8 » (exemple B, lancée pendant la pause, 1:10)

**Préparation** : session Claude Code ouverte sur un dépôt vide, carnet `participants/exemples/B-solution-interne.md` prêt à coller.

**Prompt** :
```
[carnet B collé]
Utilise le skill orchestrateur-produit sur ce carnet. Intention : registre des congés pour mes 8 salariés, accès privé par email.
Arrête-toi à chaque point de contrôle et attends ma réponse.
```

**Ce que tu réponds aux points de contrôle** : approche B → « oui » ; verdict GO 84 → « on continue » ; V1 5 fonctions + accès privé → « oui, emails : [ta liste de test] ».

**À montrer au retour de pause (1:20)** :
1. Le bloc « Résultat ».
2. Le lien ouvert en navigation privée avec une adresse **non autorisée** → refus Cloudflare Access.
3. Le même lien avec une adresse autorisée → l'app.

**Plan B** : https://conges-8.growthist.workers.dev (template B déployé le 16/12, base ok). **Cloudflare Access n'est PAS encore réglé** : aujourd'hui le lien renvoie 403 à tout le monde (le Worker refuse sans jeton, c'est voulu). Pour la vraie démo : Zero Trust > Access > application self-hosted sur `conges-8.growthist.workers.dev`, puis remplir `ACCESS_EQUIPE` et `ACCESS_AUD` et redéployer.
**Si Access n'est pas encore réglé** : montre `curl -s -o /dev/null -w '%{http_code}' <lien>/api/moi` → **403** (le Worker refuse sans jeton).

---

## Démo 2 — « Avis prêts » (exemple D, moment wow n°2, 1:50)

Projet de référence : `demo/avis-prets/` (V1 complète, construite à partir du template D).

**Prompt** :
```
[carnet D collé]
Utilise le skill orchestrateur-produit sur ce carnet. Intention : tester la bêta avec 5 restaurants. Arrête-toi aux points de contrôle.
```

**À commenter à voix haute** : chaque arrêt (approche, verdict 77 GO, V1 + code), puis chaque preuve après une étape (`/health`, migration, test).

**Les 4 gestes à montrer sur le lien** :
1. Sans code → redirection vers la page de code.
2. Mauvais code → « Code incorrect » (401).
3. Bon code → l'app. Coller un avis → l'agent propose une réponse → **Valider**.
4. `RAPPORT-QA.md` : compter les « vu », les « déclaré, non vu », les « échec ».

**Correction en direct (bloc 4)** : prompt P-7 avec « le bouton Copier ne marche pas sur iPhone » ou « je veux 15 propositions par jour au lieu de 20 ». Il corrige une chose, reteste, met à jour le rapport.

**Plan B** : https://avis-prets.growthist.workers.dev (déployé le 16/12/2026, vérifié : `/health` ok, sans code → page de code, mauvais code → 401, bon code → app, génération réelle Workers AI puis Valider). Code de démo : donné à Gazzy en privé, jamais dans le projet. Santé : https://avis-prets.growthist.workers.dev/health

> IA du plan B : **Workers AI** (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`), pas Claude, car aucune clé API Anthropic n'est posée. Le dire si on te le demande. Pour passer sur Claude : `npx wrangler secret put ANTHROPIC_API_KEY -c wrangler.sans-assets.jsonc`.
>
> Attention : 5 mauvais codes depuis la même IP bloquent 15 min (429). En salle, tout le monde partage l'IP du Wi-Fi : ne pas faire essayer le code à la salle.

**Pannes probables et parade**
| Panne | Parade |
|---|---|
| `wrangler whoami` non connecté | network secret absent ou mauvais hôte : plan B |
| « clé IA vide » | pas de clé API Anthropic : l'app bascule sur Workers AI si le binding `AI` est là ; sinon plan B |
| Quota Claude atteint | « Il a sauvegardé. Je relance avec : reprends. » Puis plan B |
| Build > 6 min | plan B, et laisse tourner en fond |
| `wrangler deploy` → `401 Unauthorized` sur `/workers/assets/upload` | environnement cloud avec network secret : le proxy remplace le jeton d'envoi des assets. Déployer la variante sans assets : `npx wrangler deploy -c wrangler.sans-assets.jsonc` (page embarquée dans le Worker) |
| « model … was deprecated » (5028) | le modèle Workers AI a été retiré : changer `MODELE_SECOURS` dans wrangler.jsonc (liste : catalogue Workers AI) |

---

## Lien public de secours (exemple C, « Rappel RDV »)
https://rappel-rdv.growthist.workers.dev : squelette public + tâche planifiée à 7 h UTC. `/health` ok. Sert à montrer une app publique en ligne et `dernier_passage_planifie` (rempli après le premier passage de 7 h UTC).

---

## Démo 3 (si du temps) — STOP en live (bloc 1c)
```bash
python3 skills/verdict-go-nogo/scripts/score.py tests/exemples/piege-stop-creativite.json --md
```
Total 55, verdict **STOP** : la douleur à 3 est éliminatoire. Puis le traiteur : 70, À RETRAVAILLER, confiance faible.
