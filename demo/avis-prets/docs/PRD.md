# PRD — Avis prêts — v1

## Résultat vendu
Tes réponses aux avis Google prêtes chaque matin, tu valides en un clic.

## Utilisateurs
5 restaurants en bêta, accès par code.

## V1
| # | Fonction | C'est fini quand… |
|---|---|---|
| 1 | Coller un avis | l'avis est envoyé et enregistré (POST /api/brouillon → 200) |
| 2 | L'agent propose une réponse | une réponse en français de moins de 80 mots s'affiche |
| 3 | Le gérant valide | le statut passe à « valide » (POST /api/brouillons/:id/valider → 200) |
| 4 | Liste « à valider / validées » | GET /api/brouillons ne renvoie que les réponses de cette session |
| 5 | Quota d'IA par jour | au-delà de 20, réponse 429 |

## Plus tard
Connexion directe à la fiche Google, ton personnalisé par restaurant, statistiques.

## Jamais
Publier une réponse sans validation humaine.

## Mode d'accès
Code d'accès (bêta), communiqué à part. 5 essais par IP toutes les 15 minutes.

## Données
Avis publics et réponses proposées. Pas de données sensibles. Conservation : durée de la bêta.
