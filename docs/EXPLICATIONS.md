# Explications du projet Connect Four

Ce document explique, étape par étape, ce qu'on a fait et surtout **pourquoi**. Il est écrit pour être lu facilement par quelqu'un qui n'a pas vu le code. Il est mis à jour à chaque étape terminée.

## 1. Le sujet en deux phrases
Le Projet 4 demande de programmer le **Puissance 4** (7 colonnes, 6 lignes, il faut aligner 4 pions) avec une intelligence artificielle qui choisit ses coups grâce à l'algorithme **Minimax avec élagage alpha-bêta** (chapitre 4 du cours). L'application a deux modes : **Humain contre IA** et **IA 1 contre IA 2** (deux IA avec des heuristiques différentes).

L'énoncé impose deux classes :
- `ConnectFourBoard` : le plateau et les règles (`board`, `getPossibleMoves`, `makeMove`, `win`, `gameOver`, `heuristicEval`) ;
- `Play` : le déroulement (`humanTurn`, `computerTurn`, `MinimaxAlphaBetaPruning`).

## La formulation du jeu (question 1 de l'énoncé)
Formuler un jeu, c'est le décrire avec les mots du cours (chapitre 4, section 4.2.1).

| Élément | Puissance 4 | Dans le code |
|---|---|---|
| Joueurs | MAX = l'IA, MIN = son adversaire | `Play` |
| État | matrice 6 × 7 (0 = vide, 1 ou 2 = pion) et le joueur qui doit jouer | `board` |
| État initial S0 | plateau vide, le joueur 1 commence | `ConnectFourBoard()` |
| Actions | lâcher un pion dans une colonne non pleine (7 au plus) | `getPossibleMoves()` |
| `successorsFn(s, p)` | les couples (action, plateau obtenu) | `copier_plateau` + `makeMove` |
| `terminalTest(s)` | 4 pions alignés ou plateau plein | `gameOver()` |
| `utility(s)` | +1 si MAX gagne, −1 si MIN gagne, 0 si match nul | remplacée par `heuristicEval` |

L'arbre du jeu a un facteur de branchement d'au plus 7 et une profondeur d'au plus 42 : il est trop grand pour être exploré en entier. On limite donc la profondeur, et `heuristicEval` remplace `utility` (cours, section 4.2.3), avec ±100 000 pour une victoire.

## 2. Les fichiers
| Fichier | Rôle |
|---|---|
| `connect_four.py` | la classe `ConnectFourBoard` : **toutes** les règles du jeu sont ici et nulle part ailleurs |
| `heuristiques.py` | les 3 heuristiques (voir la section 4) |
| `play.py` | la classe `Play` et l'algorithme alpha-bêta (étapes 8 et 9) |
| `comparaison.py` | les mesures de l'écran « Comparer les IA » (bonus) |
| `gui.py` | l'interface Pygame (accueil, choix du mode, partie, comparaison, détails) |
| `theme.py` | le « design system » : couleurs, police, bois, cartes, boutons |
| `assets_loader.py` | chargement des images des personnages (têtes et pièces) |
| `main.py` | point d'entrée : `python main.py` |
| `test_core.py` | les tests (de simples `assert`) : `python test_core.py` |

**Pourquoi toutes les règles au même endroit ?** Si l'interface, l'IA et les tests recalculaient chacun « qui a gagné ? », on aurait trois versions possibles de la règle, donc des bugs. Ici, l'interface et l'IA *demandent* à `ConnectFourBoard`.

## 3. Étape par étape

### Étapes 1 et 2 — Le plateau et les règles (`connect_four.py`)
**Ce qu'on fait.** `board` est une matrice de 6 lignes × 7 colonnes. `0` = case vide, `1` = pion du joueur 1, `2` = pion du joueur 2. La ligne 0 est en haut, la ligne 5 en bas.

- `getPossibleMoves()` : pour chaque colonne qui n'est pas pleine, renvoie la case `(row, col)` où le pion tomberait, c'est-à-dire la case vide la plus basse. Il y a au plus 7 coups possibles.
- `makeMove(row, col, piece)` : pose le pion si `(row, col)` fait partie des coups possibles, sinon refuse (renvoie `False`). On ne peut donc pas tricher en posant un pion en l'air.
- `win(piece)` : on regarde les 69 groupes de 4 cases alignées, préparés à l'avance dans les 4 directions (droite, bas, deux diagonales). Si l'un d'eux contient 4 pions de `piece`, c'est gagné.
- `gameOver()` : vrai si quelqu'un a gagné, ou s'il n'y a plus de coup possible (match nul).

