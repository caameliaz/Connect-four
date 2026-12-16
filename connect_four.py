# Classe ConnectFourBoard : représente un état du jeu (le plateau) et les règles du jeu.
# Toutes les règles du jeu doivent vivre ici, et nulle part ailleurs.
#
# Représentation (voir docs/SPEC.md, section 3) :
# - plateau de 6 lignes x 7 colonnes, la ligne 0 est le haut, la ligne 5 est le bas ;
# - 0 = case vide, 1 = pion du joueur 1, 2 = pion du joueur 2.

ROWS = 6
COLS = 7

# Valeur renvoyée par les heuristiques quand un joueur a déjà gagné : bien plus grande que
# n'importe quelle valeur qu'une heuristique peut donner sur un plateau en cours de partie.
VICTOIRE = 100000

# Heuristique 2 : valeur d'une ligne encore possible selon le nombre de pions déjà posés dedans
# (0, 1, 2 ou 3 pions), et bonus pour chaque pion dans la colonne du centre.
POIDS_LIGNE = [0, 1, 10, 100]
BONUS_CENTRE = 3


def creer_fenetres():
    # Liste de toutes les « lignes gagnantes » possibles : les groupes de 4 cases alignées
    # (horizontales, verticales, diagonales et anti-diagonales). Il y en a 69 :
    # 24 horizontales + 21 verticales + 12 diagonales + 12 anti-diagonales.
    # On la calcule une seule fois : l'heuristique la réutilise à chaque évaluation.
    fenetres = []
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    for row in range(ROWS):
        for col in range(COLS):
            for d_row, d_col in directions:
                cases = []
                for k in range(4):
                    r = row + k * d_row
                    c = col + k * d_col
                    if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                        break
                    cases.append((r, c))
                if len(cases) == 4:
                    fenetres.append(cases)
    return fenetres


FENETRES = creer_fenetres()


class ConnectFourBoard:

    def __init__(self):
        # Crée un plateau vide : toutes les cases de la matrice board valent 0.
        self.board = []
        for row in range(ROWS):
            self.board.append([0] * COLS)     # une ligne de 7 cases vides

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
        if row < 0 or row >= ROWS or col < 0 or col >= COLS:
            return False
        # La case doit être vide, avec le sol ou un autre pion juste en dessous.
        if self.board[row][col] != 0:
            return False
        if row < ROWS - 1 and self.board[row + 1][col] == 0:
            return False
        self.board[row][col] = piece
        return True

    def getWinningLine(self, piece):
        # Retourne les 4 cases (row, col) alignées par le joueur piece, ou une liste vide
        # s'il n'a pas gagné. Sert à win(), et à l'interface pour tracer la barre sur les 4 pions.
        # On regarde chacune des 69 lignes possibles (FENETRES) : si ses 4 cases sont à piece, c'est gagné.
        for fenetre in FENETRES:
            alignees = True
            for r, c in fenetre:
                if self.board[r][c] != piece:
                    alignees = False
                    break
            if alignees:
                return fenetre
        return []

    def win(self, piece):
        # Vrai si le joueur qui a le pion piece a aligné 4 pions
        # (horizontale, verticale, diagonale ou anti-diagonale).
        return len(self.getWinningLine(piece)) == 4

    def gameOver(self):
        # Vrai si l'un des deux joueurs a gagné, ou si le plateau est plein (match nul).
        if self.win(1) or self.win(2):
            return True
        # Le plateau est plein quand toute la ligne du haut est remplie.
        for col in range(COLS):
            if self.board[0][col] == 0:
                return False
        return True

    def compter_lignes(self, piece):
        # Sert aux deux heuristiques : pour chacune des 69 lignes, compte mes pions et ceux de l'adversaire.
        # Retourne (gain, comptes) :
        # - gain vaut VICTOIRE si piece a déjà aligné 4 pions, -VICTOIRE si c'est l'adversaire, 0 sinon ;
        # - comptes est la liste des (mes_pions, pions_adverses), un par ligne (vide si quelqu'un a gagné).
        adversaire = 3 - piece
        comptes = []
        for fenetre in FENETRES:
            mes_pions = 0
            pions_adverses = 0
            for r, c in fenetre:
                if self.board[r][c] == piece:
                    mes_pions += 1
                elif self.board[r][c] == adversaire:
                    pions_adverses += 1
            if mes_pions == 4:
                return VICTOIRE, []
            if pions_adverses == 4:
                return -VICTOIRE, []
            comptes.append((mes_pions, pions_adverses))
        return 0, comptes

    def heuristicEval(self, piece):
        # Heuristique 1, celle du cours (Chapitre 4, Exemple 3 du Tic-tac-toe) :
        #     heuristicEval(s) = X(s) - O(s)
        # X(s) = nombre de lignes gagnantes encore possibles pour piece (aucun pion adverse dedans),
        # O(s) = nombre de lignes gagnantes encore possibles pour l'adversaire.
        # Une « ligne » est un groupe de 4 cases alignées (les 69 de FENETRES).
        # Plus le résultat est grand, meilleur est l'état pour le joueur piece.
        # Si quelqu'un a déjà aligné 4 pions, on renvoie VICTOIRE (ou -VICTOIRE) : la formule seule
        # ne verrait pas la différence entre un 4 aligné et une simple ligne encore possible.
        gain, comptes = self.compter_lignes(piece)
        if gain != 0:
            return gain
        mes_lignes = 0
        lignes_adverses = 0
        for mes_pions, pions_adverses in comptes:
            if pions_adverses == 0:
                mes_lignes += 1
            if mes_pions == 0:
                lignes_adverses += 1
        return mes_lignes - lignes_adverses

    def heuristicEval2(self, piece):
        # Heuristique 2 (différente de la 1, pour le mode IA 1 contre IA 2). Elle n'est pas dans le cours.
        # Idée : comme la distance au but des heuristiques de Sokoban, une ligne vaut d'autant plus
        # qu'elle est proche d'être complète. Pour chaque ligne de 4 cases (FENETRES) :
        # - sans pion adverse, elle rapporte POIDS_LIGNE[nombre de mes pions] (0, 1, 10 ou 100) ;
        # - sans pion à moi, elle fait perdre POIDS_LIGNE[nombre de pions adverses].
        # Puis chaque pion dans la colonne du centre (la plus utile, elle est dans le plus de lignes)
        # rapporte BONUS_CENTRE, et chaque pion adverse au centre le retire.
        # Comme pour la 1, un joueur qui a déjà gagné donne VICTOIRE (ou -VICTOIRE).
        gain, comptes = self.compter_lignes(piece)
        if gain != 0:
            return gain
        adversaire = 3 - piece
        total = 0
        for mes_pions, pions_adverses in comptes:
            if pions_adverses == 0:
                total += POIDS_LIGNE[mes_pions]
            if mes_pions == 0:
                total -= POIDS_LIGNE[pions_adverses]
        for row in range(ROWS):
            if self.board[row][COLS // 2] == piece:
                total += BONUS_CENTRE
            elif self.board[row][COLS // 2] == adversaire:
                total -= BONUS_CENTRE
        return total
