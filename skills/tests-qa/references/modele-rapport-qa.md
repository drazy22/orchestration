# RAPPORT-QA — [projet] — [date, heure]

URL testée : [url] · Mode d'accès : [public/privé/code]

| # | Test | Statut | Preuve |
|---|---|---|---|
| 1 | /health répond ok | vu | `HTTP 200 {"ok":true,...}` |
| 2 | Accès refusé sans code | vu | `HTTP 302 → /acces` |
| 3 | Accès avec bon code | vu | `HTTP 200` + cookie |
| 4 | Mobile 375 px | déclaré, non vu | pas de navigateur disponible |
| 5 | Deux comptes isolés | échec | B voit l'avis de A → corrigé ? |

Bilan : [N] vus · [N] déclarés non vus · [N] échecs
Corrections faites : …
