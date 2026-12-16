# Module 4 · Corrigés des exercices

Réservé au formateur. Donne chaque corrigé après l'exercice.

---

## Ex. 0 · Corrigé
P-0 liste les 16 skills « installé : oui ». Il en manque : Personnaliser > Plugins > Ajouter > Gérer les marketplaces > « Rechercher des mises à jour » sur `growthist-formation` ; en dernier recours, plan B `pack-complet.zip` (pas les deux à la fois). `wrangler whoami` répond « non » : le network secret Cloudflare manque ou vise un autre hôte que `api.cloudflare.com` ; ou `CLOUDFLARE_ACCOUNT_ID` n'est pas renseigné.

**Erreurs fréquentes** : exécution de code non activée (les skills ne chargent pas leurs scripts) ; token collé dans le chat (lui faire révoquer et recréer).

---

## Ex. 1 · Corrigé

| Cas | Réponse | Ce qui tranche dans l'arbre |
|---|---|---|
| 1. Salon, rendez-vous WhatsApp | **C** | Q1 externe (les clientes) · Q2 non · Q3 a, b, d oui ; c non : un rappel la veille est une règle fixe |
| 2. TPE, congés dans un tableur | **B** | Q1 : seulement l'équipe |
| 3. App US d'abonnements | **A** | Q2 : une app encaisse déjà (preuve A), on la reprend pour une autre langue |
| 4. Restaurateur, avis Google | **D** | Q3 a, b, c, d oui : l'IA rédige, le gérant valide, le temps gagné se mesure |
| 5. Consultant « plus créatif » | **Ne pas construire** | Q3 d non : le résultat ne se mesure pas |
| 6. Traiteur, plateaux-repas | **Page de test d'audience** | Transversal : on teste la demande avant toute app |

**Erreur fréquente** : confondre C et D. Question : « à la fin, qui fait le travail : une règle fixe ou un jugement ? »
**Autre piège** : répondre D au cas 4 « parce qu'il y a de l'IA ». Ce qui compte : le travail demande un jugement **et** un humain valide.

---

## Ex. 2 · Corrigé (exemple D)

```
python3 cout_douleur.py externe --heures-par-fois 3 --fois-par-semaine 1 --cout-horaire 25 --prix 49 --hypothese cout_horaire
→ La douleur coûte 325 €/mois (13.0 h/mois). Prix envisagé 49 € : multiple 6.6, règle des 3 fois tenue. [hypothèse : cout_horaire]
```

Pour B : `interne --heures-perdues-mois 6 --cout-horaire 30 --cout-outil 25` → 180 €/mois récupérés, multiple 7,2.

Le script utilise 52/12 = 4,33 semaines par mois (et non 4).

**Erreur fréquente** : le coût horaire inventé et présenté comme un fait. Il reste [hypothèse] tant qu'il n'est pas confirmé par la cible.
**Règle non tenue** : le script donne le prix maximum (coût mensuel ÷ 3). Proposer une douleur plus chère **chez la même cible**, pas une autre cible.

---

## Ex. 3 · Corrigé

| # | Élément | Niveau | Pourquoi |
|---|---|---|---|
| 1 | Avis 2 étoiles daté avec lien | **B** | voix du client, lien et date |
| 2 | Page de prix d'un concurrent | **A** | quelqu'un paie déjà ce prix |
| 3 | Stat « INSEE » sans date ni lien | **D** | sans lien ni date, tout retombe en D |
| 4 | Réponse de ChatGPT | **D** | opinion d'une IA |
| 5 | Fil daté, 15 restaurateurs | **B** | plaintes, pas paiement |
| 6 | Tweet sans lien « je paierais » | **D** | pas de lien ; et une intention n'est pas un paiement |
| 7 | 3 précommandes avec reçus | **A** | paiement observé |
| 8 | Article de presse daté | **C** | indice de marché |

**Erreur fréquente** : 50 plaintes = A. Non : B. Seul un paiement observé est A.
**Nuance à dire** : la page de prix d'un concurrent prouve que **le marché** paie, pas que **ta** cible te paiera. C'est pour ça que la confiance reste « moyenne » sans test terrain.

---

## Ex. 4 · Corrigé

