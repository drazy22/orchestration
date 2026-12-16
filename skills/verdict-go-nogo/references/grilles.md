# Grilles et règles

| Critère (clé JSON) | A copie | B interne | C automatisé | D agentique | Éliminatoire |
|---|---|---|---|---|---|
| Douleur — B : coût de la tâche (`douleur`) | 20 | 25 | 20 | 20 | Oui |
| Capacité à payer — B : ROI ≥ 3× (`capacite_payer`) | 15 | 20 | 15 | 15 | Oui |
| Accès aux utilisateurs (`acces_utilisateurs`) | 15 | 10 | 15 | 15 | Oui |
| Différenciation (`differenciation`) | 15 | 0 | 10 | 10 | Non |
| IA au centre (`ia_au_centre`) | 0 | 0 | 0 | 15 | Non |
| Faisable en 30 jours (`faisabilite_30j`) | 15 | 20 | 15 | 10 | Non |
| Récurrence du besoin (`recurrence`) | 10 | 15 | 15 | 10 | Non |
| Lien du porteur avec le sujet (`lien_porteur`) | 10 | 10 | 10 | 5 | Non |

Règles appliquées par `score.py` :
1. Note > 5 sur un critère éliminatoire sans preuve A ou B (lien + date) → plafonnée à 5.
2. Critère éliminatoire à 3 ou moins → **STOP**, quel que soit le total.
3. Chaque critère à 2 ou moins → -5 points.
4. **GO** ≥ 75 · **À RETRAVAILLER** 55 à 74 · **STOP** < 55.
5. Confiance : faible (douleur ou capacité à payer sans preuve A/B) · moyenne (les deux prouvées) · élevée (et au moins un test terrain réussi).
6. Les 3 leviers : le script teste une action à la fois (+2 points sur un critère, ou une preuve qui lève un plafond) et garde les 3 plus rentables.
