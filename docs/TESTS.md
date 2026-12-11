# Tester le Revenant en jeu

Tout passe par le menu de debug. Tape `/function rvn:debug` dans le chat (il faut être opérateur, donc activer les triches en solo). Les boutons sont cliquables, et les deux lignes cyan en bas du menu montrent l'état actuel.

Coche chaque ligne quand elle marche, et note ce qui ne va pas.

Raccourcis du menu :
- **Palier** : rangée « Emprise », de [0] à [V].
- **Une voie entière** : rangée « Serment ». Chaque bouton vide l'arbre puis achète toute la branche, clé comprise (touche K pour vérifier).
- **Niveau max** : [TOUT AU MAX] donne Emprise V, Ascension 250, netherite, Ossuaire plein et les légendes. Choisis ensuite un serment.
- **Repartir de zéro** : [Vider l'arbre], puis [Réinitialiser].

## 1. Le HUD

- [ ] Avec une armure (bouton `[Fer ×4]`), le médaillon est opaque. Sans armure (`[Ombre]`), il devient translucide.
- [ ] `[Ancrage 100 %]` puis `[Ancrage 5 %]` : la barre cyan et le nombre « xx/100 » suivent.
- [ ] `[+50 portées]` : la barre violette des âmes avance, et le compteur à la flamme aussi.
- [ ] `[Emprise +1]` : le chiffre romain de la plaque change (◆, I … V).
- [ ] Après une capacité, un voile monte sur sa case du losange pendant la recharge.
- [ ] Le HUD reste lisible avec l'échelle d'interface 2, 3 et 4.
- [ ] Le HUD bouge : le halo respire, le courant défile dans les barres, les flammes vacillent, le cœur bat.
- [ ] Losange du haut (Frappe) : il s'éteint après un Écrasement, puis se rallume avec ses étincelles.
- [ ] Losange de droite (Serment) : sceau fermé sans serment, puis l'icône de ton serment.
- [ ] Losange du bas (Voile) : œil terne sous 5 âmes portées, porte dans les Confins.
- [ ] Une case en recharge affiche ses secondes restantes.
- [ ] Les pastilles sous les compteurs apparaissent avec leur minuteur : Fondu, Coquille, Marée, Jugement, écho.
- [ ] Losange de gauche (Légion) : il appelle en violet près d'un écho (bouton `[Écho : soldat]`), et ses pointes s'allument une par ombre levée.

## 2. L'Ascension

- [ ] `[+1]`, `[+5]`, `[+25]` : la vie max monte, mais de moins en moins (palier = racine du rang).
- [ ] Le rang s'affiche à côté du chiffre romain.
- [ ] Les titres apparaissent aux rangs 10, 25, 50, 100 et 250.
- [ ] `[+500 déposées]` puis `[Acheter un rang (vrai coût)]` : ça coûte 400 + 100 × rang, et refuse s'il manque des âmes.
- [ ] `[Retour à 0]` : la vie max revient à la normale.
- [ ] Une ombre levée après l'Ascension a plus de vie et frappe plus fort.

## 3. Le Linceul (assassin)

- [ ] `[+20 points de Voie]`, puis K : le Serment du Linceul ferme bien les quatre autres serments.
- [ ] Active 2, debout : tu deviens invisible 6 s, avec de la fumée.
- [ ] `[Mannequin]` : le premier coup depuis le Fondu fait 6 de plus qu'un coup normal (lis les PV en bas de l'écran), et tu réapparais.
- [ ] Lame invisible : accroupi, tes coups font +30 %.
- [ ] Marque funèbre : le mannequin brille 8 s après un coup, et prend +20 %.
- [ ] `[Mannequin à 25 %]` avec Sentence : +5 dégâts.
- [ ] `[Pas fantôme oui/non]` : pendant le Fondu, Vitesse II et pas de dégâts de chute.
- [ ] `[L'Invisible oui/non]` : le Fondu dure 10 s, et tuer pendant le Fondu le prolonge et soigne.

## 4. Les ombres et leurs modèles 3D

- [ ] `[4 échos, un par modèle]`, puis Relève-toi sur chacun : soldat (heaume à cornes, épée), traqueur (capuche, dagues), colosse (défenses, masse), légende (couronne, grande épée).
- [ ] Les casques suivent la tête, les armes suivent le bras droit.
- [ ] Les yeux et les runes brillent dans le noir.
- [ ] Rien ne flotte à côté du corps et rien n'est à l'envers. Si c'est le cas, envoie une capture.
- [ ] `[Renvoyer la Légion]` les fait disparaître.

