import sys; sys.path.insert(0,'/home/user/decks')
from lib import *
from diag import *
N=node
D=Deck('m4','Développer avec l’IA','Module 4 – Développer avec l’IA – Formation Orchestrateur',[
("Ouverture","cover"),("Bloc 1 : choisir, douleur, preuves, verdict","b1"),("Bloc 2 : le prompt qui grandit","b2"),
("Bloc 3 : l’orchestrateur fait le job","b3"),("Bloc 4 : vérifier sans savoir coder","b4"),("Bloc 5 et clôture","b5")])

D.cover('cover','Module 4 · Développer avec l’IA','De l’idée<br>à l’app <em>en ligne</em>.','Pilotée par un orchestrateur. Toi, tu décides.','Tu repars avec',
 ['🧭  Un verdict GO / NO GO chiffré','🔗  Une app en ligne avec un lien de test','🧪  Un rapport de tests que tu sais lire','📓  Ton carnet de bord à jour'],
 'Ouverture 0:00. Vérifier le pack (Ex. 0, P-0). On ne promet pas un business qui encaisse en 3 h : paiement réel, pages légales et ouverture au public viennent après, avec le pack.')
D.slide('these','La thèse','3 minutes','Construire ne coûte <em>presque plus rien</em>.',
 vs(('🧱','Avant','des semaines de code<br>le build était le goulot'),('🎯','Maintenant','le build prend une heure<br>restent le bon choix et la distribution'))+
 meta('🏗️','Quand les briques sont gratuites, ce qui coûte cher, c’est de construire la mauvaise maison.'),
 notes='Thèse en 3 min. Conséquence : on passe plus de temps à décider quoi construire qu’à construire. D’où la première heure entière sur le choix, la douleur, les preuves.')
D.slide('regles','Les 3 règles','Toute la session','Trois règles, <em>pas une de plus</em>.',
 pics([N('📓','Le carnet','tout passe par lui','c1'),N('🔀','Deux modes','Discuter, puis Construire','c2'),N('🔎','La preuve','A, B, C ou D','c3',True)])+
 meta('🧑‍✈️','Un pilote ne décolle pas sans sa check-list. Le carnet, c’est ta check-list.'),'lav',
 'Carnet : la mémoire du projet, l’orchestrateur le lit et l’écrit. Deux modes jamais mélangés : étapes 0 à 5 on discute, aucun fichier de code ; étapes 6 à 9 on construit seulement ce qui est décidé. Preuve : toute affirmation porte un niveau A/B/C/D.')
D.slide('parcours','Le parcours','3 heures','Chaque bloc, <em>un cran</em> de délégation en plus.',
 flow([N('🧭','Choisir','approche + verdict','c1'),N('🌱','Le prompt','v1 → v3','c2'),N('🎼','Orchestrer','de A à Z','c3'),N('🧪','Vérifier','sans coder','c4'),N('🔁','Ajuster','P-FINAL','c5',True)])+
 meta('🚲','Au début tu pédales seul. À la fin tu donnes une ligne et ton carnet, l’orchestrateur rend un lien.','Fil rouge'),'amber')

D.div('b1','Bloc 1','Choisir avant<br>de <em>construire</em>.','Approche, douleur, preuves, verdict.','55′','MINUTES','0:10 → 1:10','Bloc 1a choisir l’approche (Ex. 1), 1b douleur et preuves (Ex. 2-3), 1c GO/NO GO en live (Ex. 4).')
D.slide('arbre','L’arbre de décision','Ex. 1','Qui utilise l’app, et <em>pourquoi</em> elle existe ?',
 steps([('Q1 · Qui l’utilise ?','Moi ou mon équipe → <b>B. Solution interne</b>. Des clients → Q2.'),
        ('Q2 · Une app équivalente encaisse déjà ailleurs ?','Oui, et je la reprends pour un autre public, une autre langue, un autre prix → <b>A. Copie d’app</b>.'),
        ('Q3 · Travail répétitif + données lisibles + résultat mesurable ?','L’IA en fait l’essentiel, un humain valide → <b>D. SaaS agentique</b>. Sinon → <b>C. SaaS automatisé</b>.'),
        ('Rien ne se mesure ? Le besoin change à chaque client ?','Ne construis pas maintenant, ou vends un <b>service</b>, pas un logiciel.')]),'lav',
 'Corriger les 6 cas à l’oral avec l’arbre. Piège classique : confondre C et D. La question qui tranche : est-ce que l’IA fait l’essentiel du travail et un humain valide ? Si non, c’est C. Transversal : pour toute approche externe, une page de test (promesse + prix + liste d’attente) peut passer avant l’app.')
