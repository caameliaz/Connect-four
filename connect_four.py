ROWS = 6
COLS = 7

VICTOIRE = 100000

POIDS_LIGNE = [0, 1, 10, 100]
BONUS_CENTRE = 3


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

    def compter_lignes(self, piece):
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
