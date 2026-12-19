# Connect Four — Problem Solving (M1 Visual Computing, USTHB)

Modélisation du jeu Puissance 4 (Connect Four) et joueur artificiel basé sur Minimax avec élagage alpha-bêta, avec une interface Pygame. Projet 4 du module Problem Solving (Chapitre 4 : Adversarial Search).

Deux modes : **Humain contre IA** et **IA 1 contre IA 2** (heuristiques au choix).

## Reprendre le projet

Avant de coder quoi que ce soit, lire dans cet ordre :

1. `CLAUDE.md` (racine) — règles du projet, workflow git/logs, style de code attendu.
2. `docs/PLAN.md` — la checklist qui dit où on en est et quelle est la prochaine étape.
3. `docs/logs/` — les 2 ou 3 fichiers les plus récents (journal de chaque session).
4. `docs/SPEC.md` — la spécification complète (ne jamais la contredire).

## État d'avancement

Tout ce que demande l'énoncé est fait : les classes `ConnectFourBoard` et `Play`, l'algorithme Minimax avec élagage alpha-bêta, trois heuristiques et les deux modes. En plus : le choix de l'adversaire (Smart Jack, Ganon Jack ou Super Ganon), le réglage de la vitesse, l'écran « Comparer les IA » et les détails de fin de partie. Le suivi des étapes est dans `docs/PLAN.md`.

## Installation

1. Python 3 (vérifier avec `python --version` ; sous Windows, essayer `py` si `python` n'est pas reconnu).
2. Cloner le projet :
   ```
   git clone https://github.com/caameliaz/Connect-four.git
   cd Connect-four
   ```
3. Installer `pygame`, pour l'interface graphique : `pip install pygame` (si l'installation échoue avec une version très récente de Python, essayer `pip install pygame-ce`).

## Lancer

```
python main.py             # interface graphique
python test_core.py        # tests
```

## Crédits
Le style de l'interface (fond brun, bois, laiton, cartes, boutons) reprend le style « Cavalier Jack » du projet chess. Les têtes et les pièces des personnages sont des images générées pour le projet.

## Organisation

```
connect_four.py   classe ConnectFourBoard (plateau, règles)
heuristiques.py   les 3 heuristiques
play.py           classe Play (humanTurn, computerTurn, MinimaxAlphaBetaPruning)
comparaison.py    mesures de l'écran « Comparer les IA »
gui.py            interface Pygame (accueil, choix du mode, partie, comparaison, détails)
theme.py          design system : couleurs, police, bois et laiton dessinés par le code
assets_loader.py  chargement des têtes et des pièces des personnages
assets/           images de Jack et des robots (têtes, pièces)
main.py           point d'entrée
test_core.py      tests
docs/             énoncé et cours (PDF), SPEC.md, PLAN.md, logs/
```
