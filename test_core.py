# Tests avec de simples assert (pas de pytest).
# Lancer : python test_core.py
# On vérifie le plateau et les règles, les deux heuristiques, l'alpha-bêta, la classe Play
# et les mesures de l'écran « Comparer les IA ».

from connect_four import ConnectFourBoard, ROWS, COLS, FENETRES, VICTOIRE
from play import Play, copier_plateau, coups_du_centre_vers_les_bords
from comparaison import minimax_simple, mesurer_recherche, jouer_partie_ia


def poser(board, liste):
    # Pose des pions à la main pour préparer un test : liste de (row, col, piece).
    for row, col, piece in liste:
        board.board[row][col] = piece


def test_plateau_vide():
    b = ConnectFourBoard()
    assert len(b.board) == 6
    for ligne in b.board:
        assert len(ligne) == 7
        for case in ligne:
            assert case == 0


def test_coups_possibles_plateau_vide():
    b = ConnectFourBoard()
    moves = b.getPossibleMoves()
    # 7 colonnes, et chaque pion tomberait tout en bas (ligne 5).
    assert len(moves) == 7
    for col in range(7):
        assert (5, col) in moves


def test_chute_du_pion():
    b = ConnectFourBoard()
    assert b.makeMove(5, 3, 1) == True
    assert b.board[5][3] == 1
    # Le pion suivant dans la même colonne tombe juste au-dessus.
    assert (4, 3) in b.getPossibleMoves()
    assert (5, 3) not in b.getPossibleMoves()
    assert b.makeMove(4, 3, 2) == True
    assert b.board[4][3] == 2


def test_coup_refuse():
    b = ConnectFourBoard()
    # Une case en l'air (le pion ne peut pas y rester) est refusée.
    assert b.makeMove(3, 0, 1) == False
    assert b.board[3][0] == 0
    # Une case déjà occupée est refusée.
    b.makeMove(5, 0, 1)
    assert b.makeMove(5, 0, 2) == False
    assert b.board[5][0] == 1


def test_colonne_pleine():
    b = ConnectFourBoard()
    for k in range(6):
        piece = 1 + k % 2
        row = 5 - k
        assert b.makeMove(row, 2, piece) == True
    moves = b.getPossibleMoves()
    assert len(moves) == 6
    for row, col in moves:
        assert col != 2


def test_pas_de_victoire_au_depart():
    b = ConnectFourBoard()
    assert b.win(1) == False
    assert b.win(2) == False
    assert b.gameOver() == False


def test_victoire_horizontale():
    b = ConnectFourBoard()
    poser(b, [(5, 0, 1), (5, 1, 1), (5, 2, 1), (5, 3, 1)])
    assert b.win(1) == True
    assert b.win(2) == False
    assert b.gameOver() == True


def test_victoire_verticale():
    b = ConnectFourBoard()
    poser(b, [(5, 4, 2), (4, 4, 2), (3, 4, 2), (2, 4, 2)])
    assert b.win(2) == True
    assert b.win(1) == False
    assert b.gameOver() == True


def test_victoire_diagonale():
    # Diagonale qui monte vers la droite : (5,0) (4,1) (3,2) (2,3).
    b = ConnectFourBoard()
    poser(b, [(5, 0, 1), (4, 1, 1), (3, 2, 1), (2, 3, 1)])
    assert b.win(1) == True
    assert b.gameOver() == True


def test_victoire_anti_diagonale():
    # Diagonale qui descend vers la droite : (2,3) (3,4) (4,5) (5,6).
    b = ConnectFourBoard()
    poser(b, [(2, 3, 2), (3, 4, 2), (4, 5, 2), (5, 6, 2)])
    assert b.win(2) == True
    assert b.gameOver() == True


def test_trois_pions_ne_suffisent_pas():
    b = ConnectFourBoard()
    poser(b, [(5, 0, 1), (5, 1, 1), (5, 2, 1)])
    assert b.win(1) == False
    assert b.gameOver() == False


def test_alignement_coupe_par_adversaire():
    b = ConnectFourBoard()
    poser(b, [(5, 0, 1), (5, 1, 1), (5, 2, 2), (5, 3, 1), (5, 4, 1)])
    assert b.win(1) == False


def test_victoire_au_bord():
    # Alignement collé au bord droit du plateau (colonnes 3 à 6).
    b = ConnectFourBoard()
    poser(b, [(0, 3, 1), (0, 4, 1), (0, 5, 1), (0, 6, 1)])
    assert b.win(1) == True


