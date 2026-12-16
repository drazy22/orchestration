# Modèle de RAPPORT.md

```markdown
# Rapport — [nom du projet] — [date]

## Résultat
- Approche : [A/B/C/D] — Verdict : [..] — Score : [N]/100 — Confiance : [..]
- Lien de test : [URL]
- Accès : [public / privé par email : liste / code : communiqué à part]
- Base : [D1/Supabase] — tables : [liste]
- Tests : [N vus] · [N déclarés non vus] · [N échecs]
- Ce qui n'est PAS fait : [liste]
- Prochaine étape : [une seule action, datée]

## Étapes et preuves
| Étape | Statut | Preuve (commande, code HTTP, test) | Durée |
|---|---|---|---|
| 1 choix-approche | validée par [prénom] | réponse « oui » à [heure] | 3 min |
| ... | | | |

## Décisions prises
- [décision] — [pourquoi]

## Incidents
- [ce qui a cassé] — [ce qui a été fait] — [résolu oui/non]

## Secrets (état seulement)
| Nom | État |
|---|---|
| ANTHROPIC_API_KEY | rempli / vide |
```

Règle : une ligne sans preuve s'écrit « déclaré, non vu ». Ce n'est pas un succès.
