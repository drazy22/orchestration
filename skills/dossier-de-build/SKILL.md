---
name: dossier-de-build
description: Transforme un carnet avec verdict GO (ou V0 de démo acceptée) en dossier de build — PRD court, CLAUDE.md de projet, DESIGN.md et plan d'instructions numérotées — prêt à être construit étape par étape. À utiliser quand l'utilisateur dit « prépare le build », « écris le PRD », « dossier de build », ou à l'étape 5 de l'orchestrateur.
---

# Dossier de build

Dernière étape en mode **Discuter**. Rien n'est codé ici.

1. Vérifie que la section 9 du carnet dit GO, ou que le participant a choisi la « V0 de démonstration ». Sinon, arrête-toi.
2. Crée le dossier `docs/` avec les 4 fichiers des modèles de `references/` :
   - `docs/PRD.md` : résultat vendu, utilisateurs, V1 (5 à 8 fonctions, chacune avec son critère « c'est fini quand… »), Plus tard, Jamais, mode d'accès, données traitées.
   - `CLAUDE.md` (à la racine du projet) : stack, commandes, règles (secrets, accès, pas de hors-V1).
   - `docs/DESIGN.md` : 1 écran par fonction, textes réels en français, mobile d'abord.
   - `docs/PLAN.md` : instructions numérotées, chacune avec sa **vérification observable**.
3. Mets le PRD en face du carnet : toute fonction absente de la section 6 est refusée.
4. **POINT DE CONTRÔLE** : montre la V1 et le mode d'accès, attends un « oui ».