D.slide('approches','Les 4 approches','Fiches','Quatre approches, <em>quatre modèles</em> prêts.',
 cards([('A','Copie d’app','Une app qui encaisse déjà, reprise pour un autre public. Accès public.','t-pink'),
        ('B','Solution interne','Pour toi ou ton équipe. Accès privé par email (Cloudflare Access).','t-lav'),
        ('C','SaaS automatisé','Le même travail, chaque jour, sans IA au centre. Tâche planifiée.','t-blue'),
        ('D','SaaS agentique','L’IA propose, l’humain valide. Accès par code, quota d’IA par jour.','t-amber')],cols=4)+
 call('Chaque approche a son modèle d’app prêt à déployer sur Cloudflare. L’orchestrateur part de lui, pas d’une page blanche.'),'',
 'Modèles dans templates/ : copie-app, solution-interne, saas-automatise, saas-agentique. Tous testés en local la veille (santé, accès, refus).')
D.slide('douleur','La douleur se chiffre','Ex. 2 · règle des 3 fois','Si ça ne coûte rien, ça ne <em>se vend</em> pas.',
 flow([N('⏱️','Temps perdu','par fois × fréquence','c1'),N('💶','Coût horaire','de la personne','c2'),N('📅','Coût / mois','325 €','c3'),N('🏷️','Ton prix','49 €','c4'),N('✖️','Multiple','×6,6','c5',True)])+
 meta('📏','Règle : la douleur doit coûter au moins 3 fois ton prix. En dessous, le client ne bougera pas.','La règle'),'amber',
 'Exemple D calculé par cout_douleur.py : 325 €/mois de douleur pour un prix de 49 €, multiple 6,6, la règle des 3 fois passe. Le modèle propose les hypothèses, le script fait le calcul. Pour une solution interne (B), on compare au coût de l’outil : 180 €/mois, ×7,2.')
D.slide('preuves','Les niveaux de preuve','Ex. 3','Toutes les preuves <em>ne se valent pas</em>.',
 table(['Niveau','C’est quoi','Exemple','Ce n’est PAS'],[
  ['<b>A</b>','Un paiement observé','Précommande, concurrent qui vend, facture','« Je paierais »'],
  ['<b>B</b>','La voix du client, datée','Avis daté, fil de forum, entretien noté','Un avis sans date'],
  ['<b>C</b>','Un indice','Étude, statistique publique datée','Une stat sans source'],
  ['<b>D</b>','Une opinion','Intuition, réponse d’une IA','—']])+
 call('Sans lien ou sans date, tout retombe en D.',True),'lav',
 'Attention : score.py vérifie la forme (niveau, lien, date), pas que la preuve est vraie. Une fausse preuve trompe le score, et c’est le participant qui en paie le prix.')
D.slide('score','Le verdict','Ex. 4 · moment wow n°1','Le modèle propose. <em>Le code décide.</em>',
 cards([('GO','≥ 75 / 100','On construit. Le carnet passe en mode Construire.','t-pink'),
        ('À RETRAVAILLER','55 à 74','On renforce : les 3 leviers les plus rentables sont donnés.','t-amber'),
        ('STOP','< 55 ou éliminatoire','Douleur, capacité à payer ou accès utilisateurs ≤ 3 : on arrête.','t-red')])+
 call('Sans preuve A ou B valide, une note est plafonnée à 5. Contester ne marche qu’avec un fait nouveau.'),'amber',
 'Deux idées de volontaires à l’écran, dont une qui prend STOP (sinon piège « créativité » : 55, STOP éliminatoire douleur 3). Montrer le tableau proposé / retenu. Un participant insiste sans fait nouveau : le score ne bouge pas. Il apporte un avis daté avec lien : le plafond saute.')

