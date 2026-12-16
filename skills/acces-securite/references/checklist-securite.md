# Checklist sécurité

- [ ] Aucun secret dans le code ni dans Git (`verifier_secrets.sh` sans alerte)
- [ ] `.dev.vars` dans `.gitignore`, `.dev.vars.example` sans valeurs
- [ ] Tous les secrets attendus « rempli » en ligne
- [ ] Mode d'accès testé : un essai qui passe, un essai refusé (codes HTTP notés)
- [ ] Données filtrées par propriétaire côté serveur (test à deux comptes)
- [ ] Requêtes SQL préparées
- [ ] Clé IA côté serveur seulement, quota par jour en place
- [ ] Turnstile sur tout formulaire public
- [ ] `/health` ne montre aucune valeur de secret
- [ ] Aucune donnée personnelle réelle dans la base de test
