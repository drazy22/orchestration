# Bugs intermittents (écran blanc, crash au démarrage, « ça marche parfois »)

## Combien d'essais ?

| Taux estimé | Pour voir le bug au moins une fois (95 %) | Pour conclure qu'un correctif marche (0 échec) |
|---|---|---|
| 10 % | 29 | 50 |
| 5 % | 59 | 100 |
| 1 % (3 sur 300) | 299 | 500 |
| 0,5 % | 598 | 1 000 |

`boucle_lancements.py --taille <taux>` refait ce calcul. 0 échec sur 300 ne veut pas dire « corrigé » : la règle de trois dit seulement que le taux réel est sans doute sous 1 %. Pour un bug qui était à 1 %, c'est trop peu.

## Ce qui doit être identique avant et après le correctif
Même machine, même version de l'OS, même façon de lancer (à froid ou non), même commande de vérification, même nombre d'essais au minimum. Sinon la comparaison ne vaut rien.

## Détecter l'écran blanc sans regarder
Du plus fiable au moins fiable :
1. Un test d'interface qui attend un élément précis du premier écran (Playwright `_electron`, XCUITest, WinAppDriver) avec un délai fixe.
2. Une ligne écrite par l'app quand son premier écran est prêt (à ajouter si elle n'existe pas : c'est un diff, donc accord d'abord).
3. Une capture d'écran de la fenêtre, comparée à une capture de référence (taux de pixels blancs).

## Causes fréquentes d'un écran blanc rare
- Le rendu commence avant qu'une donnée soit prête (fichier, base locale, configuration, réponse réseau) : course au démarrage.
- Une erreur JavaScript non attrapée au premier rendu (Electron, Tauri, webview) : regarder la console et le journal du processus de rendu.
- Un fichier de cache ou d'état corrompu par une fermeture brutale.
- Un délai réseau ou un service local qui démarre plus lentement que l'app.
- Deux instances lancées en même temps qui se disputent un verrou.

Chaque cause est une hypothèse à prouver, pas une conclusion.
