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
- [x] Étape 6 — Heuristique 1 (celle du cours, X(s) − O(s)) : `heuristicEval(piece)` + tests — 2026-12-14 — docs/logs/2026-12-14_session-08.md
- [x] Étape 7 — Heuristique 2 (`heuristicEval2`, lignes pondérées par le nombre de pions + bonus du centre) + tests — 2026-12-14 — docs/logs/2026-12-14_session-09.md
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
- [ ] Étape 16 — Explications (`docs/EXPLICATIONS.md`) : le fichier existe déjà et est complété à chaque étape ; ici, relecture finale

## Prochaine étape
Étape 8 — `MinimaxAlphaBetaPruning` (Figure 4.13 du chapitre, copiée dans `docs/SPEC.md` section 2.3), dans la classe `Play` de `play.py`. Fidèle au pseudo-code : profondeur limite, `v >= beta` coupe pour MAX, `v <= alpha` coupe pour MIN, `heuristicEval` quand la profondeur vaut 0 ou que l'état est terminal (`gameOver`). Les successeurs sont des **copies** du plateau (pas de `undoMove`, hors énoncé). L'heuristique à utiliser est un paramètre (heuristique 1 = `heuristicEval`, heuristique 2 = `heuristicEval2`), pour que l'étape 10 puisse mettre deux IA différentes face à face. Essayer les colonnes du centre vers les bords (même algorithme, plus de coupures). Tests : l'IA joue un coup gagnant immédiat quand il existe, bloque un coup gagnant de l'adversaire, et le résultat est le même avec et sans élagage (le Minimax simple et l'alpha-bêta choisissent la même valeur). Compléter `docs/EXPLICATIONS.md`.