**Pourquoi 4 directions suffisent.** Un alignement se lit toujours dans un sens ; on part de son premier pion (en haut à gauche) et on regarde vers la droite, vers le bas ou en diagonale vers le bas. Les autres sens donneraient les mêmes alignements.

**Vérification.** `test_core.py` : plateau vide, chute des pions, coup refusé, colonne pleine, victoires dans les 4 directions et au bord, 3 pions ne suffisent pas, alignement coupé par l'adversaire, match nul.

*Petit ajout hors énoncé :* `getWinningLine(piece)` renvoie les 4 cases gagnantes. `win` s'en sert, et l'interface s'en sert pour tracer la barre dorée sur les 4 pions.

### Étapes 3 à 5c — L'interface
**Ce qu'on fait.** Une fenêtre Pygame avec trois écrans : accueil, choix du mode, partie. Le plateau est en bois avec 42 trous, la face avant passe devant les pions (on les voit tomber à travers les trous, comme sur un vrai Puissance 4). Les pièces sont des pièces de métal avec la tête du personnage. À droite, un panneau montre qui joue, le nombre de coups, le dernier coup et les infos de l'IA.

**Pourquoi.** Voir le jeu tôt permet de vérifier les règles à l'écran. Le style (bois, laiton, cartes) est celui du projet précédent (Knight's Tour) pour avoir une identité visuelle commune. Tout ce qui est apparence est dans `theme.py`, pour changer le style à un seul endroit.

### Étape 6 — Heuristique 1 : `heuristicEval(piece)`
**Le problème.** Minimax ne peut pas explorer tout l'arbre du jeu (beaucoup trop grand). Il s'arrête donc à une profondeur limite et, là, il lui faut un **nombre** qui dit « cet état est bon ou mauvais pour moi ». C'est le rôle de `heuristicEval`.

**Ce que dit le cours.** Dans le chapitre 4, Exemple 3 (Tic-tac-toe), l'heuristique est :

> HEURISTIC-EVAL(s) = X(s) − O(s)
> X(s) = nombre de lignes gagnantes encore possibles pour MAX, O(s) = celles de l'adversaire.

Une ligne gagnante est « encore possible » pour un joueur si elle ne contient **aucun pion de l'adversaire**.

**Notre adaptation au Puissance 4.** Une « ligne » est un groupe de 4 cases alignées. Il y en a **69** : 24 horizontales, 21 verticales, 12 diagonales et 12 anti-diagonales. On les calcule une seule fois au chargement du fichier (`FENETRES`). La fonction `compter_lignes` les parcourt et compte, pour chaque ligne, mes pions et ceux de l'adversaire (elle sert aussi à l'heuristique 2). Ensuite `heuristicEval` donne la note :

- si la ligne ne contient aucun pion adverse, elle compte pour moi ;
- si elle ne contient aucun de mes pions, elle compte pour l'adversaire ;
- résultat = mes lignes − lignes de l'adversaire.

**Exemple.** Plateau vide : chacun a 69 lignes, résultat 0. Je pose un pion en bas au centre : l'adversaire perd 7 lignes (4 horizontales, 1 verticale, 2 diagonales passent par cette case), donc le résultat vaut **+7** pour moi et **−7** pour lui. Un pion dans le coin ne bloque que 3 lignes : il vaut moins, ce qui correspond bien à l'intuition qu'il vaut mieux jouer au centre.

**Un ajout nécessaire : la victoire.** Avec la seule formule, un alignement de 4 pions ne vaut pas plus qu'une simple ligne possible, et l'IA ne chercherait pas à gagner. Si un joueur a déjà aligné 4 pions, la fonction renvoie donc `VICTOIRE` (100 000, bien plus grand que n'importe quelle valeur d'un plateau en cours de partie) ou `−VICTOIRE` si c'est l'adversaire.

**Pourquoi c'est efficace.** Les 69 lignes sont préparées une fois pour toutes. Une évaluation lit au plus 276 cases : environ 35 microsecondes. C'est important car Minimax appelle cette fonction des milliers de fois par coup.

