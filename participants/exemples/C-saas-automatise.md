# Exemple C — « Rappel RDV » (SaaS automatisé)

> Exemple **inventé**. Liens `exemple.test` fictifs. Entrée : `tests/exemples/C-saas-automatise.json`.
> **Attendu : GO, 75 à 80/100 (calcul : 76,5), confiance moyenne. Public + comptes.**

```markdown
CARNET DE BORD — v3 — 2026-12-16 — étape : validation
1. MOI : Inès · 8 h/semaine · seule · visage en vidéo : oui
2. INTENTION : valider une création
3. APPROCHE : C SaaS automatisé — étapes identiques, données lisibles, résultat mesurable, mais une règle fixe suffit (rappel la veille) : pas besoin d'IA
4. DOULEUR : gérante de salon de coiffure indépendant (2 à 5 personnes) · chaque jour · 8 rendez-vous manqués/mois [hypothèse] · 0,75 h perdue à chaque fois · 40 €/h de chiffre perdu [hypothèse] · coût mensuel calculé : 240 € · ses mots : « les clientes oublient, le créneau reste vide » / « je passe ma pause à envoyer des messages » / « je ne sais plus qui a confirmé »
5. PREUVES :
   - B · fil d'un groupe de coiffeurs sur les rendez-vous manqués · https://exemple.test/groupe-coiffeurs/fil-lapins-rdv · 2026-11-12
   - A · tarifs d'un logiciel de rendez-vous concurrent · https://exemple.test/tarifs-logiciel-rdv-concurrent · 2026-11-25
   - B · entretiens avec 3 salons · https://exemple.test/notes/entretiens-3-salons · 2026-11-28
6. PRODUIT : moins de créneaux vides, sans y passer ta pause
   V1 : (1) la cliente réserve un créneau (2) le salon voit son planning du jour (3) rappel automatique la veille à 18 h (4) la cliente confirme ou annule en un clic (5) le créneau annulé se libère
   Plus tard : SMS, acompte · Jamais : revente des données clientes
   Qui fait quoi : logiciel planifie et rappelle · humain gère le salon
7. OFFRE : 29 €/mois · multiple 8,3 · 3 concurrents lus · canal : groupes locaux de coiffeurs
8. ACCÈS : public + comptes (un compte par salon) · données sensibles : non (nom, téléphone, email des clientes : données personnelles simples)
9. SCORE : 76,5/100 · GO · confiance moyenne
10. EN LIGNE : à remplir par l'orchestrateur
11. DÉCISIONS : C et pas D : la règle « rappel la veille » ne demande aucun jugement · email d'abord, SMS plus tard
12. PROCHAINE ÉTAPE : lancer l'orchestrateur, lien public de test le 2026-12-16 (après point de contrôle)
```

## Ce que la démo prouve
Un automate sans IA au cœur : une tâche planifiée (cron) qui tourne seule. Rappel : les crons Cloudflare sont en heure UTC.

## À dire à l'oral
Les emails réels demandent un domaine vérifié. Pendant la formation, les rappels restent en mode test.
