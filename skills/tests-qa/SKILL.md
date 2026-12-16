---
name: tests-qa
description: Teste une app de bout en bout et diagnostique ses bugs, qu'elle soit web (en ligne ou en local) ou installée (app de bureau Mac/Windows, mobile, ligne de commande). Mesure les bugs rares par une boucle de lancements, exige la reproduction avant tout correctif, montre le diff et attend l'accord avant de modifier. Écrit RAPPORT-QA.md (vu, déclaré non vu, échec). À utiliser quand l'utilisateur dit « teste », « QA », « vérifie que ça marche », « j'ai un bug », « écran blanc », « ça plante parfois », ou à l'étape 8 de l'orchestrateur.
---

# Tests et QA

## 0. Quel type d'app ?

Décide d'abord, et dis-le en une ligne :

| Type | Exemples | Parcours |
|---|---|---|
| **Web** | Worker Cloudflare, site, app en ligne ou en `localhost` | §1 |
| **Installée** | app de bureau Mac/Windows (Electron, Tauri, Swift, .NET…), app mobile, outil en ligne de commande | §2 |

Un **bug signalé** (écran blanc, crash, « ça marche parfois ») passe **toujours** par §3, quel que soit le type.

## 1. App web

1. Test de fumée, toujours en premier :
   ```bash
   bash ${CLAUDE_SKILL_DIR}/scripts/smoke_test.sh <url> <mode: public|prive|code>
   ```
2. Un test par fonction de la V1 (critère « c'est fini quand… » du PRD). Avec Playwright disponible : un script par fonction, capture en largeur 375 px (mobile) et 1280 px.
3. Tests obligatoires :
   - **Accès** : un essai qui passe, un essai qui doit être refusé.
   - **Deux comptes** (si l'app a des comptes) : A ne voit pas les données de B.
   - **Mobile** : la page principale est utilisable à 375 px.
   - **Santé** : `/health` répond `"ok": true` (si l'app en a un).

## 2. App installée (bureau, mobile, ligne de commande)

Pas d'URL, pas de `/health`, pas de test à 375 px : ces tests ne s'appliquent pas. Écris-les « non applicable », pas « vu ».

1. **Lancement à froid** : l'app démarre et affiche son premier écran utile. La preuve vient d'un signal lisible par une commande : titre ou contenu de la fenêtre, élément trouvé par un test d'interface (Playwright pour Electron, XCUITest, WinAppDriver…), ligne précise dans le journal de l'app, capture d'écran comparée.
2. Un test par fonction principale, avec le même type de preuve.
3. **Données** : l'app redémarre sans perdre ce qui a été enregistré.
4. **Comptes ou profils** (s'il y en a) : un profil ne voit pas les données d'un autre.

Pas de moyen automatique de lire l'écran ? Demande au participant de faire le test à la main et de te donner ce qu'il voit : c'est « déclaré, non vu » tant que tu n'as pas la preuve toi-même.

## 3. Diagnostiquer un bug

L'ordre ne se discute pas : **reproduire, mesurer, expliquer, proposer, attendre l'accord, corriger, remesurer.**

1. **Reproduire et mesurer.** Écris une commande qui lance l'app et une commande qui dit si l'essai a réussi (code retour 0 = réussi). Puis :
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/scripts/boucle_lancements.py --taille 0.01      # combien d'essais pour un bug à ~1 % ?
   python3 ${CLAUDE_SKILL_DIR}/scripts/boucle_lancements.py --lancer "…" --verifier "…" --arreter "…" -n 300
   ```
   Donne le taux mesuré **avec son intervalle**. Bug rare (moins de 5 %) : la taille d'échantillon vient de `--taille`, pas de ta tête. Voir `references/bugs-intermittents.md`.
2. **Pas reproduit = pas de correctif.** 0 échec : augmente l'échantillon ou change les conditions (démarrage à froid, après redémarrage, réseau coupé, machine chargée). Toujours rien : dis-le et arrête-toi. Tu ne corriges pas un bug que tu n'as pas vu.
3. **Expliquer.** Au plus **3 hypothèses**, classées. Pour chacune : la preuve qui la soutient (ligne de journal, ordre des événements, essai en échec) et le test qui la confirme ou l'élimine. Lance ces tests avant de proposer quoi que ce soit.
4. **Proposer.** Montre le **diff exact** (fichiers, lignes) et ce qu'il change, en 3 lignes maximum.
5. **Attendre l'accord.** Tu ne modifies **aucun fichier** avant un « OK » explicite sur ce diff. Exception : le participant a écrit lui-même, dans cette session, « corrige sans me demander ».
6. **Corriger, puis remesurer** avec la même boucle et les mêmes conditions. Le correctif est validé seulement si le nombre d'essais sans échec atteint celui que donne `--taille` pour le taux d'avant (500 pour un bug à 1 %).

## 4. Le rapport

Écris `RAPPORT-QA.md` avec le modèle `references/modele-rapport-qa.md`. Trois statuts, pas un de plus :
- **vu** : tu as la preuve (sortie, code retour, code HTTP, capture, journal) ;
- **déclaré, non vu** : tu n'as pas pu le vérifier toi-même ;
- **échec**.

« Non applicable » se met dans la colonne Preuve avec la raison, jamais compté comme « vu ».

## 5. Un test échoue

Applique §3 : reproduis, explique, montre le diff, attends l'accord, corrige, reteste. Ne touche pas à ce qui marche déjà. **3 échecs sur le même test** (3 correctifs qui n'ont pas suffi) : arrête-toi et explique ce qui bloque.

« Déclaré, non vu » n'est **pas** un succès. Ne le compte jamais avec les « vu ».