**Vérification.** Tests : 69 lignes, plateau vide = 0, pion central = +7 / −7, pion de coin = 3, symétrie (ce qui est bon pour l'un est mauvais pour l'autre du même montant), victoire = ±`VICTOIRE`, une ligne bloquée par l'adversaire fait baisser la valeur.

### Étape 7 — Heuristique 2 : `heuristicEval2(piece)`
**Pourquoi une deuxième.** L'énoncé veut, dans le mode IA 1 contre IA 2, des IA avec des **heuristiques distinctes**. Le cours n'en donne qu'une (la 1). La 2 est donc notre idée.

**Le défaut de la 1.** Elle compte seulement les lignes encore *possibles*. Une ligne avec 1 pion vaut autant qu'une ligne avec 3 pions, alors que la deuxième est bien plus proche de la victoire.

**L'idée de la 2.** Comme dans le projet Sokoban, où l'heuristique 2 était plus riche que la 1 en mesurant la distance au but, ici une ligne vaut plus quand elle est proche d'être complète. Pour chacune des 69 lignes :
- sans pion adverse, elle rapporte selon mes pions dedans : 0 pion → 0 point, 1 → 1, 2 → 10, 3 → 100 ;
- sans pion à moi, elle fait perdre de la même façon selon les pions adverses.

On ajoute 3 points par pion dans la colonne du centre (qui est dans le plus de lignes possibles) et on en retire 3 par pion adverse au centre. Un joueur qui a gagné donne toujours ±`VICTOIRE`.

**Exemple.** Un seul pion en bas au centre : 7 lignes à 1 point + 3 (colonne du centre) = **10**. Trois pions alignés et ouverts : deux lignes à 100 points, donc beaucoup plus ; l'heuristique 1 ne ferait pas la différence entre 2 et 3 pions.

**Pourquoi les poids 1, 10, 100.** Chaque pion de plus dans une ligne rend la ligne beaucoup plus dangereuse : trois lignes à 2 pions (30 points) valent moins qu'une seule ligne à 3 pions (100 points), ce qui pousse l'IA à préparer des menaces plutôt qu'à les éparpiller.

**Vérification.** Tests : plateau vide = 0, pion central = ±10, symétrie, 3 pions valent plus que 2, victoire = ±`VICTOIRE`, et les deux heuristiques donnent des valeurs différentes sur un même plateau. Temps : 10 000 évaluations en 0,31 s.

### Étape 8 — L'IA réfléchit : `MinimaxAlphaBetaPruning` (`play.py`)
**Le principe (Figure 4.13 du cours).** L'IA est le joueur MAX : elle veut la valeur la plus grande. L'adversaire est MIN : il veut la plus petite. L'IA essaie chaque coup possible, puis chaque réponse de l'adversaire, puis sa réponse à elle, etc., jusqu'à la **profondeur** choisie. Aux feuilles (profondeur 0, ou partie finie), elle note la position avec `heuristicEval` (ou `heuristicEval2`). Elle remonte ensuite ces notes : MAX prend le maximum, MIN prend le minimum.

**L'élagage alpha-bêta.** `alpha` = la meilleure valeur que MAX peut déjà garantir, `beta` = la meilleure pour MIN. Dès qu'une branche ne peut plus changer le résultat, on arrête de l'explorer :
- pour MAX, si `v >= beta` : MIN ne laissera jamais arriver là, **coupure beta** ;
- pour MIN, si `v <= alpha` : MAX n'ira jamais là, **coupure alpha**.

Le résultat est exactement le même que le Minimax sans élagage, mais avec beaucoup moins de positions regardées.

**Comment c'est écrit.**
- `valeur_minimax(board, profondeur, alpha, beta, est_max)` est la fonction `MINIMAX_VALUE` du cours, recopiée ligne par ligne.
- `MinimaxAlphaBetaPruning()` est le noeud racine (MAX) : elle appelle la fonction ci-dessus pour chaque coup et retourne le coup `(row, col)` de plus grande valeur.
- Les « successeurs » du cours sont des **copies** du plateau (`copier_plateau`) : on joue le coup sur la copie, le vrai plateau n'est jamais touché. Pas besoin d'annuler un coup.
- L'heuristique est un paramètre de `Play` (1 ou 2). C'est ce qui permettra, à l'étape 10, de mettre deux IA différentes face à face.

