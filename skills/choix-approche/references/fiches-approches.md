# Fiches des 4 approches

| | A. Copie d'app | B. Solution interne | C. SaaS automatisé | D. SaaS agentique |
|---|---|---|---|---|
| Question centrale | Pourquoi ma version gagnerait ? | Combien d'heures on récupère ? | Quelle tâche répétitive disparaît ? | Quel travail complet l'agent livre ? |
| Preuve exigée pour GO | Revenu public de la référence (A) + 3 avis négatifs sur elle (B) | Coût mensuel de la tâche ≥ 3 × coût de l'outil | Douleur ≥ 3 × prix + 1 preuve B | Douleur ≥ 3 × prix + 1 preuve A + 1 preuve B |
| Différence avec la référence | Niche, langue, prix, simplicité | — | — | Vendu sur le résultat, pas sur la fonction |
| IA dans le produit | Optionnelle | Optionnelle | Pas au cœur (règles, tâches planifiées) | Au cœur : API Claude côté serveur |
| Base par défaut | D1 | D1 | D1 | D1 (Supabase si comptes multi-rôles) |
| Accès par défaut | Public | **Privé par email** (Cloudflare Access) | Public + comptes | **Code d'accès** pendant la bêta |
| Interdits | Copier marque, textes, code, visuels de la référence | Données personnelles sans base légale RGPD | — | Agent qui agit sans validation humaine sur un point à risque |
