# Classe Play : déroule une partie de Connect Four.
# L'algorithme de recherche est Minimax avec élagage alpha-bêta,
# voir cours chapitre 4, section 4.2.4, Figure 4.13 (profondeur limitée, heuristicEval aux feuilles).

import time

from connect_four import ConnectFourBoard, ROWS, COLS


def copier_plateau(board):
    # Retourne une copie du plateau. C'est le "successeur" de la Figure 4.13 :
    # on joue le coup sur la copie, le plateau d'origine n'est jamais modifié.
    copie = ConnectFourBoard()
    for row in range(ROWS):
        copie.board[row] = board.board[row][:]
    return copie


def coups_du_centre_vers_les_bords(moves):
    # Trie les coups possibles en commençant par les colonnes du centre (3, puis 2 et 4, etc.).
    # Les bons coups sont souvent au centre : on les essaie d'abord, donc l'élagage coupe plus tôt.
    # Le résultat de l'algorithme ne change pas, seulement le nombre de noeuds explorés.
    moves_tries = []
    for ecart in range(COLS // 2 + 1):
        for (row, col) in moves:
            if abs(col - COLS // 2) == ecart:
                moves_tries.append((row, col))
    return moves_tries


class Play:

    def __init__(self, board=None, profondeur=4, heuristique=1, piece_ia=2):
        # Prépare la partie.
        # board : le plateau de la partie (un plateau vide si on n'en donne pas).
        # profondeur : nombre de coups regardés à l'avance par l'IA.
        # heuristique : 1 -> heuristicEval (cours), 2 -> heuristicEval2.
        # piece_ia : le pion de l'IA (1 ou 2). L'IA est le joueur MAX, son adversaire est MIN.
        if board is None:
            board = ConnectFourBoard()
        self.board = board
        self.profondeur = profondeur
        self.heuristique = heuristique
        self.piece_ia = piece_ia
        # Nombre de noeuds visités par la dernière recherche (sert à voir l'effet de l'élagage).
        self.noeuds = 0
        # Valeur du meilleur coup et temps de calcul de la dernière recherche (pour les détails de la partie).
        self.valeur = 0
        self.temps = 0

    def humanTurn(self, col):
        # Permet à l'utilisateur de jouer son tour : il choisit la colonne col (de 0 à 6).
        # Le pion de l'humain tombe dans cette colonne. Retourne le coup joué (row, col),
        # ou None si la colonne est pleine (le plateau n'est alors pas modifié).
        piece_humain = self.adversaire(self.piece_ia)
        for (row, c) in self.board.getPossibleMoves():
            if c == col:
                self.board.makeMove(row, c, piece_humain)
                return (row, c)
        return None

    def computerTurn(self):
        # Permet à l'ordinateur de jouer son tour.
        # Le coup est choisi avec MinimaxAlphaBetaPruning(), puis joué sur le plateau.
        # Retourne le coup joué (row, col), ou None s'il n'y a plus de coup possible.
        debut = time.time()
        coup = self.MinimaxAlphaBetaPruning()
        self.temps = time.time() - debut
        if coup is not None:
            self.board.makeMove(coup[0], coup[1], self.piece_ia)
        return coup

    def adversaire(self, piece):
        # Retourne le pion de l'autre joueur.
        if piece == 1:
            return 2
        return 1

    def evaluer(self, board):
        # Valeur d'un plateau du point de vue de MAX (l'IA), avec l'heuristique choisie.
        if self.heuristique == 2:
            return board.heuristicEval2(self.piece_ia)
        return board.heuristicEval(self.piece_ia)

    def valeur_minimax(self, board, profondeur, alpha, beta, est_max):
        # MINIMAX_VALUE de la Figure 4.13.
        # board : l'état, profondeur : coups restants à regarder, alpha et beta : les bornes,
        # est_max : vrai si c'est à MAX (l'IA) de jouer dans cet état, faux si c'est à MIN.
        self.noeuds = self.noeuds + 1

        # Feuille : profondeur 0 ou état terminal (victoire, défaite ou plateau plein).
        if profondeur == 0 or board.gameOver():
            return self.evaluer(board)

        if est_max:
            piece = self.piece_ia
        else:
            piece = self.adversaire(self.piece_ia)

        moves = coups_du_centre_vers_les_bords(board.getPossibleMoves())

        if est_max:
            v = float("-inf")
            for (row, col) in moves:
                successeur = copier_plateau(board)
                successeur.makeMove(row, col, piece)
                v = max(v, self.valeur_minimax(successeur, profondeur - 1, alpha, beta, False))
                if v >= beta:
                    return v  # coupure beta
                alpha = max(alpha, v)
        else:
            v = float("inf")
            for (row, col) in moves:
                successeur = copier_plateau(board)
                successeur.makeMove(row, col, piece)
                v = min(v, self.valeur_minimax(successeur, profondeur - 1, alpha, beta, True))
                if v <= alpha:
                    return v  # coupure alpha
                beta = min(beta, v)

        return v

    def MinimaxAlphaBetaPruning(self):
        # Fonction de recherche Minimax avec élagage alpha-bêta (Figure 4.13 du cours).
        # Retourne le meilleur coup à jouer (row, col) pour l'IA, ou None s'il n'y a aucun coup.
        # La racine est un noeud MAX : on essaie chaque coup et on garde celui de plus grande valeur.
        self.noeuds = 0
        alpha = float("-inf")
        beta = float("inf")
        meilleur_coup = None
        meilleure_valeur = float("-inf")

        moves = coups_du_centre_vers_les_bords(self.board.getPossibleMoves())
        for (row, col) in moves:
            successeur = copier_plateau(self.board)
            successeur.makeMove(row, col, self.piece_ia)
            v = self.valeur_minimax(successeur, self.profondeur - 1, alpha, beta, False)
            # Strictement plus grand : à valeur égale on garde le coup le plus central.
            if v > meilleure_valeur:
                meilleure_valeur = v
                meilleur_coup = (row, col)
            alpha = max(alpha, v)

        self.valeur = meilleure_valeur
        return meilleur_coup
