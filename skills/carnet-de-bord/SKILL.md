---
name: carnet-de-bord
description: Crée ou met à jour le carnet de bord d'un projet (fiche de moins de 600 mots, 12 sections), en ne touchant que les sections concernées et en montant la version. À utiliser quand l'utilisateur dit « crée mon carnet », « mets à jour le carnet », « carnet v2 », ou quand un autre skill du pack vient de produire un résultat à consigner.
---

# Carnet de bord

Le carnet est la mémoire du projet. Il est relu à chaque étape.

1. Pars du modèle `references/carnet-modele.md`. S'il n'y a pas de carnet, crée la v0 avec la date du jour et l'étape « cadrage ».
2. Mets à jour **seulement** les sections concernées par ce qui vient d'être décidé ou produit. Ne réécris pas le reste.
3. Monte la version : v0 → v1 → v2… Mets la date et l'étape (cadrage, validation, build, en ligne, lancement).
4. Moins de 600 mots au total. Si ça dépasse : raccourcis les sections 4 et 5 (garde les chiffres, les liens et les dates).
5. Tout chiffre que le participant n'a pas donné ou confirmé est marqué **[hypothèse]**.
6. Section 5 : chaque preuve a un niveau (A, B, C, D), un lien et une date. Sans lien ou sans date, elle passe en D.
7. Section 11 : une ligne par décision, avec le pourquoi.
8. Section 12 : **une seule** action, datée. Jamais une liste.
9. Si le projet a un dossier, enregistre le carnet dans `CARNET.md`. Sinon, rends-le en entier dans un bloc de code à copier.
10. Termine par une ligne : « Carnet vN : sections modifiées [liste]. »
