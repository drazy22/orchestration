---
name: carte-douleur
description: Construit la carte de la douleur en 7 lignes et calcule son coût mensuel avec un script (règle des 3 fois le prix), ou le ROI interne pour une solution interne. À utiliser quand l'utilisateur parle de « douleur », « combien ça coûte au client », « ROI », « est-ce que mon prix tient », ou à l'étape 2 de l'orchestrateur.
---

# Carte de la douleur

Mode **Discuter**.

## Approche A, C ou D : carte en 7 lignes
1. Qui (poste + taille de l'entreprise)
2. Quand (le moment précis où ça fait mal)
3. Fréquence par mois (ou par semaine)
4. Heures à chaque fois
5. Coût horaire
6. Ce qu'il fait aujourd'hui (sa solution actuelle, même bricolée)
7. Trois phrases **dans ses mots** (citations, pas reformulations)

Puis calcule, **jamais de tête** :

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/cout_douleur.py externe --heures-par-fois 3 --fois-par-semaine 1 --cout-horaire 25 --prix 49 --hypothese cout_horaire
```

## Approche B : ROI interne

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/cout_douleur.py interne --heures-perdues-mois 6 --cout-horaire 30 --personnes 1 --cout-outil 25
```

Le coût de l'outil = abonnement Claude + Cloudflare (et autres outils payants), par mois.

## Règles
- Chaque chiffre non donné par le participant : `--hypothese nom` et **[hypothèse]** dans le carnet.
- Coût horaire inventé = erreur la plus fréquente. Demande-le, ou marque-le.
- Règle des 3 fois non tenue : dis-le en une phrase, donne le prix maximum que sort le script, et propose une douleur plus chère **chez la même cible**.
- Pas de script disponible (chat sans exécution de code) : fais le calcul ligne par ligne, montre chaque multiplication, et écris « calcul manuel, à refaire avec le script ».
- Mets à jour la section 4 du carnet (et la section 7 pour le ROI).
