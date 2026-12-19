import time

from connect_four import ConnectFourBoard
from play import Play, copier_plateau

COUPS_POSITION = [3, 3, 2, 4, 4, 2, 1, 5]

PROFONDEURS = [1, 2, 3, 4, 5]
PAIRES = [(1, 2), (1, 3), (2, 3)]


def position_de_mesure():
    board = ConnectFourBoard()
    piece = 1
    for col in COUPS_POSITION:
        for (row, c) in board.getPossibleMoves():
            if c == col:
                board.makeMove(row, c, piece)
        piece = 3 - piece
    return board


def minimax_simple(jeu, board, profondeur, est_max, compteur):
    compteur[0] = compteur[0] + 1
    if profondeur == 0 or board.gameOver():
        return jeu.evaluer(board)
    if est_max:
        piece = jeu.piece_ia
    else:
        piece = jeu.adversaire(jeu.piece_ia)
    meilleur = None
    for (row, col) in board.getPossibleMoves():
        successeur = copier_plateau(board)
        successeur.makeMove(row, col, piece)
        v = minimax_simple(jeu, successeur, profondeur - 1, not est_max, compteur)
        if meilleur is None:
            meilleur = v
        elif est_max and v > meilleur:
            meilleur = v
        elif (not est_max) and v < meilleur:
            meilleur = v
    return meilleur


def mesurer_recherche(profondeur):
    board = position_de_mesure()

    jeu = Play(board, profondeur, 1, 1)
    compteur = [0]
    debut = time.time()
    for (row, col) in board.getPossibleMoves():
        successeur = copier_plateau(board)
        successeur.makeMove(row, col, 1)
        minimax_simple(jeu, successeur, profondeur - 1, False, compteur)
    simple = (compteur[0], time.time() - debut)

    resultats = [simple]
    for heuristique in [1, 2, 3]:
        jeu = Play(board, profondeur, heuristique, 1)
        debut = time.time()
        jeu.MinimaxAlphaBetaPruning()
        resultats.append((jeu.noeuds, time.time() - debut))
    return resultats


def jouer_partie_ia(profondeur, heuristique_premier, heuristique_second):
    board = ConnectFourBoard()
    ia_1 = Play(board, profondeur, heuristique_premier, 1)
    ia_2 = Play(board, profondeur, heuristique_second, 2)
    joueur = 1
    coups = 0
    debut = time.time()
    while not board.gameOver():
        if joueur == 1:
            ia_1.computerTurn()
        else:
            ia_2.computerTurn()
        joueur = 3 - joueur
        coups = coups + 1
    duree = time.time() - debut
    if board.win(1):
        gagnant = heuristique_premier
    elif board.win(2):
        gagnant = heuristique_second
    else:
        gagnant = 0
    return (gagnant, coups, duree)