def test_match_nul():
    # Plateau rempli sans aucun alignement de 4 :
    # on remplit par blocs de 2 colonnes avec un décalage, de façon à casser les lignes.
    b = ConnectFourBoard()
    motif = [
        [1, 1, 2, 2, 1, 1, 2],
        [2, 2, 1, 1, 2, 2, 1],
        [1, 1, 2, 2, 1, 1, 2],
        [2, 2, 1, 1, 2, 2, 1],
        [1, 1, 2, 2, 1, 1, 2],
        [2, 2, 1, 1, 2, 2, 1],
    ]
    for row in range(ROWS):
        for col in range(COLS):
            b.board[row][col] = motif[row][col]
    assert b.win(1) == False
    assert b.win(2) == False
    assert b.getPossibleMoves() == []
    assert b.gameOver() == True


def test_ligne_gagnante():
    # getWinningLine donne les 4 cases dans l'ordre, ou une liste vide.
    b = ConnectFourBoard()
    assert b.getWinningLine(1) == []
    poser(b, [(5, 0, 1), (5, 1, 1), (5, 2, 1), (5, 3, 1)])
    assert b.getWinningLine(1) == [(5, 0), (5, 1), (5, 2), (5, 3)]
    assert b.getWinningLine(2) == []
    b = ConnectFourBoard()
    poser(b, [(2, 3, 2), (3, 4, 2), (4, 5, 2), (5, 6, 2)])
    assert b.getWinningLine(2) == [(2, 3), (3, 4), (4, 5), (5, 6)]
    b = ConnectFourBoard()
    poser(b, [(5, 4, 2), (4, 4, 2), (3, 4, 2), (2, 4, 2)])
    assert b.getWinningLine(2) == [(2, 4), (3, 4), (4, 4), (5, 4)]


def test_nombre_de_lignes_gagnantes():
    # 24 horizontales + 21 verticales + 12 diagonales + 12 anti-diagonales = 69
    assert len(FENETRES) == 69
    for fenetre in FENETRES:
        assert len(fenetre) == 4


def test_heuristique_plateau_vide():
    # Au début, chaque joueur a les 69 lignes possibles : 69 - 69 = 0.
    b = ConnectFourBoard()
    assert b.heuristicEval(1) == 0
    assert b.heuristicEval(2) == 0


def test_heuristique_un_pion_au_centre():
    # Un pion en bas au centre (5, 3) bloque 7 lignes de l'adversaire
    # (4 horizontales, 1 verticale, 1 diagonale, 1 anti-diagonale) : 69 - 62 = 7.
    b = ConnectFourBoard()
    poser(b, [(5, 3, 1)])
    assert b.heuristicEval(1) == 7
    assert b.heuristicEval(2) == -7


def test_heuristique_pion_dans_un_coin():
    # Un pion dans le coin bas-gauche (5, 0) ne bloque que 3 lignes de l'adversaire
    # (1 horizontale, 1 verticale, 1 diagonale) : il vaut 3, moins qu'un pion au centre (7).
    coin = ConnectFourBoard()
    poser(coin, [(5, 0, 1)])
    assert coin.heuristicEval(1) == 3


def test_heuristique_symetrie():
    # Ce qui est bon pour un joueur est mauvais pour l'autre, du même montant.
    b = ConnectFourBoard()
    poser(b, [(5, 3, 1), (5, 2, 2), (4, 3, 1), (5, 4, 2), (3, 3, 1)])
    assert b.heuristicEval(1) == -b.heuristicEval(2)


def test_heuristique_victoire():
    b = ConnectFourBoard()
    poser(b, [(5, 0, 1), (5, 1, 1), (5, 2, 1), (5, 3, 1)])
    assert b.heuristicEval(1) == VICTOIRE
    assert b.heuristicEval(2) == -VICTOIRE


def test_heuristique_ligne_bloquee_par_adversaire():
    # Deux pions de 1 côte à côte au centre ; un pion de 2 posé à côté bloque des lignes de 1 :
    # l'état est moins bon pour 1 qu'avant.
    b = ConnectFourBoard()
    poser(b, [(5, 2, 1), (5, 3, 1)])
    avant = b.heuristicEval(1)
    poser(b, [(5, 4, 2)])
    assert b.heuristicEval(1) < avant


