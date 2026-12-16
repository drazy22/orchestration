---
name: acces-securite
description: Met en place le mode d'accès (public, privé par email avec Cloudflare Access, ou code d'accès), vérifie les secrets sans afficher leurs valeurs, pose les quotas IA et coche la checklist sécurité. À utiliser quand l'utilisateur dit « sécurise », « accès privé », « code d'accès », « vérifie les secrets », ou à l'étape 7 de l'orchestrateur.
---

# Accès et sécurité

1. Lis la section 8 du carnet : public, privé par email ou code.
2. Applique le mode (détails dans `references/modes-acces.md`) :
   - **Public** : rien à ajouter, mais Turnstile sur tout formulaire.
   - **Privé par email** : application Cloudflare Access sur le nom d'hôte, politique « emails autorisés », **et** vérification du jeton Access dans le Worker (déjà dans le template `solution-interne`).
   - **Code** : middleware du template `saas-agentique` (hash du code en secret, cookie signé, expiration, limite de tentatives).
3. Vérifie les secrets, sans jamais afficher une valeur :
   ```bash
   bash ${CLAUDE_SKILL_DIR}/scripts/verifier_secrets.sh .
   ```
4. IA : quota par utilisateur et par jour (KV), plafond de dépense mensuel réglé dans la console de l'API.
5. Coche `references/checklist-securite.md` dans `RAPPORT-QA.md`. Une case non cochée = « non fait », écrit tel quel.
6. **Preuve d'accès** : un essai qui passe **et** un essai qui doit être refusé (code faux, email non autorisé, pas de cookie). Les deux codes HTTP vont dans le rapport.