## 5. Multijoueur (avec un deuxième joueur)

- [ ] Le deuxième joueur voit les modèles des ombres.
- [ ] La Marque funèbre est visible pour lui aussi.
- [ ] Le HUD n'apparaît que chez le Revenant.

## 6. Esprit, mort et Brèche

- [ ] Ton corps est un esprit translucide et des étoiles d'âme défilent lentement dedans (vue à la 3e personne, F5).
- [ ] `[Être défait]` (ou une vraie mort, par exemple dans la lave) : pas d'écran de mort. Tu arrives devant l'Autel, avec ton inventaire.
- [ ] La pastille « reformation » compte 30 s. Pendant ce temps, Accroupi + Active 2 répond que la Brèche est scellée.
- [ ] Ensuite, Accroupi + Active 2 dans les Confins propose 4 boutons : Là où j'étais, Overworld, Nether, End.
- [ ] Après une mort dans la lave, « Là où j'étais » te pose à côté, sur le dernier sol sûr, pas dans la lave.
- [ ] Le Nether et l'End te mènent à ta dernière position là-bas. Si tu n'y es jamais allé : un sol sûr dans le Nether, la plate-forme d'obsidienne dans l'End.

## 7. L'Appel (mieux à deux joueurs)

- [ ] `[Papier à mon vrai nom]` : donne le papier à un ami. Il allume un feu de camp des âmes et le jette dedans (Q) : il perd 3 cœurs.
- [ ] Le Revenant reçoit l'appel dans le chat, avec [Répondre] / [Refuser], et une pastille de 60 s.
- [ ] [Répondre] : tu arrives au feu, même depuis les Confins pendant la reformation. Ton ami reçoit Force et Résistance, et toi 10 âmes.
- [ ] Un papier renommé avec un faux nom : ton ami brille et s'affaiblit. Si tu le tues dans la minute : +25 âmes, et +1 dégât (Trempe d'âme, 5 au plus).
- [ ] À l'Autel, [Murmurer ton nom] : ton ami voit une lettre sur deux de ton nom.
- [ ] Seul : `[Appel au vrai nom]` et `[Appel au faux nom]` simulent un cercle à 5 blocs devant toi.

## 8. Prison des mondes, rivage des âmes, parchemins

- [ ] Entre dans un portail du Nether : tu es recraché à ton dernier sol sûr, avec le message « Le portail ne veut pas de toi ».
- [ ] La Brèche, dans les Confins, propose [Revenir dans l'Overworld] et [Descendre au rivage des âmes].
- [ ] [Rivage des âmes] : tu arrives dans une Vallée des âmes. Vérifie avec F3 que le biome est soul_sand_valley.
- [ ] Ensuite, la Brèche propose [Revenir dans le Nether].
- [ ] Sur le sable des âmes : Force et Résistance. Hors des Vallées : Faiblesse, et une âme portée en moins toutes les 10 s.
- [ ] `[Appel de sorcière]` puis [Répondre] : tu arrives dans l'Overworld, face à une sorcière qui brille. La tuer dans la minute rapporte 10 âmes.
- [ ] `[5 parchemins]` : l'onglet de progrès « L'Appel » se remplit.
- [ ] Un ami sans les parchemins I à III : son papier dans le feu ne fait que « Le feu bleu ne te connaît pas ».
- [ ] Ouvre un coffre de forteresse du Nether ou de bastion (une nouvelle partie de la structure) : un parchemin peut y être.

## 9. Vue des âmes, relief des Confins, avatar vivant

- [ ] La nuit ou dans une grotte, l'écran vire au gris-bleu froid, avec des bords sombres. F4 coupe et rallume le filtre.
- [ ] Les créatures à moins de 20 blocs sont cernées de bleu, même derrière un mur. Un ami ne voit pas ce contour.
- [ ] En pleine lumière, pas de filtre.
- [ ] Les Confins dans un **nouveau monde** : collines, et des biomes différents (F3 montre rvn:bone_dunes, rvn:soul_marsh...). L'Autel est posé sur une clairière plate.
- [ ] Figura : ton skin se reconnaît, teinté de bleu et translucide. Sans armure, laisse l'Ancrage baisser : sous 50 %, le corps pâlit et perd des âmes ; sous 20 %, il tremble et part en cendres.
- [ ] Figura : `[Être défait]` fait s'effondrer le corps en éclats d'âme. La reformation fait converger des flammes bleues vers toi, et un appel en attente fait tourner un cercle de feu bleu à tes pieds.

## 10. Parvis, vivants défaits, vision stable, possession

- [ ] `[Rebuild my lobby]` (debug) : place ronde, allées, lanternes, flèche avec feu de signal au nord, colonne d'âmes visible de loin.
- [ ] Menu de l'Autel : cadre, sections, aucune clé brute (« rvn.… »). [Boussole de l'Autel] te donne une boussole qui pointe vers l'Autel.
- [ ] Un cochon ou un villageois amené dans les Confins se défait. Un zombie ou un squelette, non.
- [ ] La nuit, passe devant une torche : le filtre ne clignote plus. Il s'éteint 3 s après être revenu en pleine lumière.
- [ ] Possession d'un zombie, puis d'un golem de fer : l'actionbar affiche chances et durée, plus faibles pour le golem. Plus de chute lente en possédant.
- [ ] Figura : ton skin se lit nettement, teinté de bleu pâle.

