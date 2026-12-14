# Classe Play : déroule une partie de Connect Four.
# L'algorithme de recherche est Minimax avec élagage alpha-bêta,
# voir cours chapitre 4, section 4.2.4, Figure 4.13 (profondeur limitée, heuristicEval aux feuilles).


class Play:

    def __init__(self):
        # Prépare la partie (plateau, joueur courant, profondeur de recherche...).
        pass

    def humanTurn(self):
        # Permet à l'utilisateur de jouer son tour.
        pass

    def computerTurn(self):
        # Permet à l'ordinateur de jouer son tour.
        # Le coup est choisi avec MinimaxAlphaBetaPruning().
        pass

    def MinimaxAlphaBetaPruning(self):
        # Fonction de recherche Minimax avec élagage alpha-bêta (Figure 4.13 du cours).
        # Retourne le meilleur coup à jouer.
        pass
