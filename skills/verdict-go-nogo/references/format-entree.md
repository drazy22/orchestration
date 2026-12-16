# Format d'entrée de score.py

```json
{
  "approche": "D",
  "terrain_reussi": false,
  "criteres": {
    "douleur": {"note": 8, "preuves": [{"niveau": "B", "lien": "https://...", "date": "2026-11-30"}]},
    "capacite_payer": {"note": 7, "preuves": [{"niveau": "A", "lien": "https://...", "date": "2026-11-22"}]},
    "acces_utilisateurs": {"note": 8, "preuves": []},
    "differenciation": {"note": 7},
    "ia_au_centre": {"note": 9},
    "faisabilite_30j": {"note": 7},
    "recurrence": {"note": 8},
    "lien_porteur": {"note": 6}
  }
}
```

- Notes de 0 à 10 (décimales acceptées).
- Un critère absent vaut 0. Un critère de poids 0 dans la grille est ignoré.
- Dates au format AAAA-MM-JJ, jamais dans le futur.