D.div('b2','Bloc 2','Le prompt<br>qui <em>grandit</em>.','On délègue quand le carnet est complet.','v3','PROMPT','1:20 → 1:50','Pendant la pause, l’orchestrateur a tourné en fond sur l’exemple B. Montrer le lien privé qui s’ouvre et l’email non autorisé refusé.')
D.slide('v1v3','v1 → v2 → v3','Ex. 5','Plus le carnet est plein, <em>moins</em> tu écris.',
 cards([('v1','« Fais-moi une app »','Une ligne. Le modèle invente tout : public, fonctions, accès. Résultat au hasard.','t-red'),
        ('v2','+ le contexte','Qui, quelle douleur, quelles 5 fonctions. Mieux, mais tu restes le chef de chantier.','t-amber'),
        ('v3','Une ligne + le carnet','« Lance l’orchestrateur sur mon carnet. » Il pose les questions qui manquent et s’arrête aux décisions.','t-pink')])+
 meta('🧑‍🍳','On ne donne pas « fais à manger » au chef. On lui donne le menu, les allergies et le nombre de couverts.'),'lav',
 'Prompts v1, v2, v3 dans prompts-a-copier.md. La règle à retenir : on délègue le code seulement quand le projet, la fonctionnalité et la demande sont cernés dans le carnet.')
D.slide('demob','Démo exemple B','Lien privé','Une app interne, <em>fermée</em> à tout le monde sauf l’équipe.',
 flow([N('📓','Carnet B','solution interne','c2'),N('🎼','Orchestrateur','en fond, pendant la pause','c3'),N('🔐','Accès privé','par email','c1'),N('✅','Email autorisé','ça s’ouvre','c5'),N('⛔','Email inconnu','refusé','c6',True)]),'blue',
 'Si le déploiement n’a pas pu se faire, montrer la version locale et le rapport. Ne jamais dire « c’est en ligne » sans l’avoir ouvert devant eux.')

D.div('b3','Bloc 3','L’orchestrateur<br>fait le <em>job</em>.','Une ligne, un carnet, un lien.','10','ÉTAPES','5 points de contrôle','Ex. 6 avec P-6. Moment wow n°2 : exemple D de bout en bout.')
D.slide('machine','La machine à étapes','orchestrateur-produit','Il enchaîne. <em>Tu valides</em> aux moments clés.',
 table(['Étape','Ce qu’il fait','Toi'],[
  ['0','Lit le carnet, pose les questions manquantes une par une','—'],
  ['1','Choisit l’approche','<b>Tu confirmes</b>'],
  ['2 – 3','Douleur, preuves, avocat du diable, verdict','<b>Tu lis le verdict</b>'],
  ['4 – 5','Copie d’app si A, puis dossier de build','<b>Tu valides la V1 et l’accès</b>'],
  ['6 – 8','Base, build, sécurité, tests','3 échecs : il s’arrête'],
  ['9 – 10','Déploie, écrit le rapport, met le carnet à jour','<b>Avant tout accès public</b>']]),'lav',
 'Points de contrôle humains : approche, verdict, périmètre V1 et mode d’accès, passage en public, toute dépense réelle. Le reste est délégué. L’état est sauvegardé dans etat.json : on peut reprendre plus tard avec P-6b.')
D.slide('controle','Les points de contrôle','Ce qui reste à toi','Tout est délégué, <em>sauf</em> ces décisions.',
 pics([N('🧭','Approche','A, B, C ou D','c1'),N('⚖️','Verdict','GO, à retravailler, STOP','c2'),N('📐','V1 + accès','5 à 8 fonctions','c3'),N('🌍','Public','ouvrir à tous','c4'),N('💳','Dépense','tout euro réel','c6',True)])+
 meta('🚗','Le pilote automatique tient la route. Toi, tu gardes la main sur le volant aux carrefours.'),'amber')
D.slide('demod','Démo exemple D','Moment wow n°2','« Avis prêts » : l’IA rédige, <em>l’humain valide</em>.',
 flow([N('📝','Colle un avis','client mécontent','c1'),N('🤖','L’IA propose','une réponse','c2'),N('✅','Tu valides','ou tu corriges','c3'),N('📋','Tu copies','et tu publies','c4'),N('🔑','Accès par code','quota par jour','c5',True)])+
 meta('🛟','Build en direct de plus de 6 min ou qui casse : on bascule sur la version déployée la veille.','Plan B'),'blue',
 'Démo 2 dans 04-demo-live.md. Montrer : sans code → refusé, mauvais code → refusé, 5e essai → bloqué, bon code → l’app s’ouvre. Chaque utilisateur ne voit que ses brouillons. À 2:25 tout le monde s’arrête, l’orchestrateur sauvegarde.')

