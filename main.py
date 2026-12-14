# Point d'entrée du programme.
# Usage : python main.py  -> lance l'interface graphique (Pygame)
# (le menu avec les deux modes sera ajouté à l'étape 4)

from gui import Game


def main():
    jeu = Game()
    jeu.run()


if __name__ == "__main__":
    main()
