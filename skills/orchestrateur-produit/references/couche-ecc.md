# Couche qualité ECC (optionnelle)

ECC (« Everything Claude Code », dépôt open source affaan-m/ECC) apporte des agents de revue de code et de sécurité pour **Claude Code**. Ses agents ne tournent pas dans le chat claude.ai.

- **Si ECC est installé** (ses agents apparaissent, par exemple un agent de revue de code et un agent de revue de sécurité) : après `build-cloudflare` et avant `deploiement-lien`, lance la revue de code puis la revue de sécurité sur le dossier du projet. Reporte chaque point bloquant dans `RAPPORT-QA.md`, corrige-le, et relance la revue une fois.
- **Si ECC n'est pas installé** : `acces-securite` et `tests-qa` suffisent. Ne demande pas de l'installer en pleine session.
- Ne présente jamais une revue ECC comme un test : une revue lit le code, un test l'exécute.

À vérifier par le formateur avant la session : le nom exact des agents dans la version installée (le dépôt évolue vite).
