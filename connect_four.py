# Classe ConnectFourBoard : représente un état du jeu (le plateau) et les règles du jeu.
# Toutes les règles du jeu doivent vivre ici, et nulle part ailleurs.
#
# Représentation (voir docs/SPEC.md, section 3) :
# - plateau de 6 lignes x 7 colonnes, la ligne 0 est le haut, la ligne 5 est le bas ;
# - 0 = case vide, 1 = pion du joueur 1, 2 = pion du joueur 2.

ROWS = 6
COLS = 7


class ConnectFourBoard:

    def __init__(self):
        # Crée un plateau vide : toutes les cases de la matrice board valent 0.
        self.board = []
        for row in range(ROWS):
            ligne = []
            for col in range(COLS):
                ligne.append(0)
            self.board.append(ligne)

    def getPossibleMoves(self):
        # Retourne les coups possibles : pour chaque colonne non pleine,
        # la position (row, col) où le pion tomberait (la case vide la plus basse).
        moves = []
        for col in range(COLS):
            # On part du bas du plateau (ligne 5) et on monte jusqu'à trouver une case vide.
            for row in range(ROWS - 1, -1, -1):
                if self.board[row][col] == 0:
                    moves.append((row, col))
                    break
        return moves

    def makeMove(self, row, col, piece):
        # Dépose le pion piece (1 ou 2) à la position (row, col).
        # Retourne True si le coup est possible (la case est bien celle où le pion tombe),
        # sinon le plateau n'est pas modifié et on retourne False.
        if (row, col) not in self.getPossibleMoves():
            return False
        self.board[row][col] = piece
        return True

    def getWinningLine(self, piece):
        # Retourne les 4 cases (row, col) alignées par le joueur piece, dans l'ordre, ou une liste vide
        # s'il n'a pas gagné. Sert à win(), et à l'interface pour tracer la barre sur les 4 pions.
        # Pour chaque case, on regarde les 4 directions : droite, bas, diagonale bas-droite
        # et anti-diagonale bas-gauche.
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        for row in range(ROWS):
            for col in range(COLS):
                for d_row, d_col in directions:
                    cases = []
                    for k in range(4):
                        r = row + k * d_row
                        c = col + k * d_col
                        # On sort si la case est en dehors du plateau ou si ce n'est pas un pion de piece.
                        if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                            break
                        if self.board[r][c] != piece:
                            break
                        cases.append((r, c))
                    if len(cases) == 4:
                        return cases
        return []

    def win(self, piece):
        # Vrai si le joueur qui a le pion piece a aligné 4 pions
        # (horizontale, verticale, diagonale ou anti-diagonale).
        return len(self.getWinningLine(piece)) == 4

    def gameOver(self):
        # Vrai si l'un des deux joueurs a gagné, ou si le plateau est plein (match nul).
        if self.win(1) or self.win(2):
            return True
        if len(self.getPossibleMoves()) == 0:
            return True
        return False

    def heuristicEval(self, piece):
        # Fonction heuristique : retourne un nombre qui évalue l'état pour le joueur piece
        # (plus il est grand, meilleur est l'état pour ce joueur).
        pass