def test_heuristique2_plateau_vide():
    b = ConnectFourBoard()
    assert b.heuristicEval2(1) == 0
    assert b.heuristicEval2(2) == 0


def test_heuristique2_un_pion_au_centre():
    # Un pion en bas au centre est dans 7 lignes (7 x 1 point) et dans la colonne du centre (+3) : 10.
    b = ConnectFourBoard()
    poser(b, [(5, 3, 1)])
    assert b.heuristicEval2(1) == 10
    assert b.heuristicEval2(2) == -10


def test_heuristique2_symetrie():
    b = ConnectFourBoard()
    poser(b, [(5, 3, 1), (5, 2, 2), (4, 3, 1), (5, 4, 2), (3, 3, 1)])
    assert b.heuristicEval2(1) == -b.heuristicEval2(2)


def test_heuristique2_trois_valent_plus_que_deux():
    # Contrairement à l'heuristique 1, avoir plus de pions dans une ligne ouverte rapporte plus.
    deux = ConnectFourBoard()
    poser(deux, [(5, 1, 1), (5, 2, 1)])
    trois = ConnectFourBoard()
    poser(trois, [(5, 1, 1), (5, 2, 1), (5, 3, 1)])
    assert trois.heuristicEval2(1) > deux.heuristicEval2(1)


def test_heuristique2_victoire():
    b = ConnectFourBoard()
    poser(b, [(5, 0, 1), (5, 1, 1), (5, 2, 1), (5, 3, 1)])
    assert b.heuristicEval2(1) == VICTOIRE
    assert b.heuristicEval2(2) == -VICTOIRE


def test_heuristique2_differente_de_la_1():
    # Trois pions alignés, ouverts : l'heuristique 1 ne fait pas la différence avec deux pions,
    # l'heuristique 2 si. Les deux heuristiques donnent donc des valeurs différentes.
    b = ConnectFourBoard()
    poser(b, [(5, 1, 1), (5, 2, 1), (5, 3, 1), (5, 5, 2)])
    assert b.heuristicEval(1) != b.heuristicEval2(1)


def test_heuristique_valeur_de_victoire_la_plus_grande():
    # Même sur un plateau très favorable, aucune heuristique n'atteint la valeur d'une victoire.
    b = ConnectFourBoard()
    poser(b, [(5, 1, 1), (5, 2, 1), (5, 3, 1), (4, 1, 1), (4, 2, 1), (4, 3, 1), (3, 1, 1), (3, 2, 1), (3, 3, 1)])
    assert b.heuristicEval2(1) < VICTOIRE


# ---------- Étape 8 : MinimaxAlphaBetaPruning ----------

def partie_de_depart(coups):
    # Joue une suite de colonnes (1 puis 2 puis 1...) pour obtenir un plateau de test.
    b = ConnectFourBoard()
    piece = 1
    for col in coups:
        for (row, c) in b.getPossibleMoves():
            if c == col:
                b.makeMove(row, c, piece)
        if piece == 1:
            piece = 2
        else:
            piece = 1
    return b


def test_ordre_des_coups_centre_d_abord():
    b = ConnectFourBoard()
    colonnes = []
    for (row, col) in coups_du_centre_vers_les_bords(b.getPossibleMoves()):
        colonnes.append(col)
    assert colonnes == [3, 2, 4, 1, 5, 0, 6]


def test_ia_prend_la_victoire_immediate():
    # L'IA (pion 2) a 3 pions alignés en bas : elle doit jouer en colonne 4 et gagner.
    b = ConnectFourBoard()
    poser(b, [(5, 1, 2), (5, 2, 2), (5, 3, 2), (5, 0, 1), (4, 0, 1), (4, 1, 1)])
    jeu = Play(b, profondeur=3, heuristique=1, piece_ia=2)
    assert jeu.MinimaxAlphaBetaPruning() == (5, 4)


def test_ia_bloque_la_victoire_de_l_adversaire():
    # L'adversaire (pion 1) menace de gagner en colonne 4 : l'IA (pion 2) doit la boucher.
    b = ConnectFourBoard()
    poser(b, [(5, 1, 1), (5, 2, 1), (5, 3, 1), (5, 0, 2), (4, 1, 2)])
    for heuristique in [1, 2]:
        jeu = Play(b, profondeur=3, heuristique=heuristique, piece_ia=2)
        assert jeu.MinimaxAlphaBetaPruning() == (5, 4)


