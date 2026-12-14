# Connect Four — Problem Solving (M1 Visual Computing, USTHB)

Modélisation du jeu Puissance 4 (Connect Four) et joueur artificiel basé sur Minimax avec élagage alpha-bêta, avec une interface Pygame. Projet 4 du module Problem Solving (Chapitre 4 : Adversarial Search).

Deux modes : **Humain contre IA** et **IA 1 contre IA 2** (deux heuristiques différentes).

## Reprendre le projet

Avant de coder quoi que ce soit, lire dans cet ordre :

1. `CLAUDE.md` (racine) — règles du projet, workflow git/logs, style de code attendu.
2. `docs/PLAN.md` — la checklist qui dit où on en est et quelle est la prochaine étape.
3. `docs/logs/` — les 2 ou 3 fichiers les plus récents (journal de chaque session).
4. `docs/SPEC.md` — la spécification complète (ne jamais la contredire).

## État d'avancement

Voir `docs/PLAN.md`. À ce stade, seule la mise en place (étape 0) est faite : la structure, la documentation et les fichiers vides avec leurs signatures.

## Installation

1. Python 3 (vérifier avec `python --version` ; sous Windows, essayer `py` si `python` n'est pas reconnu).
2. Cloner le projet :
   ```
   git clone https://github.com/caameliaz/Connect-four.git
   cd Connect-four
   ```
3. L'interface graphique demandera `pygame` (`pip install pygame`) : ce sera nécessaire à partir de l'étape 3.

## Lancer

```
python main.py             # interface graphique (à partir de l'étape 3)
python test_core.py        # tests
```

## Crédits
Le décor du jardin (herbe, buissons, lanternes, vases) vient du pack « Pixel Art Top Down - Basic v1.2.3 » (itch.io), déjà utilisé dans le projet Sokoban. Les têtes de Jack et du robot sont des images générées pour le projet.

## Organisation

```
connect_four.py   classe ConnectFourBoard (plateau, règles, heuristiques)
play.py           classe Play (humanTurn, computerTurn, MinimaxAlphaBetaPruning)
gui.py            interface Pygame
main.py           point d'entrée
test_core.py      tests
docs/             énoncé et cours (PDF), SPEC.md, PLAN.md, logs/
```
