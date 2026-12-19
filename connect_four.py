ROWS = 6
COLS = 7

VICTOIRE = 100000


def creer_fenetres():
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
        self.board = []
        for row in range(ROWS):
            self.board.append([0] * COLS)

    def getPossibleMoves(self):
        moves = []
        for col in range(COLS):
            for row in range(ROWS - 1, -1, -1):
                if self.board[row][col] == 0:
                    moves.append((row, col))
                    break
        return moves

    def makeMove(self, row, col, piece):
        if row < 0 or row >= ROWS or col < 0 or col >= COLS:
            return False
        if self.board[row][col] != 0:
            return False
        if row < ROWS - 1 and self.board[row + 1][col] == 0:
            return False
        self.board[row][col] = piece
        return True

    def getWinningLine(self, piece):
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
        return len(self.getWinningLine(piece)) == 4

    def gameOver(self):
        if self.win(1) or self.win(2):
            return True
        for col in range(COLS):
            if self.board[0][col] == 0:
                return False
        return True

    def heuristicEval(self, piece):
        import heuristiques
        return heuristiques.heuristique_1(self, piece)

    def heuristicEval2(self, piece):
        import heuristiques
        return heuristiques.heuristique_2(self, piece)

    def heuristicEval3(self, piece):
        import heuristiques
        return heuristiques.heuristique_3(self, piece)