def test_ia_ne_modifie_pas_le_plateau():
    b = partie_de_depart([3, 3, 2, 4, 1])
    avant = copier_plateau(b)
    jeu = Play(b, profondeur=4, heuristique=2, piece_ia=2)
    jeu.MinimaxAlphaBetaPruning()
    assert b.board == avant.board


def test_ia_plateau_plein_pas_de_coup():
    b = ConnectFourBoard()
    for row in range(ROWS):
        for col in range(COLS):
            b.board[row][col] = 1
    jeu = Play(b, profondeur=3, heuristique=1, piece_ia=2)
    assert jeu.MinimaxAlphaBetaPruning() is None


def test_elagage_meme_valeur_que_minimax_simple():
    # Sur plusieurs plateaux et les deux heuristiques, alpha-bêta donne exactement la même valeur
    # que le Minimax sans élagage, en visitant moins de noeuds.
    departs = [[3], [3, 3, 2, 4, 1], [0, 6, 3, 3, 4, 2, 2, 5], [3, 4, 3, 4, 3, 4, 2, 2, 1, 1]]
    for coups in departs:
        for heuristique in [1, 2]:
            b = partie_de_depart(coups)
            # Le joueur qui doit jouer : 1 si le nombre de pions posés est pair, sinon 2.
            if len(coups) % 2 == 0:
                piece_ia = 1
            else:
                piece_ia = 2
            jeu = Play(b, profondeur=4, heuristique=heuristique, piece_ia=piece_ia)
            compteur = [0]
            valeur_simple = minimax_simple(jeu, b, 4, True, compteur)
            jeu.noeuds = 0
            valeur_ab = jeu.valeur_minimax(b, 4, float("-inf"), float("inf"), True)
            assert valeur_ab == valeur_simple
            assert jeu.noeuds < compteur[0]


# ---------- Étape 9 : humanTurn et computerTurn ----------

def test_humanTurn_pose_le_pion_de_l_humain():
    b = ConnectFourBoard()
    jeu = Play(b, profondeur=3, heuristique=1, piece_ia=2)
    assert jeu.humanTurn(3) == (5, 3)
    assert b.board[5][3] == 1
    assert jeu.humanTurn(3) == (4, 3)
    assert b.board[4][3] == 1


def test_humanTurn_refuse_une_colonne_pleine():
    b = ConnectFourBoard()
    poser(b, [(0, 2, 2), (1, 2, 1), (2, 2, 1), (3, 2, 2), (4, 2, 2), (5, 2, 1)])
    jeu = Play(b, profondeur=3, heuristique=1, piece_ia=2)
    avant = copier_plateau(b)
    assert jeu.humanTurn(2) is None
    assert b.board == avant.board


def test_computerTurn_pose_le_pion_de_l_ia():
    b = ConnectFourBoard()
    jeu = Play(b, profondeur=3, heuristique=1, piece_ia=2)
    jeu.humanTurn(0)
    coup = jeu.computerTurn()
    assert b.board[coup[0]][coup[1]] == 2
    nombre_de_pions = 0
    for ligne in b.board:
        for case in ligne:
            if case != 0:
                nombre_de_pions = nombre_de_pions + 1
    assert nombre_de_pions == 2


def test_computerTurn_plateau_plein():
    b = ConnectFourBoard()
    for row in range(ROWS):
        for col in range(COLS):
            b.board[row][col] = 1
    jeu = Play(b, profondeur=3, heuristique=1, piece_ia=2)
    assert jeu.computerTurn() is None


def test_partie_humain_contre_ia_jusqu_a_la_fin():
    # L'humain joue toujours la première colonne libre ; la partie doit se terminer sans erreur.
    b = ConnectFourBoard()
    jeu = Play(b, profondeur=3, heuristique=1, piece_ia=2)
    coups = 0
    while not b.gameOver():
        colonne_libre = b.getPossibleMoves()[0][1]
        jeu.humanTurn(colonne_libre)
        if not b.gameOver():
            jeu.computerTurn()
        coups = coups + 1
        assert coups < 50
    assert b.win(1) or b.win(2) or len(b.getPossibleMoves()) == 0


