# SPEC — Connect Four (Problem Solving, M1 Visual Computing, USTHB)

Ce fichier est la source de vérité du projet. Il recopie **mot pour mot** l'énoncé du Projet 4 et les passages utiles du Chapitre 4. Ne jamais le contredire ; en cas de doute, demander avant de changer quoi que ce soit ici.

---

## 1. Énoncé du Projet 4 (verbatim)

> Problem Solving
> Master 1, Visual Computing
> 2026/2027
>
> **Project 4 — Connect Four game**
>
> Connect Four (or Four-in-a-line) is a two-player strategy game played on a 7-column by 6-row board. Each player has a color and drops successively a piece of his color in one column; the piece falls down to the lowest empty cell of the column. The first player to make an alignment of four pieces of his color, whether horizontally, vertically, diagonally, or anti-diagonally, wins. If the board is filled without any player achieving an alignment, it's a draw game.
>
> **1. Propose a formulation of the Connect Four game.**
>
> To model a state, create a class called "ConnectFourBoard" where you will define the following attributes and functions:
> - board: A matrix representing the game board. Initially, all the cells of the matrix are set to zero. Then, each time a player takes a turn, one cell is set to the player's piece (1 or 2).
> - getPossibleMoves(): Returns the possible moves (i.e., the possible positions for the piece).
> - makeMove(row, col, piece): The function to drop the piece in the desired position (row, col).
> - win(piece): Checks if the player with the piece 'piece' has won the game.
> - gameOver(): Checks if one of the players has won or if it's a draw with no possible moves remaining.
> - heuristicEval(piece): The heuristic function to evaluate a state.
>
> The class "Play" where you will define:
> - humanTurn() allowing the user to take their turn.
> - computerTurn() allowing the computer to take its turn. The choice of the move to be played by the computer is made using the MinimaxAlphaBetaPruning algorithm.
> - MinimaxAlphaBetaPruning() search function.
>
> **2. Develop an application for the Connect Four game, featuring two distinct settings: Human vs. AI agent and AI agent 1 vs. AI agent 2.**
>
> - Human vs. AI agent: In this setting, the AI agent is programmed to employ the minimax alpha beta pruning algorithm, enhanced with a heuristic, to effectively navigate and solve the game.
> - AI agent 1 vs. AI agent 2: For this setting, both AI agents have the option to utilize the minimax alpha beta pruning algorithm with distinct heuristics.
>
> Dr. Meriem SEBAI, USTHB

---

## 2. Extraits du Chapitre 4 — Adversarial Search (verbatim, Dr. Meriem SEBAI, USTHB)

### 2.1 Formulation d'un problème de jeu (section 4.2.1)

> Since we are considering games with two players, they are typically referred to as MAX and MIN. The game begins with one of them making the initial move, after which they take turns until the game reaches its conclusion.
>
> - Initial state: denoted as S0, it represents the starting configuration of the game before any moves have been taken by the players.
> - Successor function: denoted as successorsFn(s, p), it returns a list of (action, successor) pairs, each indicating a legal move by player p from state s and its resulting state.
> - Terminal test: denoted as terminalTest(s), it is used to determine when the game is over. States where the game has ended are called terminal states.
> - Utility function: also referred to as the objective function or payoff function and denoted as utility(s), it defines the final numeric value for a game that ends in terminal state, s, for a player, p. Higher values are considered to be good for the MAX player and bad for the MIN player, which is the basis of their respective player names.

### 2.2 MINIMAX à profondeur limitée (section 4.2.3)

> For practical real-world games, the time cost is often excessively high. Therefore, in the majority of cases, fully expanding the game tree to its terminal nodes is not feasible. Instead, a look-ahead strategy involving d moves is employed. The state space is explored up to a depth of d, and each terminal node within this subset is assigned a value based on a heuristic evaluation function.
>
> In terms of implementation, the utility function is replaced by the heuristic evaluation function, and the cut-off test is determined by whether the state is a terminal state or if the search depth reaches the specified limit.

### 2.2 bis Exemple 3 du cours : l'heuristique du Tic-tac-toe (Chapitre 4, page 8, Figure 4.8) — extrait ajouté a posteriori

> In the context of the Tic-tac-toe game, we can employ the following heuristic evaluation function (see Figure 4.9):
> - Suppose the MAX player is playing with the cross (X).
> - The starting player is the MAX player, striving to win the game.
> - HEURISTIC-EVAL(s) = X(s) – O(s)
>   X(s) represents the total of the MAX player's possible winning lines.
>   O(s) represents the total of the opponent's possible winning lines.

