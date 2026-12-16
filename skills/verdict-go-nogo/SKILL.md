---
name: verdict-go-nogo
description: Note un projet sur 100 avec la grille de son approche, et rend un verdict GO, À RETRAVAILLER ou STOP calculé par un script, avec la confiance et les 3 leviers qui rapportent le plus de points. À utiliser quand l'utilisateur demande « GO ou pas », « note mon idée », « score », « est-ce que ça vaut le coup », ou à l'étape 3 de l'orchestrateur.
---

# Verdict GO / NO GO

**Le modèle propose, le code décide.** Tu proposes des notes de 0 à 10 ; `score.py` applique les plafonds, les éliminatoires, les pénalités et le verdict.

1. Lis tout le carnet. Lance d'abord `avocat-du-diable` si ce n'est pas fait.
2. Propose une note de 0 à 10 par critère de la grille de l'approche (`references/grilles.md`), avec une phrase de justification.
3. Écris l'entrée JSON (format dans `references/format-entree.md`) avec les preuves de la section 5 du carnet, rattachées au bon critère.
4. Lance :
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/scripts/score.py entree.json --md
   ```
5. Montre **tel quel** le tableau proposé / retenu, le verdict, la confiance et les 3 leviers. N'arrondis pas, ne commente pas le verdict à la hausse.
6. Mets à jour la section 9 du carnet.

## Quand le participant conteste
- « Je suis sûr que la douleur vaut 9 » : la note proposée peut monter, la note retenue reste plafonnée à 5 sans preuve A ou B. Dis-le simplement.
- Un **fait nouveau** (lien + date) : ajoute-le au JSON et relance le script. C'est la seule façon de changer le score.

## Pas d'exécution de code disponible
Applique les règles de `references/grilles.md` à la main, montre chaque ligne, et écris en tête : « Calcul manuel, à refaire avec score.py ».
