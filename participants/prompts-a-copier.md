# Prompts à copier — Module 4

Règle : **colle ton carnet au-dessus de chaque prompt** (sauf P-0). Remplace ce qui est entre crochets.

---

## Prompts de méthode (mode Discuter)

### P-0 — Vérifier l'installation
Le pack s'installe par son adresse GitHub, pas par un zip : **Personnaliser > Plugins > Ajouter > Ajouter une marketplace**, colle `drazy22/orchestration`, puis ajoute **Formation — De l'idée à l'app en ligne**. Dans Claude Code : `/plugin marketplace add drazy22/orchestration` puis `/plugin install formation-orchestrateur@growthist-formation`. Détails dans `00-avant-la-session.md`, étape 1.

```
Liste les skills installés dans cet environnement qui font partie du pack de la formation :
orchestrateur-produit, carnet-de-bord, choix-approche, carte-douleur, chasse-preuves, verdict-go-nogo,
avocat-du-diable, copie-app, dossier-de-build, build-cloudflare, base-de-donnees, acces-securite,
tests-qa, deploiement-lien, plan-terrain-14j, page-test-audience.
Pour chacun : nom, une ligne sur son rôle, installé oui/non. Dans Claude Code, ils peuvent apparaître préfixés « formation-orchestrateur: », c'est normal. Ne modifie rien.
```

### P-1 — Choisir mon approche
```
Mode Discuter. Tu ne construis rien. Lis mon carnet.
Applique l'arbre de décision des 4 approches (copie d'app, solution interne, SaaS automatisé, SaaS agentique) question par question, en me montrant chaque réponse.
Si une réponse dépend d'une info que je n'ai pas donnée, pose UNE question.
Termine par l'approche retenue, la raison en une ligne, et mets à jour les sections 2 et 3 du carnet.
```

### P-2 — Carte de la douleur ou ROI interne
```
Mode Discuter. Si mon approche est B, calcule le ROI interne : heures perdues par mois × coût horaire × nombre de personnes concernées.
Sinon, construis la carte de la douleur en 7 lignes : qui (poste + taille), quand, fréquence par mois, heures à chaque fois, coût horaire, ce qu'il fait aujourd'hui, 3 phrases dans ses mots.
Le calcul est fait par le script cout_douleur.py, pas de tête.
Compare au prix (ou au coût de l'outil pour B). Sous 3 fois, dis-le et propose une douleur plus chère chez la même cible.
Tout chiffre que je n'ai pas donné est marqué [hypothèse].
```

### P-3 — Chasser les preuves (recherche web)
```
Mode Discuter. Cherche des preuves sur ma douleur et sur ce que les gens paient déjà.
Classe chacune : A paiement, B voix du client, C indice, D opinion. Pour chacune : lien, date, citation de moins de 15 mots.
Sans lien ou sans date, elle vaut D. Il me faut au moins une A et une B.
Termine par ce qui manque, pas par un encouragement.
```

### P-4 — GO / NO GO
```
Mode Discuter. Lance l'avocat du diable, puis le verdict GO / NO GO (skill verdict-go-nogo) sur mon carnet, avec la grille de mon approche.
Les notes que tu proposes passent par score.py : c'est lui qui donne le total et le verdict.
Montre le tableau proposé / retenu, la raison de chaque plafond, et les 3 leviers qui rapportent le plus de points.
Mets à jour la section 9 du carnet.
```

### P-4b — Contester avec un fait nouveau
```
Voici un fait nouveau pour le critère [critère] : [description], niveau [A/B], lien [URL], date [AAAA-MM-JJ].
Ajoute-le, relance score.py, et montre-moi ce qui change. Si rien ne change, explique pourquoi en une ligne.
```

---

## Le prompt qui grandit (exercice 5)

### v1 — Le réflexe
```
Fais-moi une application pour gérer les avis Google de mon restaurant.
```

### v2 — Le cadrage
```
Mode Construire. Lis mon carnet. Construis UNIQUEMENT la V1 décrite en section 6 (5 fonctions), avec le mode d'accès de la section 8.
Étape par étape. Après chaque étape, vérifie toi-même et montre-moi la preuve.
Interdits : aucun secret dans le code ou le chat, aucune donnée inventée, rien hors V1.
```

### v3 — La délégation
```
Utilise orchestrateur-produit sur mon carnet. Intention : tester la bêta avec 5 restaurants. Arrête-toi aux points de contrôle.
```

---

## Prompts d'exécution (mode Construire, dans Claude Code)

### P-6 — Lancer l'orchestrateur
```
Utilise le skill orchestrateur-produit sur mon carnet ci-dessus.
Intention : [une ligne].
Arrête-toi à chaque point de contrôle et attends ma réponse.
À la fin, rends le bloc « Résultat » au format prévu.
```

### P-6b — Reprendre après une coupure
```
Reprends. Lis etat.json et mon carnet, dis-moi la dernière étape validée, puis repars de la suivante.
```

### P-7 — Corriger après test
```
J'ai testé. Voici ce qui ne va pas : [liste].
Utilise tests-qa. Pour chaque point, un à la fois : reproduis-le, donne au plus 3 hypothèses avec leurs preuves,
montre-moi le diff exact que tu proposes et attends mon OK avant de modifier quoi que ce soit.
Après correction : reteste toi-même, puis mets à jour RAPPORT-QA.md. Ne touche pas à ce qui marche déjà.
```

### P-7b — Bug rare sur une app qui existe déjà (web ou app de bureau)
```
Utilise tests-qa sur mon app [nom], type [web / app de bureau Mac / Windows / mobile].
Bug : [ce qui se passe], environ [N] fois sur [M] lancements.
1. Donne-moi la taille d'échantillon nécessaire (boucle_lancements.py --taille).
2. Écris la commande qui lance l'app et celle qui détecte le bug, puis lance la boucle. Donne le taux et son intervalle.
3. Pas reproduit : dis-le et arrête-toi. Reproduit : au plus 3 hypothèses, chacune avec sa preuve et le test qui la confirme ou l'élimine.
4. Montre-moi le diff exact et attends mon OK. Aucune modification avant.
5. Après mon OK : corrige, relance la même boucle avec le nombre d'essais donné à l'étape 1, mets RAPPORT-QA.md à jour.
```

### P-8 — Changer le mode d'accès
```
Passe l'accès de [public/privé/code] à [public/privé/code].
Explique en 3 lignes ce que ça change pour l'utilisateur, fais-le, puis prouve-le : un essai qui passe et un essai qui doit être refusé.
```

### P-FINAL — Reprise et dernier ajustement
```
Relis le carnet depuis la v0 et tout ce qui a été fait aujourd'hui.
1. Liste les décisions prises et vérifie qu'aucune ne contredit une autre.
2. Vérifie que le lien répond encore et que le mode d'accès est le bon.
3. Propose UN seul ajustement qui augmente le plus le score ou la qualité du test, avec le gain attendu.
4. Écris le plan terrain 14 jours : 10 entretiens, 50 messages, une page de test, chacun avec son seuil de réussite fixé maintenant.
5. Mets le carnet en v5 avec une seule prochaine étape datée.
```

---

## Piste courte (abonnement Pro, quota serré)
```
Utilise orchestrateur-produit sur mon carnet, SANS recherche web : je te donne mes preuves dans la section 5.
Fais le moins d'étapes possible, arrête-toi aux points de contrôle, et sauvegarde l'état après chaque étape.
```
