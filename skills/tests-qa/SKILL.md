---
name: tests-qa
description: Teste une app en ligne ou en local de bout en bout (Playwright si disponible), avec le mode d'accès, deux comptes et le mobile, et écrit RAPPORT-QA.md en séparant vu, déclaré non vu et échec. À utiliser quand l'utilisateur dit « teste », « QA », « vérifie que ça marche », ou à l'étape 8 de l'orchestrateur.
---

# Tests et QA

1. Test de fumée, toujours en premier :
   ```bash
   bash ${CLAUDE_SKILL_DIR}/scripts/smoke_test.sh <url> <mode: public|prive|code>
   ```
2. Un test par fonction de la V1 (critère « c'est fini quand… » du PRD). Avec Playwright disponible : un script par fonction, capture en largeur 375 px (mobile) et 1280 px.
3. Tests obligatoires :
   - **Accès** : un essai qui passe, un essai qui doit être refusé.
   - **Deux comptes** (si l'app a des comptes) : A ne voit pas les données de B.
   - **Mobile** : la page principale est utilisable à 375 px.
   - **Santé** : `/health` répond `"ok": true`.
4. Écris `RAPPORT-QA.md` avec le modèle `references/modele-rapport-qa.md`. Trois statuts, pas un de plus :
   - **vu** : tu as la preuve (sortie, code HTTP, capture) ;
   - **déclaré, non vu** : tu n'as pas pu le vérifier toi-même ;
   - **échec**.
5. Un échec : corrige, reteste. 3 échecs sur le même test : arrête-toi et explique.

« Déclaré, non vu » n'est **pas** un succès. Ne le compte jamais avec les « vu ».
