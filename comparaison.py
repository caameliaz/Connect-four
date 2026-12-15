# Comparaison des IA (bonus demandé, hors énoncé) : les mesures affichées dans l'écran « Comparer les IA ».
# Rien n'est simulé : on utilise la vraie classe Play et les vraies heuristiques.
#
# Deux comparaisons :
# 1. le coût de la recherche pour chaque profondeur : Minimax simple (sans élagage) contre alpha-bêta
#    avec l'heuristique 1 et avec l'heuristique 2, depuis la même position ;
# 2. des parties complètes IA contre IA : heuristique 1 contre heuristique 2, à la même profondeur.

import time

from connect_four import ConnectFourBoard
from play import Play, copier_plateau

# La position de départ des mesures : un milieu de partie (8 pions posés), c'est au joueur 1 de jouer.
COUPS_POSITION = [3, 3, 2, 4, 4, 2, 1, 5]

PROFONDEURS = [1, 2, 3, 4, 5]


def position_de_mesure():
    # Construit le plateau de la position de mesure en jouant les colonnes de COUPS_POSITION,
    # un joueur après l'autre (1, 2, 1, 2...).
    board = ConnectFourBoard()
    piece = 1
    for col in COUPS_POSITION:
        for (row, c) in board.getPossibleMoves():
            if c == col:
                board.makeMove(row, c, piece)
        piece = 3 - piece
    return board


def minimax_simple(jeu, board, profondeur, est_max, compteur):
    # Minimax sans élagage : il explore tous les noeuds, sans jamais couper.
    # compteur est une liste d'un seul nombre : le nombre de noeuds visités.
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
    # Mesure le coût du choix du premier coup depuis la position de mesure.
    # Retourne ((noeuds, secondes) du Minimax simple, de l'alpha-bêta h1, de l'alpha-bêta h2).
    board = position_de_mesure()

    # Minimax simple : on essaie chaque coup de la racine (comme MinimaxAlphaBetaPruning le fait).
    jeu = Play(board, profondeur, 1, 1)
    compteur = [0]
    debut = time.time()
    for (row, col) in board.getPossibleMoves():
        successeur = copier_plateau(board)
        successeur.makeMove(row, col, 1)
        minimax_simple(jeu, successeur, profondeur - 1, False, compteur)
    simple = (compteur[0], time.time() - debut)

    resultats = [simple]
    for heuristique in [1, 2]:
        jeu = Play(board, profondeur, heuristique, 1)
        debut = time.time()
        jeu.MinimaxAlphaBetaPruning()
        resultats.append((jeu.noeuds, time.time() - debut))
    return resultats


def jouer_partie_ia(profondeur, heuristique_premier):
    # Joue une partie complète : l'IA qui commence (pion 1) utilise l'heuristique heuristique_premier (1 ou 2),
    # l'autre (pion 2) utilise l'autre heuristique. Même profondeur des deux côtés.
    # Retourne (heuristique gagnante : 1, 2 ou 0 pour match nul, nombre de coups, secondes).
    heuristique_second = 3 - heuristique_premier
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
