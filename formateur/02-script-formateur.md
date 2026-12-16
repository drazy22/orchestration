# Script formateur — Module 4

Ce que tu dis, bloc par bloc. Phrases courtes. Les transitions sont en italique.

---

## 0:00 — Ouverture (10 min)

« Bonjour à tous. Aujourd'hui, vous repartez avec une app en ligne. Pas une maquette : un lien que vous pouvez ouvrir sur votre téléphone. »

« Ma thèse en une phrase : **construire ne coûte presque plus rien. Ce qui coûte, c'est de construire la mauvaise chose, et de ne pas savoir la vendre.** »

« Dans les modules 1 à 3, vous avez appris à confier du travail à des agents. Aujourd'hui, on confie le développement. Mais seulement une fois que le projet est cerné. »

« Trois règles. Je vais les répéter toute la session. »
1. « **Le carnet de bord.** Une fiche de moins de 600 mots. C'est la mémoire du projet. L'IA la relit à chaque étape. »
2. « **Deux modes, jamais mélangés.** Discuter : on décide, rien n'est construit. Construire : l'IA exécute ce qu'on a décidé. »
3. « **Preuve avant décision.** A, un paiement. B, la voix du client datée. C, un indice. D, une opinion. Sans lien ni date, c'est D. Et une réponse de ChatGPT, c'est D. »

« Lancez P-0. Vous devez voir 16 skills. Levez la main s'il en manque. »

*Transition : « On a l'outil. Maintenant, qu'est-ce qu'on construit ? »*

---

## 0:10 — Bloc 1a : choisir son approche (20 min)

« Il y a quatre façons de faire une app. Copier une app qui marche ailleurs. Un outil interne. Un SaaS automatisé. Un SaaS où un agent fait le travail. Et parfois : ne rien construire. »

Projette l'arbre (`slides-plan.md`, écran 4). Lis les 3 questions.

« Exercice 1. Six cas, dix minutes au total. Pour chacun : la lettre, et la question qui tranche. »

Correction à l'oral (`03-corriges.md`). Insiste sur le piège :

« La question qui sépare C et D : **à la fin, qui fait le travail, une règle fixe ou un jugement ?** Rappeler un rendez-vous la veille : règle fixe, C. Répondre à un avis en colère : jugement, D. »

« Maintenant votre projet : P-1. »

*Transition : « Vous savez quoi construire. Est-ce que ça mérite d'exister ? On chiffre. »*

---

## 0:30 — Bloc 1b : douleur et preuves (25 min)

« Un abonnement se vend si le problème coûte au moins **trois fois** le prix. Pas deux. Trois. »

Sur l'exemple D, au tableau :
« 3 heures par semaine. 4,33 semaines par mois. 25 euros de l'heure. Ça fait 325 euros par mois. Prix envisagé : 49 euros. Multiple : 6,6. La règle tient. »

« Le coût horaire, ici, je l'ai supposé. Donc il est marqué [hypothèse]. Vous ferez pareil. »

Exercice 2 (P-2), puis exercice 3 (classer 8 preuves), puis P-3.

« Erreur classique : 50 personnes qui se plaignent, ce n'est pas une preuve de paiement. C'est du B. Seul un paiement observé est du A. »

*Transition : « On a des chiffres et des preuves. On demande le verdict. Et ce n'est pas l'IA qui le donne. »*

---

## 0:55 — Bloc 1c : GO / NO GO en live (15 min)

« Le modèle propose des notes. **Un script décide.** Il plafonne à 5 tout critère essentiel sans preuve. Il met STOP si un critère essentiel tombe à 3. »

**Moment wow n°1.** « Qui veut passer son idée à l'écran ? » Deux volontaires. Si personne : le piège « IA créative » (STOP).

Sur le STOP : « Regardez. Le total fait 55. Ce serait « à retravailler ». Mais la douleur est à 3. C'est éliminatoire. Le script dit STOP. »

Fais contester un volontaire : « Insiste. Dis-lui que la douleur vaut 9. » → la note proposée monte, la note retenue reste à 5. « Maintenant, donne-lui un fait nouveau, avec un lien et une date. » → P-4b, le score bouge.

« **Insister ne change rien. Un fait nouveau, si.** »

*Transition : « Pause de 10 minutes. Pendant ce temps, je lance un orchestrateur qui va construire une app interne tout seul. On regarde le résultat au retour. »*

---

## 1:10 — Pause (10 min)
Lance la démo 1 (`04-demo-live.md`).

---

## 1:20 — Bloc 2 : le prompt qui grandit (30 min)

Montre d'abord le résultat de la démo 1 : « Pendant la pause, l'orchestrateur a construit "Congés 8". Lien privé. J'ouvre en navigation privée avec une adresse non autorisée… refusé. Avec la bonne adresse… voilà. »

« Comment on en arrive là ? Trois versions du même prompt. »

Projette les 3 colonnes (écran 9).
- v1 : « L'IA invente tout. Joli, inutilisable. »
- v2 : « Ça colle au besoin. Mais vous pilotez chaque étape. »
- v3 : « Une ligne. Parce que le carnet contient tout. »

« **On délègue quand le carnet est complet. Pas avant.** Complet, ça veut dire : l'approche, la douleur chiffrée, le verdict, la V1, le mode d'accès. Avant ça, déléguer, c'est laisser l'IA deviner. »

*Transition : « Vous avez un carnet complet. Place à l'orchestrateur. »*

---

## 1:50 — Bloc 3 : l'orchestrateur fait le job (40 min)

**Moment wow n°2** : démo 2 (exemple D) de bout en bout. Commente chaque point de contrôle à voix haute :
« Là, il s'arrête. Il me demande de confirmer l'approche. Je dis oui. »
« Là, il affiche le score : 77, GO. Il attend. »
« Là, il me montre la V1 : 5 fonctions, accès par code. Je valide. »
« Le reste, il le fait seul. Et à chaque étape, il me montre une preuve. »

« À vous : exercice 6. P-6, sur votre carnet. Je passe dans les salles. »

« S'il ne s'arrête pas à un point de contrôle, levez la main. C'est une faute. »

*Transition : « Il vous dit que c'est fait. Comment le croire sans savoir coder ? »*

---

## 2:30 — Bloc 4 : vérifier sans savoir coder (15 min)

« Trois statuts dans le rapport : vu, déclaré non vu, échec. **Déclaré non vu, ce n'est pas un succès.** »

« Prenez votre téléphone. Navigation privée. Ouvrez votre lien. Tapez un mauvais code. Il doit refuser. »

Correction en direct sur la démo 2 (P-7) : « Je lui dis que le bouton est trop petit sur téléphone. Il corrige, il reteste, il met à jour le rapport. Il ne touche pas au reste. »

---

## 2:45 — Bloc 5 : dernier ajustement (10 min)

« Dernier prompt : P-FINAL. Il relit tout depuis la v0. Il vérifie que vos décisions ne se contredisent pas. Il propose **un seul** ajustement. Et il écrit votre plan terrain avec des seuils fixés maintenant, pas après. »

---

## 2:55 — Clôture (5 min)

« Vous repartez avec : un carnet en v5, un lien en ligne, un rapport de test, et un plan de 14 jours. »
« Le pack reste à vous. Relancez l'orchestrateur avec "reprends" quand vous voulez. »
« Une chose : avant d'ouvrir votre app au public, pages légales, paiement en mode réel, et un test terrain réussi. Pas avant. »
« Le formulaire de fin, deux minutes. Merci. »