**Une astuce qui ne change pas le résultat.** Les coups sont essayés du centre vers les bords (colonnes 3, 2, 4, 1, 5, 0, 6). Les bons coups sont souvent au centre : on trouve vite une bonne valeur, donc plus de branches sont coupées. L'algorithme reste celui du cours. À valeur égale, l'IA garde le coup le plus central.

**Le compteur `noeuds`.** Il compte les positions visitées. Il sert aux tests (prouver que l'élagage visite moins de positions) et à l'affichage dans le panneau.

**Vérification.** Tests : ordre des colonnes ; l'IA joue le coup gagnant immédiat ; l'IA bloque l'alignement de 3 de l'adversaire (avec les deux heuristiques) ; le plateau n'est pas modifié par la recherche ; pas de coup sur un plateau plein ; sur 4 plateaux et les 2 heuristiques, la valeur d'alpha-bêta est **identique** à celle d'un Minimax sans élagage, avec moins de noeuds. Temps depuis un plateau vide : profondeur 4 → 172 noeuds (0,01 s), profondeur 6 → 1 248 noeuds (0,10 s) avec l'heuristique 1.

### Étape 9 — Humain contre IA : `humanTurn`, `computerTurn` et l'interface
**La classe `Play`** reçoit le plateau de la partie et joue les coups dessus. L'IA est toujours le joueur 2 (Robot), l'humain le joueur 1 (Jack, qui commence).
- `humanTurn(col)` : le pion de l'humain tombe dans la colonne choisie. Retourne le coup `(row, col)`, ou `None` si la colonne est pleine (rien ne change, l'humain peut recliquer).
- `computerTurn()` : appelle `MinimaxAlphaBetaPruning()`, joue le coup trouvé sur le plateau et le retourne.

**Dans l'interface (`gui.py`).** Les règles ne sont pas réécrites : l'interface demande à `Play` de jouer, puis anime le pion qui tombe.
1. Tu cliques sur une colonne : `humanTurn(col)` joue le coup, le pion tombe (la case d'arrivée reste cachée pendant la chute).
2. Dès que le pion de Jack est posé et affiché, c'est le tour du Robot : `computerTurn()` choisit et joue son coup, et son pion tombe à son tour.
3. Si quelqu'un a aligné 4 pions ou si le plateau est plein, la partie s'arrête comme avant.

L'IA réfléchit après l'affichage du pion de Jack, pour qu'on le voie arriver avant le calcul. Profondeur utilisée : 4 coups (`PROFONDEUR_IA` dans `gui.py`), heuristique 1 (celle du cours). Le calcul prend moins d'un dixième de seconde.

**Vérification.** Tests : `humanTurn` pose le pion 1 et le fait monter colonne par colonne ; il refuse une colonne pleine sans rien modifier ; `computerTurn` pose un pion 2 ; `None` sur un plateau plein ; une partie complète Humain contre IA se termine sans erreur. Test de l'interface sans fenêtre : l'IA répond à chaque clic (0,03 s au plus par coup) et a gagné la partie contre des clics sans stratégie.

### Audit avant l'étape 10 — vitesse et fidélité
Avant d'aller plus loin, on a mesuré où l'IA perdait du temps (profil de la recherche). Le coupable : `getWinningLine`, appelée par `win` puis `gameOver` à **chaque noeud**, parcourait tout le plateau case par case et fabriquait des listes. Elle utilise maintenant les 69 lignes déjà préparées (`FENETRES`), et s'arrête dès qu'une ligne est complète. En plus :
- `gameOver` regarde la ligne du haut pour savoir si le plateau est plein (au lieu de recalculer les coups possibles) ;
- `makeMove` vérifie directement la case (vide, avec le sol ou un pion dessous) au lieu de construire la liste des coups ;
- `copier_plateau` copie les 6 lignes d'un coup.

Résultat : exactement les mêmes coups et le même nombre de noeuds qu'avant, mais **2,5 fois plus vite** (environ 31 µs par noeud au lieu de 80). Depuis un milieu de partie, la profondeur 6 prend 0,07 s (0,09 s avec l'heuristique 2). L'affichage coûte 2 ms par image (le budget à 60 images par seconde est de 16 ms).

