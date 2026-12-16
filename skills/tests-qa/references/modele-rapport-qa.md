# RAPPORT-QA — [projet] — [date, heure]

Type : [web / installée] · URL ou commande de lancement : [url ou commande] · Mode d'accès : [public/privé/code ou non applicable]

| # | Test | Statut | Preuve |
|---|---|---|---|
| 1 | /health répond ok | vu | `HTTP 200 {"ok":true,...}` |
| 2 | Accès refusé sans code | vu | `HTTP 302 → /acces` |
| 3 | Accès avec bon code | vu | `HTTP 200` + cookie |
| 4 | Mobile 375 px | déclaré, non vu | pas de navigateur disponible |
| 5 | Deux comptes isolés | échec | B voit l'avis de A → corrigé ? |

Bilan : [N] vus · [N] déclarés non vus · [N] échecs
Corrections faites : …

## Bug intermittent (si §3)
| Mesure | Avant | Après |
|---|---|---|
| Essais | 300 | 500 |
| Échecs | 3 | 0 |
| Taux (intervalle 95 %) | 1,0 % (0,3 à 2,9 %) | 0 % (sous 0,6 %) |
| Conditions | à froid, même machine | identiques |

Hypothèses testées : 1. … (confirmée / éliminée, preuve) · 2. … · 3. …
Diff validé par le participant le [date, heure] : [fichiers]
