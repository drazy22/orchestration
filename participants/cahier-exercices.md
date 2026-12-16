# Cahier d'exercices — Module 4 « Développer avec l'IA »

> De l'idée floue à l'app en ligne, testée, avec un lien à partager. Un orchestrateur Claude fait le travail ; toi, tu décides.

Chaque exercice : objectif, pourquoi, consigne, prompt, durée. Les prompts sont dans `prompts-a-copier.md`.

---

## Ex. 0 — Installer le pack (avant la session, 15 min)
- **Objectif** : avoir les 16 skills prêts et Claude Code connecté à Cloudflare.
- **Pourquoi** : sans pack installé, tu perds le bloc 3.
- **Consigne** : suis `00-avant-la-session.md`, puis lance P-0.
- **Prompt** : P-0.
- **C'est réussi quand** : P-0 liste 16 skills « installé : oui » et `wrangler whoami` répond « oui ».

---

## Ex. 1 — Classer 6 cas dans A, B, C, D (10 min)
- **Objectif** : savoir quoi construire avant de construire.
- **Pourquoi** : une mauvaise approche, c'est une app qui marche et qui ne sert à rien.
- **Consigne** : pour chaque cas, écris A, B, C, D, « ne pas construire » ou « page de test d'abord », et **la question de l'arbre qui tranche**.

1. Un salon de coiffure de 4 personnes veut arrêter de gérer les rendez-vous par WhatsApp. Les clientes oublient, les créneaux restent vides.
2. Une TPE de 8 personnes perd 6 h par mois à compiler les demandes de congés dans un tableur.
3. Une appli américaine de suivi d'abonnements encaisse. Il n'existe rien de simple en français pour les indépendants.
4. Un restaurateur passe 3 h par semaine à répondre aux avis Google. Il veut garder la main sur ce qui est publié.
5. Un consultant veut « une IA qui l'aide à être plus créatif ».
6. Un traiteur veut savoir si les entreprises de son quartier commanderaient des plateaux-repas.

Puis classe **ton projet** avec P-1 et mets à jour ton carnet (sections 1 à 3).

---

## Ex. 2 — Carte de la douleur ou ROI interne (12 min)
- **Objectif** : chiffrer ce que coûte le problème, par mois.
- **Pourquoi** : un abonnement se vend seulement si la douleur coûte au moins 3 fois le prix.
- **Consigne** : remplis les 7 lignes (ou le ROI si tu es en B). Le calcul passe par le script.
- **Prompt** : P-2.
- **Attention** : un coût horaire que tu n'as pas vérifié s'écrit [hypothèse].

---

## Ex. 3 — Classer 8 preuves (8 min)
- **Objectif** : savoir ce qui compte comme preuve.
- **Pourquoi** : le score plafonne tout ce qui n'est pas prouvé.
- **Consigne** : donne un niveau (A, B, C, D) à chaque élément, et une raison en 5 mots.

1. Un avis 2 étoiles sur un logiciel de réservation, daté du 3 novembre 2026, avec son lien : « on passe plus de temps à corriger qu'à réserver ».
2. La page de prix publique d'un concurrent : 39 €/mois, lien consulté le 20 novembre 2026.
3. « 72 % des TPE manquent de temps pour leur administratif », attribué à l'INSEE, sans date ni lien.
4. ChatGPT te répond : « oui, les restaurateurs paieraient volontiers pour ça ».
5. Un fil de discussion daté du 12 octobre 2026, lien fourni, où 15 restaurateurs se plaignent des avis.
6. Un tweet sans lien : « quelqu'un a un outil pour ça ? je paierais ».
7. Trois précommandes à 29 € reçues sur une page de test, avec les reçus Stripe datés.
8. Un article de presse daté de septembre 2026 sur la hausse des avis en ligne, lien fourni.

Puis lance **P-3** sur ton projet.

---

## Ex. 4 — GO / NO GO (15 min)
- **Objectif** : obtenir un verdict calculé, pas une opinion.
- **Pourquoi** : l'IA dit oui à tout. Le script, non.
- **Consigne** : lance P-4. Lis le tableau proposé / retenu. Si une note est plafonnée, trouve **un fait nouveau** et lance P-4b.
- **À observer** : insister ne change rien. Seul un fait nouveau (lien + date) change le score.

---

## Ex. 5 — Le prompt qui grandit (25 min)
- **Objectif** : sentir le moment où l'on peut déléguer.
- **Pourquoi** : déléguer trop tôt, c'est laisser l'IA deviner.
- **Consigne** :
  1. Lance la **v1** dans une conversation vierge. Note ce que l'IA a inventé (cible, fonctions, design).
  2. Lance la **v2** avec ton carnet. Compte combien de fois tu as dû intervenir.
  3. Lance la **v3**. Compare.
- **Question à te poser** : qu'est-ce que mon carnet contient maintenant, qu'il ne contenait pas au début ?

---

## Ex. 6 — L'orchestrateur sur ton projet (30 min)
- **Objectif** : un lien de test en ligne, construit par l'orchestrateur.
- **Consigne** : dans Claude Code (claude.ai/code, sur ton dépôt), colle ton carnet puis **P-6**. Réponds à chaque point de contrôle.
- **Les 5 moments où il doit s'arrêter** : l'approche, le verdict, la V1 et le mode d'accès, le passage en public, toute dépense. S'il ne s'arrête pas, signale-le.
- **Quota atteint ?** Il sauvegarde. Relance plus tard avec P-6b.

---

## Ex. 7 — Vérifier sans savoir coder (12 min)
- **Objectif** : ne pas croire un « c'est fait » sur parole.
- **Consigne** :
  1. Ouvre ton lien **sur ton téléphone**, en navigation privée.
  2. Mode code : essaie un mauvais code. Il doit être refusé.
  3. Mode privé : essaie avec un email non autorisé. Il doit être refusé.
  4. Si l'app a des comptes : crée-en deux. Aucun ne doit voir les données de l'autre.
  5. Lis `RAPPORT-QA.md`. Compte les « vu », les « déclaré, non vu », les « échec ».
  6. Un problème ? **P-7**.

---

## Ex. 8 — Dernier ajustement (10 min)
- **Objectif** : repartir avec une seule action datée et un plan terrain.
- **Prompt** : P-FINAL.
- **C'est réussi quand** : ton carnet est en v5, avec une seule prochaine étape datée et 3 tests terrain avec leur seuil écrit **avant** de commencer.