Contrôle de fidélité : les règles ne vivent que dans `ConnectFourBoard` (l'interface et `Play` ne font que les appeler ; l'interface lit seulement les cases pour les dessiner), seuls `pygame` et la bibliothèque standard sont utilisés, et l'algorithme suit la Figure 4.13. Ce qui est ajouté en plus de l'énoncé : `getWinningLine` (barre de victoire), `copier_plateau`, le compteur `noeuds`, `heuristicEval2` (obligatoire : deux heuristiques distinctes) et l'ordre des colonnes du centre vers les bords.

### Étape 10 — IA 1 contre IA 2
Chaque IA a son propre objet `Play` sur le même plateau, avec son pion et son heuristique :
- **IA 1** (Robot, pion 1, joue en premier) : heuristique 1, celle du cours ;
- **IA 2** (robot méchant, pion 2) : heuristique 2.

Les deux utilisent Minimax alpha-bêta à la même profondeur (4), donc seule l'heuristique les distingue, comme le demande l'énoncé. La partie se joue toute seule : à chaque tour, l'IA dont c'est le tour appelle `computerTurn()`. Une pause après l'arrivée de chaque pion (0,7 s au réglage normal) permet de suivre la partie.

**À savoir.** Les deux IA sont déterministes (pas de hasard) : lancer deux fois la partie donne exactement la même partie. Le hasard n'est pas dans l'énoncé, on n'en a pas ajouté.

**Vérification.** Test : une partie complète IA 1 contre IA 2 se termine, chaque IA pose bien son propre pion, et les heuristiques sont différentes. Test de l'interface sans fenêtre : partie complète en 27 coups, gagnée par l'IA 1.

### Bonus (demandé) — Choisir son adversaire : Smart Jack ou Ganon Jack
Quand on choisit « Humain contre IA », une fenêtre demande **contre qui jouer**. Ce n'est pas dans l'énoncé : c'est un ajout demandé, qui réutilise ce qui existe déjà.
- **Smart Jack** (le Robot au bonnet vert) joue avec l'heuristique 1, celle du cours (il compte les lignes encore possibles).
- **Ganon Jack** (le robot méchant) joue avec l'heuristique 2 (il préfère les lignes presque complètes).

Même algorithme (Minimax alpha-bêta, profondeur 4) pour les deux : seule l'heuristique change, comme dans le mode IA 1 contre IA 2 (le Robot = IA 1, le robot méchant = IA 2, avec les mêmes heuristiques). Le choix est gardé quand on clique sur « Rejouer ». « Annuler » ferme la fenêtre. Dans `gui.py` : le dictionnaire `ADVERSAIRES` et la méthode `dessiner_fenetre_adversaire`.

### Étape 11 — Relecture de l'énoncé, ligne par ligne
On a repris l'énoncé et vérifié chaque demande contre le code (signatures lues par le programme, tests, parties jouées).

| L'énoncé demande | Où c'est | État |
|---|---|---|
| Plateau 7 colonnes × 6 lignes, pion qui tombe en bas de la colonne | `ConnectFourBoard`, `getPossibleMoves`, `makeMove` | fait |
| `board` : matrice à 0 au départ, puis 1 ou 2 | `ConnectFourBoard.board` (6 × 7, tout à 0) | fait |
| `getPossibleMoves()` | `connect_four.py` | fait |
| `makeMove(row, col, piece)` | `connect_four.py` (refuse un coup impossible) | fait |
| `win(piece)` : 4 alignés (horizontal, vertical, diagonal, anti-diagonal) | `connect_four.py`, testé dans les 4 directions | fait |
| `gameOver()` : victoire ou plateau plein | `connect_four.py`, testé (match nul compris) | fait |
| `heuristicEval(piece)` | `connect_four.py` : X(s) − O(s) du cours | fait |
| `humanTurn()` | `play.py` | fait, avec **une différence** (voir ci-dessous) |
| `computerTurn()` : coup choisi avec Minimax alpha-bêta | `play.py` | fait |
| `MinimaxAlphaBetaPruning()` | `play.py`, Figure 4.13 | fait |
| Mode Humain contre IA (alpha-bêta + heuristique) | `gui.py` | fait |
| Mode IA 1 contre IA 2, alpha-bêta, heuristiques distinctes | `gui.py` (heuristique 1 contre heuristique 2) | fait |

