# Exemple B — « Congés 8 » (solution interne)

> Exemple **inventé**. Liens `exemple.test` fictifs. Entrée : `tests/exemples/B-solution-interne.json`.
> **Attendu : GO, 80 à 88/100 (calcul : 84), confiance moyenne. Accès privé par email (Cloudflare Access).**

```markdown
CARNET DE BORD — v3 — 2026-12-16 — étape : validation
1. MOI : Sandrine, gérante · 2 h/semaine · équipe de 8 · visage en vidéo : non
2. INTENTION : simplifier un process interne
3. APPROCHE : B solution interne — seuls mes 8 salariés et moi l'utilisent
4. DOULEUR (coût de la tâche) : la gérante · chaque fin de mois et à chaque demande · 6 h/mois au total · 30 €/h [hypothèse] · ROI calculé : 180 €/mois récupérés pour 25 €/mois d'outil (multiple 7,2) · ses mots : « je recopie les mails dans un tableur » / « deux personnes posent la même semaine et je le vois trop tard » / « je ne sais jamais combien de jours il reste à chacun »
5. PREUVES :
   - B · entretien gérante · https://exemple.test/notes/entretien-gerant-conges · 2026-12-02
   - B · relevé de temps de novembre · https://exemple.test/notes/releve-temps-conges-novembre · 2026-12-02
   - B · liste des 8 salariés concernés · https://exemple.test/notes/liste-salaries · 2026-12-02
6. PRODUIT : chaque demande de congé au même endroit, validée en un clic, sans chevauchement
   V1 : (1) le salarié pose une demande (dates) (2) il voit ses demandes et leur statut (3) la gérante voit toutes les demandes (4) elle valide ou refuse (5) alerte si deux absences se chevauchent
   Plus tard : export pour la paie, solde de jours · Jamais : données médicales, motif des absences
   Qui fait quoi : logiciel range et alerte · humain valide
7. ROI : 6 h × 30 € = 180 €/mois · 9 utilisateurs
8. ACCÈS : privé par email (Cloudflare Access, 9 adresses) · données sensibles : oui (données de salariés)
9. SCORE : 84/100 · GO · confiance moyenne
10. EN LIGNE : à remplir par l'orchestrateur
11. DÉCISIONS : pas de motif d'absence stocké (RGPD) · Access plutôt que comptes maison · D1 suffit (2 rôles simples)
12. PROCHAINE ÉTAPE : lancer l'orchestrateur, lien privé prêt le 2026-12-16
```

## Ce que la démo prouve
ROI interne, accès réservé, aucune donnée visible de l'extérieur : un email non autorisé est refusé par Cloudflare, et un appel direct sans jeton reçoit 403.

## Point RGPD à dire à l'oral
Données de salariés = données personnelles. Base légale, durée de conservation et information des salariés à écrire **avant** l'usage réel. Pas de motif d'absence (risque de donnée de santé).
