# Module 4 — Développer avec l'IA · Déroulé 3 h minute par minute

**Promesse** : en 3 heures, tu passes d'une idée floue à une application **en ligne, testée, avec un lien à partager**, et tu sais si elle mérite d'être développée. Un orchestrateur Claude fait le travail de A à Z ; toi, tu décides.

**Ce qu'on ne promet pas** : un business qui encaisse en 3 heures. Paiement réel, pages légales et mise en production publique se font après, avec le pack.

**Fil rouge** : chaque bloc montre un cran de délégation de plus. Au début, le participant écrit chaque prompt. À la fin, il donne une ligne et son carnet à l'orchestrateur, qui rend un lien.

**Format par défaut** : 8 à 12 participants en visio. Au-delà de 12, prévoir un assistant pour les blocages techniques du bloc 3.

**Lien avec les modules précédents** : M1 (fondations agents), M2 (brain), M3 (skills et orchestration). Ici, on applique l'orchestration au développement : on ne délègue le code qu'une fois le projet, la fonctionnalité et la demande cernés dans le carnet.

| Horaire | Séquence | Participant | Formateur | Livrable |
|---|---|---|---|---|
| 0:00 – 0:10 | Ouverture | Vérifie le pack (Ex. 0, P-0) | Thèse en 3 min : construire ne coûte presque plus rien ; restent le bon choix et la distribution. Les 3 règles | Carnet v0 |
| 0:10 – 0:30 | **Bloc 1a — Choisir son approche** | Ex. 1 : 6 cas, puis son projet (P-1) | Corrige à l'oral avec l'arbre. Piège C/D | Carnet v1 (sections 1-3) |
| 0:30 – 0:55 | **Bloc 1b — Douleur et preuves** | Ex. 2 (P-2) + Ex. 3, puis P-3 | Règle des 3 fois sur l'exemple D (325 €/mois, prix 49 €, multiple 6,6) | Carnet v2 (sections 4-5) |
| 0:55 – 1:10 | **Bloc 1c — GO / NO GO en live** | Ex. 4 (P-4, P-4b) | **Moment wow n°1** : 2 idées de volontaires à l'écran, dont une qui prend STOP (piège « créativité » si aucun volontaire) | Carnet v3 (section 9) |
| 1:10 – 1:20 | Pause | — | Lance en fond l'orchestrateur sur l'exemple B (`04-demo-live.md`, démo 1) | — |
| 1:20 – 1:50 | **Bloc 2 — Le prompt qui grandit** | Ex. 5 : v1, v2, v3 | Montre le résultat de l'exemple B : lien privé qui s'ouvre, email non autorisé refusé | Prompt v3 + dossier de build |
| 1:50 – 2:30 | **Bloc 3 — L'orchestrateur fait le job** | Ex. 6 (P-6) | **Moment wow n°2** : exemple D de bout en bout, rapport QA, lien avec code d'accès (démo 2) | Lien de test + rapport |
| 2:30 – 2:45 | **Bloc 4 — Vérifier sans savoir coder** | Ex. 7 : téléphone, mauvais code, RAPPORT-QA | Lire un rapport ; refuser un « c'est fait » sans preuve ; correction en direct (P-7) | Carnet v4 (section 10) |
| 2:45 – 2:55 | **Bloc 5 — Dernier ajustement** | Ex. 8 (P-FINAL) | L'orchestrateur relit tout depuis la v0 | Carnet v5 + plan terrain |
| 2:55 – 3:00 | Clôture | Formulaire de fin | Remise du pack complet, prochaines étapes | — |

## Garde-fous de timing
- **Bloc 3 qui déborde** : à 2:25, tout le monde s'arrête où il en est. L'orchestrateur sauvegarde (`etat.json`). Ils reprennent après la session avec P-6b.
- **Build en direct > 6 min ou qui casse** : bascule sur le plan B déployé la veille (`04-demo-live.md`).
- **Participant sans Cloudflare prêt** : il fait le bloc 3 en mode Discuter jusqu'au dossier de build (étape 5), et regarde ta démo pour la suite.

## Ce que tu dois pouvoir montrer
1. L'évolution v1 → v2 → v3 et la règle « on délègue quand le carnet est complet ».
2. Les 5 points de contrôle de l'orchestrateur.
3. Un STOP en live, et une contestation qui ne marche qu'avec un fait nouveau.
4. Un lien privé (B), un lien avec code (D), un lien public (C).
5. Un rapport QA « vu / déclaré non vu / échec » et une correction en direct.
6. La reprise finale P-FINAL.
