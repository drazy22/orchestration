---
name: page-test-audience
description: Crée et met en ligne une page de test (promesse, prix, liste d'attente avec Turnstile et compteur d'inscrits) pour mesurer si un public réagit, sans construire l'app. À utiliser quand l'utilisateur dit « page de test », « liste d'attente », « tester mon audience », « est-ce que ce public réagit », ou quand le verdict est À RETRAVAILLER et qu'il choisit l'option (a).
---

# Page de test d'audience

1. Lis le carnet : cible, douleur dans ses mots, résultat vendu, prix.
2. Une page, quatre blocs : la promesse (le résultat, pas la fonction), pour qui, le prix affiché (« lancement prévu le … »), le formulaire email + consentement. Textes dans `references/structure-page.md`.
3. Pars du template `copie-app` (public) : la page va dans `public/index.html`, l'inscription dans une table D1 `inscrits` (email, date, consentement, source).
4. Turnstile obligatoire sur le formulaire. Mentions : qui collecte, pourquoi, combien de temps, comment se désinscrire.
5. Compteur : route `/stats` protégée par code, qui renvoie le nombre d'inscrits par jour.
6. Avant de déployer en public : **point de contrôle**.
7. Fixe le seuil **avant** de partager (par ex. 10 % des visiteurs ciblés). Reporte-le dans le carnet et le plan terrain.

Interdits : faux compteur (« 1 200 inscrits »), fausse rareté, prix barré inventé, témoignage inventé.
