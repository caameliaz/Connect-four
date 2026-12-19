from connect_four import ROWS, COLS, FENETRES, VICTOIRE

POIDS_LIGNE = [0, 1, 10, 100]
BONUS_CENTRE = 3
BONUS_MENACE = 500


def compter_lignes(plateau, piece):
    adversaire = 3 - piece
    comptes = []
    for fenetre in FENETRES:
        mes_pions = 0
        pions_adverses = 0
        for row, col in fenetre:
            if plateau.board[row][col] == piece:
                mes_pions += 1
            elif plateau.board[row][col] == adversaire:
                pions_adverses += 1
        if mes_pions == 4:
            return VICTOIRE, []
        if pions_adverses == 4:
            return -VICTOIRE, []
        comptes.append((mes_pions, pions_adverses))
    return 0, comptes


def heuristique_1(plateau, piece):
    gain, comptes = compter_lignes(plateau, piece)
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


def heuristique_2(plateau, piece):
    gain, comptes = compter_lignes(plateau, piece)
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
        if plateau.board[row][COLS // 2] == piece:
            total += BONUS_CENTRE
        elif plateau.board[row][COLS // 2] == adversaire:
            total -= BONUS_CENTRE
    return total


def heuristique_3(plateau, piece):
    gain, comptes = compter_lignes(plateau, piece)
    if gain != 0:
        return gain
    total = heuristique_2(plateau, piece)
    cases_jouables = plateau.getPossibleMoves()
    for i in range(len(FENETRES)):
        mes_pions, pions_adverses = comptes[i]
        for case in FENETRES[i]:
            if case in cases_jouables:
                if mes_pions == 3 and pions_adverses == 0:
                    total += BONUS_MENACE
                if pions_adverses == 3 and mes_pions == 0:
                    total -= BONUS_MENACE
    return total
