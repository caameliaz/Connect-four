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
        pass

    def getPossibleMoves(self):
        # Retourne les coups possibles : pour chaque colonne non pleine,
        # la position (row, col) où le pion tomberait (la case vide la plus basse).
        pass

    def makeMove(self, row, col, piece):
        # Dépose le pion piece (1 ou 2) à la position (row, col).
        pass

    def win(self, piece):
        # Vrai si le joueur qui a le pion piece a aligné 4 pions
        # (horizontale, verticale, diagonale ou anti-diagonale).
        pass

    def gameOver(self):
        # Vrai si l'un des deux joueurs a gagné, ou si le plateau est plein (match nul).
        pass

    def heuristicEval(self, piece):
        # Fonction heuristique : retourne un nombre qui évalue l'état pour le joueur piece
        # (plus il est grand, meilleur est l'état pour ce joueur).
        pass