**La seule différence avec l'énoncé.** L'énoncé écrit `humanTurn()` sans rien entre les parenthèses. Dans le code c'est `humanTurn(col)` : l'interface graphique doit dire dans quelle colonne l'utilisateur a cliqué (dans un programme en console, la fonction aurait posé la question elle-même). Le rôle est le même : jouer le tour de l'humain.

**Ce qu'on a ajouté en plus de l'énoncé** (tout est dit dans les logs) : `getWinningLine` (barre dorée sur les 4 pions gagnants), `copier_plateau` (successeurs de la Figure 4.13), le compteur `noeuds`, l'ordre des colonnes du centre vers les bords, `heuristicEval2` (obligatoire : deux heuristiques distinctes), le choix de l'adversaire Smart Jack / Ganon Jack, et l'habillage de l'interface (accueil, personnages, animations).

### Bonus (demandé) — Réglage de la vitesse dans le mode IA 1 contre IA 2
Trois petits boutons sous « Rejouer » et « Menu » règlent la pause entre deux coups des IA : **Lent** (1,5 s), **Normal** (0,7 s, le réglage de départ) et **Rapide** (0,15 s). Le bouton du réglage actuel est orange. On peut changer pendant la partie, et le réglage est gardé quand on clique sur « Rejouer ». Cela ne change que la pause : le calcul de l'IA est le même. Dans `gui.py` : la liste `VITESSES` et la méthode `pause_ms`. Ce n'est pas dans l'énoncé.