D.div('b4','Bloc 4','Vérifier<br>sans savoir<br><em>coder</em>.','On refuse un « c’est fait » sans preuve.','3','STATUTS','vu · non vu · échec','Ex. 7 : téléphone, mauvais code, lecture du RAPPORT-QA, correction en direct avec P-7.')
D.slide('qa','Le rapport de tests','RAPPORT-QA','Trois statuts. <em>Un seul</em> compte comme preuve.',
 cards([('VU','Testé, avec preuve','Une capture, une réponse HTTP, un lien ouvert. Ça, c’est fait.','t-pink'),
        ('DÉCLARÉ, NON VU','Affirmé sans preuve','« Ça marche » sans capture ni sortie. Ça ne compte pas.','t-amber'),
        ('ÉCHEC','Testé, raté','On corrige, on reteste. Au 3e échec, l’orchestrateur s’arrête et explique.','t-red')])+
 call('Ta question au rapport : « Montre-moi la preuve. » Pas de preuve, pas de « fait ».',True),'amber')
D.slide('toi','Tes 3 tests à la main','Ex. 7','Trois gestes que <em>tout le monde</em> sait faire.',
 pics([N('📱','Sur ton téléphone','le lien s’ouvre ?','c1'),N('🔑','Mauvais code','refusé ?','c2'),N('🕵️','Autre compte','tes données cachées ?','c3',True)])+
 meta('🏠','Tu n’as pas besoin d’être plombier pour vérifier que l’eau coule et que la porte ferme à clé.'),'lav')

D.div('b5','Bloc 5','Dernier<br><em>ajustement</em>.','L’orchestrateur relit tout depuis la v0.','P','FINAL','2:45 → 3:00','Ex. 8 avec P-FINAL, puis clôture et remise du pack.')
D.slide('pfinal','P-FINAL','Ex. 8','Une relecture, <em>de la v0 au lien</em>.',
 steps([('Relit le carnet en entier','Ce qui a changé depuis la v0, ce qui reste en hypothèse.'),
        ('Met à jour les sections 9 à 12','Verdict, tests, lien, prochaines étapes.'),
        ('Sort ton plan terrain sur 14 jours','Qui contacter, quoi demander, quel fait nouveau aller chercher.')]),'lav')
D.slide('avant','Avant le public','La ligne rouge','Avant d’ouvrir à <em>tout le monde</em>.',
 checklist(['Pages légales : mentions, confidentialité','Paiement réel testé, pas en mode test','Un test terrain réussi avec un vrai utilisateur','Secrets hors du code, jamais dans le chat','Accès public validé par toi','Toute dépense validée par toi']),'amber',
 'Ce qu’on ne fait pas en 3 h : ouvrir au public, encaisser. Le pack contient le plan terrain 14 jours et la page de test d’audience.')
D.slide('pack','Ce que tu emportes','Le pack','Tout ce qu’il faut pour <em>continuer seul</em>.',
 cards([('16','Skills','dont l’orchestrateur, à installer en un plugin.','t-pink'),
        ('4','Modèles d’app','Cloudflare, un par approche, prêts à déployer.','t-lav'),
        ('1','Carnet de bord','la mémoire de ton projet.','t-blue'),
        ('14','Jours de terrain','le plan pour aller chercher tes preuves A et B.','t-amber')],cols=4),'',
 'Remise du pack complet via la page de distribution (email + code de la formation). Formulaire de fin.')
D.cover('fin','Module 4 · Clôture','Tu décides.<br>Il <em>construit</em>.','Prochaine étape : un test terrain réussi.','Dans les 14 jours',
 ['📞  5 entretiens avec ton client cible','🔎  1 preuve A ou B nouvelle','🔁  P-6b pour reprendre ton projet'])
print(D.write('/home/user/decks/m4'))