## 11. Éveil, cinématiques, arrivée sûre, Marée

- [ ] `[Become Mortal]` (debug), puis meurs (lave, chute, zombie) : le cœur s'arrête, l'écran s'éteint, puis tu te réveilles dans les Confins avec le titre « REVENANT », et ton nom d'esprit s'affiche après.
- [ ] `[Replay arrival]` : tu apparais aveuglé, puis tu es posé sur le parvis pendant que la caméra tourne vers la flèche. Tu n'arrives jamais dans le sol.
- [ ] Dans un nouveau monde, l'écran des origines propose « Mortel » et plus « Revenant ».
- [ ] Marée (3 charges) au milieu de plusieurs zombies : ils prennent des dégâts toutes les secondes, même juste après un coup d'épée.
- [ ] Les murmures (« ✦ ») apparaissent une seule fois chacun.

## 12. Origine déguisée, Confins vivants

- [ ] Nouveau monde : la page « Mortel » ne montre rien du Revenant (pain, deux traits anodins, « D'habitude. »).
- [ ] Va loin du parvis dans les Confins (terrain neuf) : colonnes brisées, piliers d'os, lanternes d'âmes.
- [ ] Des lueurs d'âmes dérivent autour de toi ; marche dedans : +2 âmes, un son, et un murmure la première fois.

## 13. Le Pacte

- [ ] Seul : `/function rvn:debug`, puis `[Seal with me]`. Tu reçois le Contrat scellé et le message « LIÉ ».
- [ ] Accroupis-toi avec le Contrat en main : le menu des ordres s'ouvre.
- [ ] Teste chaque ordre :
  - *Viens* : avertissement, puis téléportation 5 s après.
  - *Garde-moi* : Résistance et Force.
  - *Moissonne* : de l'XP pour chaque âme.
  - *Ordonne* : boutons [Obéir] / [Se parjurer].
  - *Libère-le* : +20 âmes.
- [ ] *Se parjurer* : tu perds la moitié des âmes que tu portes et tu es affaibli. Un nouvel appel par ton vrai nom ne te parvient plus.
- [ ] À deux joueurs : un vrai appel. L'invocateur voit les deux prix. Paie avec le sang : le Revenant tombe à −3 cœurs, et les retrouve à la fin.
- [ ] À deux joueurs : le contractant tue des créatures, et le Revenant gagne 1 âme par créature. Si le contractant meurt, le Revenant gagne +25.

## 14. Le Nom scellé

- [ ] À l'éveil, ton nom s'affiche brouillé. Le texte change sans cesse et on ne peut pas le lire.
- [ ] À l'Autel, section « La voix » :
  - *[Court] / [Long]* et les 4 teintes changent l'aperçu ;
  - *[Graver une Empreinte]* te donne un papier brillant au nom illisible.
- [ ] À deux joueurs : donne l'Empreinte à ton ami. Il la jette dans un feu de camp des âmes, après avoir lu 3 parchemins. Tu reçois un vrai appel.
- [ ] Réponds : tu vois [Des années] [Du sang] [Une âme]. Choisis, puis ton ami voit [Accepter] / [Refuser].
- [ ] *[Brûler ton nom · 60]*, puis ton ami rejette une ancienne Empreinte : c'est un faux appel.
- [ ] *[Laisser tomber une Empreinte]* : un papier apparaît aux pieds d'un vivant tiré au hasard.