### Bonus (demandé) — Le labo : comparer les IA et voir le détail d'une partie
Comme dans les anciens TP (le tableau « Comparer » de Sokoban, le labo de chess), deux écrans montrent des **vrais chiffres** mesurés par le programme (rien n'est inventé). Ce n'est pas dans l'énoncé.

**1. « Comparer les IA »** (bouton sous « Jouer » sur l'accueil, code dans `comparaison.py`). Deux tableaux :
- **Coût de la recherche**, pour les profondeurs 1 à 5, depuis la même position (un milieu de partie) : le nombre de noeuds et le temps du **Minimax simple** (sans élagage), de l'**alpha-bêta avec l'heuristique 1** et de l'**alpha-bêta avec l'heuristique 2**, et le pourcentage de noeuds évités. C'est ici qu'on voit à quoi sert l'élagage : à la profondeur 4, le Minimax simple visite 2 149 noeuds, l'alpha-bêta seulement 451 (80 % évités), pour le même résultat.
- **Parties h1 contre h2**, à la même profondeur des deux côtés, en laissant chaque heuristique commencer : qui gagne, en combien de coups, en combien de temps.

Les mesures se font une par image pour que la fenêtre ne se fige pas (« Calcul en cours... »), et elles sont gardées jusqu'à la fermeture du programme.

**2. Le bouton « Lab : détails de la partie »** apparaît dans le panneau quand la partie est finie. Il ouvre un écran avec, pour chaque joueur : l'heuristique, la profondeur, le nombre de coups, les noeuds explorés (total et par coup), le temps de calcul (total et le plus long) ; puis la liste de tous les coups (joueur, colonne, noeuds, temps, valeur de l'évaluation ; la molette fait défiler). La valeur « gagne » ou « perd » veut dire que l'IA voit une victoire ou une défaite forcée dans sa profondeur de recherche.

**Au passage**, la carte « Infos de l'IA » du panneau est maintenant remplie avec les chiffres du dernier coup d'une IA (heuristique, profondeur, noeuds, temps). Pour cela, `Play` garde le nombre de noeuds, la valeur et le temps de sa dernière recherche, et l'interface garde l'historique des coups.

**Vérification.** Tests : l'alpha-bêta visite moins de noeuds que le Minimax simple (sauf profondeur 1 où il y a égalité), une partie de comparaison se termine, `Play` garde noeuds, valeur et temps. Captures des écrans contrôlées.

## 4. `heuristiques.py` et les 3 heuristiques
Cette section décrit l'état actuel du code et remplace, pour les heuristiques et les choix d'IA, ce qui est dit dans les étapes plus haut.

Toutes les heuristiques sont dans `heuristiques.py`, qui se lit de haut en bas : les constantes, `compter_lignes`, puis `heuristique_1`, `heuristique_2` et `heuristique_3`. Chaque fonction reçoit le plateau et le pion. L'énoncé demande que `heuristicEval(piece)` soit une méthode de `ConnectFourBoard` : elle existe toujours (avec `heuristicEval2` et `heuristicEval3`) et appelle simplement la fonction correspondante. L'import est fait dans la méthode, parce que `heuristiques.py` importe lui-même `connect_four.py`.

`compter_lignes` parcourt les 69 lignes de 4 cases et compte, pour chacune, mes pions et ceux de l'adversaire. Les trois heuristiques renvoient `VICTOIRE` ou `-VICTOIRE` si la partie est déjà gagnée.

### h1 : les lignes encore possibles
- **Ce qu'elle fait :** X(s) − O(s), mes lignes sans pion adverse moins les lignes adverses sans pion à moi.
- **Pourquoi :** c'est celle du cours (chapitre 4, Exemple 3), et l'énoncé demande une heuristique.

### h2 : les lignes pondérées
- **Ce qu'elle fait :** une ligne encore possible vaut 1, 10 ou 100 points selon qu'elle contient 1, 2 ou 3 pions, et chaque pion dans la colonne du centre vaut 3 points de plus.
- **Pourquoi :** il faut au moins deux heuristiques distinctes pour le mode IA 1 contre IA 2.
- **Ce qu'elle voit de plus que h1 :** les lignes presque pleines.

### h3 : les menaces jouables
- **Ce qu'elle fait :** elle part de h2. Une ligne avec 3 pions d'un joueur et une case vide **jouable tout de suite** (elle fait partie de `getPossibleMoves()`) rapporte 500 points de plus si c'est ma ligne, et en retire 500 si c'est celle de l'adversaire. Si la case vide est « en l'air », il n'y a pas de bonus.
- **Pourquoi :** une ligne de 3 qu'on peut compléter au prochain coup est bien plus dangereuse qu'une ligne de 3 dont la case n'est pas encore accessible.
- **Ce qu'elle voit de plus que h2 :** les lignes qu'on peut compléter au prochain coup.
- **Sa limite :** elle ne regarde pas à qui c'est le tour. Ma menace est notée +500 même si l'adversaire joue avant moi et peut la boucher.

### Résultats réels de `comparaison.py`
Parties aux profondeurs 1 à 5, chaque paire dans les deux sens (10 parties par paire). Les IA n'ont pas de hasard : relancer donne les mêmes gagnants.

| Paire | Victoires | Nuls |
|---|---|---|
| h1 contre h2 | h1 : 4, h2 : 6 | 0 |
| h1 contre h3 | h1 : 5, h3 : 4 | 1 |
| h2 contre h3 | h2 : 3, h3 : 6 | 1 |

Coût pour choisir un coup depuis la position de mesure (le temps dépend de l'ordinateur) :

| Profondeur | Minimax simple | alpha-bêta h1 | alpha-bêta h2 | alpha-bêta h3 |
|---|---|---|---|---|
| 3 | 343 noeuds, 10 ms | 237 noeuds, 7 ms | 241 noeuds, 7 ms | 241 noeuds, 20 ms |
| 4 | 2 149 noeuds, 68 ms | 451 noeuds, 13 ms | 748 noeuds, 33 ms | 968 noeuds, 90 ms |
| 5 | 14 781 noeuds, 477 ms | 5 530 noeuds, 176 ms | 5 674 noeuds, 376 ms | 6 041 noeuds, 584 ms |

**Ce qu'on peut en dire.** h3 fait mieux que h2 (6 victoires à 3), mais pas mieux que h1 (4 à 5) : une heuristique plus riche ne gagne pas forcément. Elle coûte aussi plus cher, parce qu'elle compte les lignes deux fois et visite ici plus de noeuds. Dix parties par paire, c'est trop peu pour conclure.

### Dans l'interface
En Humain contre IA, un troisième adversaire, **Super Ganon**, joue avec h3 (même tête que Ganon Jack, même algorithme, même profondeur). En IA 1 contre IA 2, une fenêtre permet de choisir h1, h2 ou h3 pour chaque IA ; le réglage de départ est h1 contre h2. L'écran « Comparer les IA » mesure les trois.

## 5. Ce qui reste à faire
- **Étape 16** : relecture finale de ce fichier.