def test_coup_refuse_hors_plateau_ou_en_l_air():
    b = ConnectFourBoard()
    assert b.makeMove(6, 0, 1) is False
    assert b.makeMove(-1, 0, 1) is False
    assert b.makeMove(5, 7, 1) is False
    assert b.makeMove(3, 3, 1) is False   # un pion ne reste pas en l'air
    assert b.board == ConnectFourBoard().board


# ---------- Étape 10 : IA 1 contre IA 2 ----------

def test_partie_ia_contre_ia():
    # IA 1 (pion 1, heuristique 1) contre IA 2 (pion 2, heuristique 2) : la partie se termine,
    # chaque IA joue son propre pion, et les deux heuristiques sont bien différentes.
    b = ConnectFourBoard()
    ia_1 = Play(b, profondeur=3, heuristique=1, piece_ia=1)
    ia_2 = Play(b, profondeur=3, heuristique=2, piece_ia=2)
    assert ia_1.heuristique != ia_2.heuristique
    joueur = 1
    nombre_de_coups = 0
    while not b.gameOver():
        if joueur == 1:
            coup = ia_1.computerTurn()
        else:
            coup = ia_2.computerTurn()
        assert b.board[coup[0]][coup[1]] == joueur
        nombre_de_coups = nombre_de_coups + 1
        joueur = 3 - joueur
    assert nombre_de_coups <= ROWS * COLS
    assert b.win(1) or b.win(2) or len(b.getPossibleMoves()) == 0


def test_comparaison_recherche():
    # Pour chaque profondeur : l'élagage visite moins de noeuds que le Minimax simple (ou autant à la profondeur 1).
    for profondeur in [1, 2, 3]:
        simple, h1, h2 = mesurer_recherche(profondeur)
        assert h1[0] <= simple[0] and h2[0] <= simple[0]
        if profondeur >= 3:
            assert h1[0] < simple[0] and h2[0] < simple[0]


def test_comparaison_partie():
    gagnant, coups, duree = jouer_partie_ia(2, 1)
    assert gagnant in [0, 1, 2]
    assert 7 <= coups <= 42
    assert duree >= 0


def test_play_garde_valeur_et_temps():
    jeu = Play(ConnectFourBoard(), profondeur=3, heuristique=1, piece_ia=2)
    jeu.computerTurn()
    assert jeu.noeuds > 0
    assert jeu.temps >= 0
    assert jeu.valeur != float("-inf")


if __name__ == "__main__":
    test_plateau_vide()
    test_coups_possibles_plateau_vide()
    test_chute_du_pion()
    test_coup_refuse()
    test_coup_refuse_hors_plateau_ou_en_l_air()
    test_colonne_pleine()
    test_pas_de_victoire_au_depart()
    test_victoire_horizontale()
    test_victoire_verticale()
    test_victoire_diagonale()
    test_victoire_anti_diagonale()
    test_trois_pions_ne_suffisent_pas()
    test_alignement_coupe_par_adversaire()
    test_victoire_au_bord()
    test_match_nul()
    test_ligne_gagnante()
    test_nombre_de_lignes_gagnantes()
    test_heuristique_plateau_vide()
    test_heuristique_un_pion_au_centre()
    test_heuristique_pion_dans_un_coin()
    test_heuristique_symetrie()
    test_heuristique_victoire()
    test_heuristique_ligne_bloquee_par_adversaire()
    test_heuristique2_plateau_vide()
    test_heuristique2_un_pion_au_centre()
    test_heuristique2_symetrie()
    test_heuristique2_trois_valent_plus_que_deux()
    test_heuristique2_victoire()
    test_heuristique2_differente_de_la_1()
    test_heuristique_valeur_de_victoire_la_plus_grande()
    test_ordre_des_coups_centre_d_abord()
    test_ia_prend_la_victoire_immediate()
    test_ia_bloque_la_victoire_de_l_adversaire()
    test_ia_ne_modifie_pas_le_plateau()
    test_ia_plateau_plein_pas_de_coup()
    test_elagage_meme_valeur_que_minimax_simple()
    test_humanTurn_pose_le_pion_de_l_humain()
    test_humanTurn_refuse_une_colonne_pleine()
    test_computerTurn_pose_le_pion_de_l_ia()
    test_computerTurn_plateau_plein()
    test_partie_humain_contre_ia_jusqu_a_la_fin()
    test_partie_ia_contre_ia()
    test_comparaison_recherche()
    test_comparaison_partie()
    test_play_garde_valeur_et_temps()
    print("Tous les tests passent.")
