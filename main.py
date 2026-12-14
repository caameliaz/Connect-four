# Point d'entrée du programme.
# Usage : python main.py  -> lance l'interface graphique (Pygame)
# (accueil, choix du mode « Humain contre IA » ou « IA 1 contre IA 2 », puis la partie)

from gui import Game


def main():
    jeu = Game()
    jeu.run()


if __name__ == "__main__":
    main()