Lire le tableau colonne par colonne :
- **Proposé** : la note du modèle. **Retenu** : la note après les règles du script.
- **Plafonné à 5** : critère éliminatoire (douleur, capacité à payer, accès) au-dessus de 5 sans preuve A ou B datée et liée.
- **STOP éliminatoire** : un critère essentiel à 3 ou moins. Le total ne compte plus.
- **-5 points** : tout critère à 2 ou moins.

Ce qu'un STOP apprend : ce n'est pas « ton idée est nulle ». C'est « tu n'as pas encore la preuve que ça fait mal / qu'ils paient / que tu peux les joindre ».

Résultats attendus sur les fichiers de `tests/exemples/` :

| Fichier | Score | Verdict | Ce qu'il montre |
|---|---|---|---|
| A-copie-app | 61,5 | À RETRAVAILLER | accès plafonné à 5, différenciation faible |
| B-solution-interne | 84 | GO | ROI interne fort |
| C-saas-automatise | 76,5 | GO | juste au-dessus du seuil |
| D-saas-agentique | 77 | GO | agent au cœur |
| piege-stop-creativite | 55 | **STOP** | total « à retravailler » mais douleur à 3 = éliminatoire |
| piege-retravailler-traiteur | 70 | À RETRAVAILLER | capacité à payer en D (intuition) plafonnée ; confiance faible |

**Montrer** : insister (note proposée à 10) ne change pas la note retenue. Un fait nouveau (P-4b) la change.

---

## Ex. 5 · Corrigé

| Version | Ce qu'elle ajoute | Ce qui se passe |
|---|---|---|
| v1 | rien | l'IA invente la cible, les fonctions et le design |
| v2 | le carnet, la V1 bornée, le mode d'accès, la preuve après chaque étape, les interdits | ça colle au besoin, mais le participant pilote chaque étape |
| v3 | l'orchestrateur + une intention | une ligne suffit, parce que le carnet contient tout |

**Le moment où l'on peut déléguer** : quand le carnet contient l'approche, la douleur chiffrée, le verdict, la V1 et le mode d'accès. Avant, déléguer = laisser l'IA deviner.

---

## Ex. 6 · Corrigé

Les 5 points de contrôle où l'orchestrateur doit s'arrêter :
1. confirmation de l'approche (étape 1) ;
2. verdict et leviers (étape 3) ;
3. V1 (5 à 8 fonctions) et mode d'accès (étape 5) ;
4. passage en accès **public** (étape 9) ;
5. toute dépense réelle (domaine, plan payant, paiement).

S'il enchaîne sans s'arrêter : faute à signaler. Après un STOP, il ne construit rien. Après À RETRAVAILLER, il propose (a) page de test, (b) levier + rescore, (c) V0 de démo **étiquetée**.

---

## Ex. 7 · Corrigé

- Mode code : mauvais code → **401** ; sans cookie → redirection vers `/acces` (**302**).
- Mode privé : email non autorisé → écran de refus Cloudflare Access ; appel direct sans jeton → **403**.
- Deux comptes : aucun ne voit les données de l'autre. Sinon : échec, P-7.
- `RAPPORT-QA.md` : une ligne « déclaré, non vu » **n'est pas** un succès. On ne la compte pas avec les « vu ».

---

## Ex. 8 · Corrigé

Le carnet v5 doit avoir :
- **une seule** prochaine étape, datée ;
- un plan terrain avec 3 tests (10 entretiens, 50 messages, 1 page de test), chacun avec un seuil écrit **avant**. Exemples de seuils : 6 entretiens sur 10 décrivent la douleur sans qu'on la souffle ; 5 réponses et 2 rendez-vous sur 50 messages ; 10 % d'inscrits sur 30 visiteurs ciblés.

**À refuser** : « on verra selon les résultats », ou un seuil changé après coup.


## Bug sur une app existante (tests-qa, P-7b)
Un participant arrive avec son app (web ou de bureau) et un bug rare. Ce qu'on attend, dans l'ordre :
1. Le taux mesuré par `boucle_lancements.py`, avec son intervalle (ex. 3 sur 300 = 1 %, entre 0,3 et 2,9 %).
2. Au plus 3 hypothèses, chacune avec sa preuve. Pas de correctif « au cas où ».
3. Le diff montré **avant** toute modification, et l'OK du participant.
4. La même boucle après correctif : 0 échec sur au moins 500 essais pour un bug à 1 %. 0 sur 300 ne suffit pas.
Erreur classique de l'IA : corriger sans avoir reproduit, ou conclure « corrigé » après 20 lancements sans échec.
