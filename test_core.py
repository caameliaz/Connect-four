# Tests avec de simples assert (pas de pytest).
# Sera rempli au fur et à mesure des étapes 1, 2, 6, 7 et 8.

from connect_four import ConnectFourBoard, ROWS, COLS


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


if __name__ == "__main__":
    test_plateau_vide()
    test_coups_possibles_plateau_vide()
    test_chute_du_pion()
    test_coup_refuse()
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
    print("Tous les tests passent.")