(Figure 4.8 : sur une grille où X a joué au centre-gauche et O en bas au milieu, « X has 6 possible win paths », « O has 5 possible win paths », donc HEURISTIC-EVAL(s) = X(s) − O(s) = 6 − 5 = 1. Une ligne gagnante est « possible » pour un joueur quand elle ne contient aucun pion de l'adversaire. Le cours utilise ensuite cette heuristique avec une profondeur limite de 2, Figure 4.9.)

### 2.3 MINIMAX Alpha-Beta Pruning (section 4.2.4, Figure 4.13)

> α represents the best value (i.e., the highest value) that the maximizing player (MAX) can guarantee at the current level in the game tree. In other words, α is the lower bound on the possible values for MAX. The initial value of α is −∞.
>
> β represents the best value (i.e., the lowest value) that the minimizing player (MIN) can guarantee at the current level in the game tree. In other words, β is the upper bound on the possible values for MIN. The initial value of β is +∞.
>
> - Each node in the game tree keeps track of its α and β values.
> - The value of α can be updated when it's the turn of the MAX player.
> - Similarly, the value of β can be updated when it's the turn of the MIN player.
> - The Alpha–Beta search updates the values of α and β as it progresses and prunes the remaining branches at a node (i.e., stops the recursive call) as soon as the value of the current node is known to be worse than the current α or β value for MAX or MIN, respectively.

```
Input:
- state: The current state in the game
- depthLimit: The maximum depth of the game tree
- player: The current player
Output: an action

Function MINIMAX_ALPHA_BETA_PRUNING (state, depthLimit, player)
Begin
   v <- MINIMAX_VALUE(state, depthLimit, -inf, +inf, player)
   return the action related to the value v
End
```

```
Input:
- state: A state in the game
- depth: Initially equal to depthLimit and will decrease until it reaches the value of 0
- player: MAX or MIN
Output: a value

Function MINIMAX_VALUE (state, depth, alpha, beta, player)
Begin

   if (depth = 0 or terminalTest(state)) then
      return heuristicEval(state)

   if (player is MAX) then
      v <- -inf
      for each (action, successor) in successorsFn(state, player) do
         v <- maximum (v, MINIMAX_VALUE (successor, depth-1, alpha, beta, MIN))
         if (v >= beta) then
            return v        // beta cut-off
         alpha <- maximum (alpha, v)
   else
      v <- +inf
      for each (action, successor) in successorsFn(state, player) do
         v <- minimum (v, MINIMAX_VALUE (successor, depth-1, alpha, beta, MAX))
         if (v <= alpha) then
            return v        // alpha cut-off
         beta <- minimum (beta, v);

   return v
End
```
*Figure 4.13 — MINIMAX alpha-beta pruning algorithm*

---

## 3. Contrat technique (déduit de l'énoncé, à respecter)

### 3.1 Noms exacts (ne pas les changer)
- Classe `ConnectFourBoard` : attribut `board`, fonctions `getPossibleMoves()`, `makeMove(row, col, piece)`, `win(piece)`, `gameOver()`, `heuristicEval(piece)`.
- Classe `Play` : `humanTurn()`, `computerTurn()`, `MinimaxAlphaBetaPruning()`.
- Ajout hors énoncé : `ConnectFourBoard.getWinningLine(piece)` retourne les 4 cases gagnantes (ou `[]`). `win(piece)` l'utilise, donc son comportement ne change pas ; l'interface s'en sert pour tracer la barre sur les 4 pions.

### 3.2 Représentation
- Plateau de **6 lignes × 7 colonnes** (`ROWS = 6`, `COLS = 7`).
- `board` est une matrice (liste de listes) : `0` = case vide, `1` = pion du joueur 1, `2` = pion du joueur 2.
- La ligne 0 est le **haut** du plateau, la ligne 5 le **bas** : un pion lâché dans une colonne tombe jusqu'à la case libre la plus basse (ligne la plus grande).

### 3.3 Règles
- `getPossibleMoves()` retourne, pour chaque colonne non pleine, la position `(row, col)` où le pion tomberait (la case vide la plus basse de la colonne). Ce sont les arguments attendus par `makeMove(row, col, piece)`.
- `win(piece)` : vrai si `piece` a 4 pions alignés (horizontale, verticale, diagonale ou anti-diagonale).
- `gameOver()` : vrai si l'un des deux joueurs a gagné, ou si le plateau est plein (match nul, plus aucun coup possible).
- La règle du jeu (où tombe un pion, qui a gagné) vit **uniquement** dans `ConnectFourBoard`. L'interface graphique et `Play` la réutilisent, ils ne la réécrivent jamais.

### 3.4 Recherche
- L'IA choisit son coup avec `MinimaxAlphaBetaPruning()`, fidèle à la Figure 4.13 (profondeur limitée, coupures `v >= beta` pour MAX et `v <= alpha` pour MIN, à la profondeur 0 ou sur un état terminal : `heuristicEval`).
- Pas de Negamax, pas de table de transposition, pas d'autre algorithme : l'énoncé ne les demande pas.

### 3.5 Les deux modes de l'application
- **Humain contre IA** : l'IA joue avec alpha-bêta et une heuristique.
- **IA 1 contre IA 2** : les deux IA jouent avec alpha-bêta et des **heuristiques distinctes** (il faut donc au moins deux heuristiques différentes).

---

## 4. Choix du groupe (hors énoncé)
- Interface : Pygame (l'énoncé demande une « application » avec les deux modes ci-dessus). Écrans principaux : accueil (« Jouer », « Quitter », « Comparer les IA »), choix du mode (« Humain contre IA » ou « IA 1 contre IA 2 », « Retour »), et la partie.
- Thème : le design system « Cavalier Jack » du projet chess (Knight's Tour), repris dans `theme.py` : fond brun foncé uni, panneaux en bois avec coins en laiton, cartes creusées (petit libellé + grosse valeur), boutons en bois (orange pour l'action principale, brun pour les autres), texte crème, police Segoe UI. Le bois est dessiné par le code (petits pixels agrandis sans lissage).
- Fenêtre : 1060 × 730. La partie : plateau à gauche et panneau à droite (de haut en bas) : les têtes des deux personnages face à face avec « VS » (celui qui a la main est allumé et un peu levé, l'autre est grisé), la plaque « Tour de … » ou le résultat, deux cartes d'infos (nombre de coups joués, dernier coup), la carte « Infos de l'IA » (heuristique, profondeur, nœuds explorés, temps de calcul  du dernier coup d'une IA, « - » avant son premier coup), et les boutons « Rejouer » et « Menu ». Pas de titre dans le panneau. Le pion du joueur courant suit la souris au-dessus du plateau et reste bloqué sur la première ou la dernière colonne quand la souris sort du plateau.
- Personnages et pièces : une vraie pièce de métal par personnage, avec sa tête frappée en relief (`assets/pieces.jpeg` : or pour Jack, argent pour le robot, cuivre pour le robot méchant). Le plateau a des trous qui ont de l'épaisseur (rebord sombre, reflet, ombre à l'intérieur) : la face avant passe devant les pions, qu'on ne voit donc que par les trous, comme sur un vrai plateau.
- À la fin de la partie (demandé par l'étudiante, hors énoncé) : une barre dorée se trace sur les 4 pions gagnants, et dans le panneau le gagnant est content (tête « content ») et saute de joie, le perdant est triste (tête « triste » grisée) et se balance. Il n'y a pas de corps entiers : seulement les têtes.
- Images fournies par l'étudiante (générées comme les sprites des projets précédents) : `assets/jack_tetes.jpeg`, `assets/tetes_robot.jpeg` et `assets/mechant_tetes_v2.jpeg` (têtes normal, content, triste, fond blanc, en gros pixels) et `assets/pieces.jpeg` (les 3 pièces). `assets_loader.py` ramène chaque image à sa vraie grille de pixels (blocs de 9, 6, environ 4,6 et 3,6 pixels), enlève le fond blanc et découpe les têtes ou les pièces, puis les agrandit ou les réduit sans aucun lissage. Les images de corps entiers et de décor ont été essayées puis écartées.
- Choix de l'adversaire (demandé par l'étudiante, hors énoncé) : en choisissant Humain contre IA, une fenêtre demande de jouer contre **Smart Jack** (le Robot, heuristique 1) ou **Ganon Jack** (le robot méchant à cornes, heuristique 2). Même algorithme et même profondeur, seule l'heuristique change.
- `humanTurn(col)` prend la colonne cliquée en paramètre (l'énoncé écrit `humanTurn()`) : c'est l'interface graphique qui sait où l'utilisateur a cliqué.
- Pas de mode console : l'énoncé ne le demande pas. Les tests des règles et de l'algorithme sont de simples scripts `assert`.
- Réglage de la vitesse (demandé par l'étudiante, hors énoncé) : dans le mode IA 1 contre IA 2, trois boutons Lent / Normal / Rapide changent la pause entre deux coups.
- Labo (demandé par l'étudiante, hors énoncé) : l'écran « Comparer les IA » (bouton sous « Jouer ») compare le Minimax simple et l'alpha-bêta avec chaque heuristique, et des parties h1 contre h2 (`comparaison.py`) ; à la fin d'une partie, le bouton « Lab » montre les détails de chaque coup (noeuds, temps, valeur). La carte « Infos de l'IA » donne les chiffres du dernier coup d'une IA.
- Autres extras (menu de choix de la profondeur et de l'heuristique) : seulement dans les étapes bonus 12 à 14 de `docs/PLAN.md`, après la relecture de l'énoncé. Avant ces étapes, la profondeur de recherche est une valeur fixe dans le code et l'IA 1 utilise l'heuristique 1, l'IA 2 l'heuristique 2.
- Trois heuristiques (demandé par l'étudiante), dans `heuristiques.py` : h3 « menaces jouables » s'ajoute à h1 et h2. Un troisième adversaire, **Super Ganon**, joue avec h3 ; en IA 1 contre IA 2, on choisit l'heuristique de chaque IA (h1 contre h2 par défaut) ; la comparaison fait jouer les trois paires. Ce point remplace les précédents quand ils parlent de deux heuristiques.
- Code : bibliothèque standard Python + `pygame` uniquement.
