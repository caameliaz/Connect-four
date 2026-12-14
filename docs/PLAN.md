# PLAN — Connect Four

Une étape par tour de travail. Cocher, dater et indiquer le log au fur et à mesure. Ne jamais contredire `docs/SPEC.md`.

L'interface vient tôt dans le plan, pour voir le jeu à l'écran. Les règles restent toujours dans `ConnectFourBoard` : l'interface les réutilise, elle ne les réécrit pas.

## Ce que demande l'énoncé (étapes 0 à 11)
- [x] Étape 0 — Mise en place du dépôt et du projet — 2026-12-14 — docs/logs/2026-12-14_session-01.md
- [x] Étape 1 — Plateau (`connect_four.py`) : `board`, `getPossibleMoves`, `makeMove` + tests de base — 2026-12-14 — docs/logs/2026-12-14_session-02.md
- [x] Étape 2 — Victoire et fin de partie : `win`, `gameOver` + tests (4 directions, match nul) — 2026-12-14 — docs/logs/2026-12-14_session-02.md
- [x] Étape 3 — Interface : fenêtre Pygame, plateau en bois, pièces rustiques (têtes de Jack), clic sur une colonne, chute du pion, annonce de la victoire ou du match nul — 2026-12-14 — docs/logs/2026-12-14_session-03.md
- [x] Étape 4 — Interface : écran d'accueil, choix des deux modes de l'énoncé (Humain contre IA, IA 1 contre IA 2), bouton « Menu », fenêtre agrandie, panneau réorganisé — 2026-12-14 — docs/logs/2026-12-14_session-04.md
- [x] Étape 5 — Interface : « Jack VS Robot » dans le panneau, barre sur les 4 pions gagnants (`getWinningLine`), réactions animées (content / triste), robot méchant pour l'IA 2 — 2026-12-14 — docs/logs/2026-12-14_session-04.md
- [x] Étape 5b — Interface : panneau de droite refait (têtes en haut avec VS, allumée ou grisée selon le tour, cartes d'infos avec la place des futures infos de l'IA ; les corps essayés en session 05 sont retirés) — 2026-12-14 — docs/logs/2026-12-14_session-05.md et session-06.md
- [x] Étape 5c — Interface : design system de chess dans `theme.py` (fond, panneau, cartes, boutons, police), accueil et choix du mode refaits, vraies pièces en métal, trous du plateau avec épaisseur — 2026-12-14 — docs/logs/2026-12-14_session-07.md
- [ ] Étape 6 — Heuristique 1 : `heuristicEval(piece)` + tests
- [ ] Étape 7 — Heuristique 2, différente de la 1 (pour le mode IA 1 contre IA 2) + tests
- [ ] Étape 8 — `MinimaxAlphaBetaPruning` (Figure 4.13 du chapitre) + tests
- [ ] Étape 9 — Classe `Play` (`humanTurn`, `computerTurn`) et mode Humain contre IA dans l'interface (l'IA joue avec l'heuristique 1, le joueur humain clique ; retire le jeu à deux souris provisoire)
- [ ] Étape 10 — Mode IA 1 contre IA 2 dans l'interface (heuristique 1 contre heuristique 2, petite pause fixe entre les coups pour suivre la partie)
- [ ] Étape 11 — Relecture : vérifier une par une les lignes de l'énoncé (`docs/SPEC.md`, section 1)

## Bonus hors énoncé (étapes 12 à 14) — seulement une fois les étapes 0 à 11 terminées
- [ ] Étape 12 — Réglage de la vitesse dans le mode IA 1 contre IA 2
- [ ] Étape 13 — Affichage du nombre de nœuds explorés et du temps de calcul de l'IA (dans la carte d'infos du panneau)
- [ ] Étape 14 — Choix de la profondeur et de l'heuristique de chaque IA dans l'écran de choix du mode

## Fin
- [ ] Étape 15 — Relecture finale
- [ ] Étape 16 — Explications (`docs/EXPLICATIONS.md`)

## Prochaine étape
Étape 6 — Heuristique 1. Dans `connect_four.py`, écrire `ConnectFourBoard.heuristicEval(piece)` : un nombre qui évalue l'état pour le joueur `piece` (plus il est grand, meilleur est l'état). Idée classique : parcourir toutes les fenêtres de 4 cases alignées (horizontales, verticales, diagonales), donner des points aux fenêtres avec 2 ou 3 pions de `piece` et aucun pion adverse, enlever des points si l'adversaire a 3 pions et une case libre, et un petit bonus pour la colonne du centre. Ajouter les tests dans `test_core.py` (plateau vide = 0, un 3 aligné vaut plus qu'un 2, symétrie entre les deux joueurs), les lancer, puis cocher l'étape.
