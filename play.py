import time

from connect_four import ConnectFourBoard, ROWS, COLS


def copier_plateau(board):
    copie = ConnectFourBoard()
    for row in range(ROWS):
        copie.board[row] = board.board[row][:]
    return copie


def coups_du_centre_vers_les_bords(moves):
    moves_tries = []
    for ecart in range(COLS // 2 + 1):
        for (row, col) in moves:
            if abs(col - COLS // 2) == ecart:
                moves_tries.append((row, col))
    return moves_tries


class Play:

    def __init__(self, board=None, profondeur=4, heuristique=1, piece_ia=2):
        if board is None:
            board = ConnectFourBoard()
        self.board = board
        self.profondeur = profondeur
        self.heuristique = heuristique
        self.piece_ia = piece_ia
        self.noeuds = 0
        self.valeur = 0
        self.temps = 0

    def humanTurn(self, col):
        piece_humain = self.adversaire(self.piece_ia)
        for (row, c) in self.board.getPossibleMoves():
            if c == col:
                self.board.makeMove(row, c, piece_humain)
                return (row, c)
        return None

    def computerTurn(self):
        debut = time.time()
        coup = self.MinimaxAlphaBetaPruning()
        self.temps = time.time() - debut
        if coup is not None:
            self.board.makeMove(coup[0], coup[1], self.piece_ia)
        return coup

    def adversaire(self, piece):
        if piece == 1:
            return 2
        return 1

    def evaluer(self, board):
        if self.heuristique == 3:
            return board.heuristicEval3(self.piece_ia)
        if self.heuristique == 2:
            return board.heuristicEval2(self.piece_ia)
        return board.heuristicEval(self.piece_ia)

    def valeur_minimax(self, board, profondeur, alpha, beta, est_max):
        self.noeuds = self.noeuds + 1

        if profondeur == 0 or board.gameOver():
            return self.evaluer(board)

        moves = coups_du_centre_vers_les_bords(board.getPossibleMoves())

        if est_max:
            v = float("-inf")
            for (row, col) in moves:
                successeur = copier_plateau(board)
                successeur.makeMove(row, col, self.piece_ia)
                v = max(v, self.valeur_minimax(successeur, profondeur - 1, alpha, beta, False))
                if v >= beta:
                    return v
                alpha = max(alpha, v)
        else:
            v = float("inf")
            piece = self.adversaire(self.piece_ia)
            for (row, col) in moves:
                successeur = copier_plateau(board)
                successeur.makeMove(row, col, piece)
                v = min(v, self.valeur_minimax(successeur, profondeur - 1, alpha, beta, True))
                if v <= alpha:
                    return v
                beta = min(beta, v)

        return v

    def MinimaxAlphaBetaPruning(self):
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
            if v > meilleure_valeur:
                meilleure_valeur = v
                meilleur_coup = (row, col)
            alpha = max(alpha, v)

        self.valeur = meilleure_valeur
        return meilleur_coup
