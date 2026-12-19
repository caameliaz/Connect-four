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
- [x] Étape 8 — `MinimaxAlphaBetaPruning` (Figure 4.13 du chapitre) + tests — 2026-12-15 — docs/logs/2026-12-15_session-10.md
- [x] Étape 9 — Classe `Play` (`humanTurn`, `computerTurn`) et mode Humain contre IA dans l'interface (l'IA joue avec l'heuristique 1, le joueur humain clique ; retire le jeu à deux souris provisoire) — 2026-12-15 — docs/logs/2026-12-15_session-11.md
- [x] Étape 10 — Mode IA 1 contre IA 2 dans l'interface (heuristique 1 contre heuristique 2, petite pause fixe entre les coups pour suivre la partie) — 2026-12-15 — docs/logs/2026-12-15_session-12.md
- [x] Étape 11 — Relecture : vérifier une par une les lignes de l'énoncé (`docs/SPEC.md`, section 1) — 2026-12-15 — docs/logs/2026-12-15_session-15.md

## Bonus hors énoncé (étapes 12 à 14) — seulement une fois les étapes 0 à 11 terminées
- [x] Étape 10b — (bonus demandé par cam, hors énoncé) Fenêtre « Contre qui veux-tu jouer ? » avant le mode Humain contre IA : Smart Jack (heuristique 1) ou Ganon Jack (heuristique 2) — 2026-12-15 — docs/logs/2026-12-15_session-13.md
- [x] Étape 12 — Réglage de la vitesse dans le mode IA 1 contre IA 2 — 2026-12-15 — docs/logs/2026-12-15_session-16.md (demandé par cam : trois boutons Lent / Normal / Rapide)
- [x] Étape 13 — Affichage du nombre de nœuds explorés et du temps de calcul de l'IA (dans la carte d'infos du panneau) — 2026-12-15 — docs/logs/2026-12-15_session-17.md (carte « Infos de l'IA » remplie ; détails de chaque coup dans l'écran Lab)
- [x] Étape 13b — (bonus demandé par cam) Écran « Comparer les IA » (bouton sous Jouer, tableaux Minimax simple / alpha-bêta h1 / h2 et parties h1 contre h2) et bouton « Lab » en fin de partie (détails de chaque coup) — 2026-12-15 — docs/logs/2026-12-15_session-17.md
- [ ] Étape 14 — Choix de la profondeur et de l'heuristique de chaque IA dans l'écran de choix du mode

## Fin
- [x] Étape 15 — Relecture finale — 2026-12-16 — docs/logs/2026-12-16_session-02.md
- [ ] Étape 16 — Explications (`docs/EXPLICATIONS.md`) : le fichier existe déjà et est complété à chaque étape ; ici, relecture finale

## Heuristiques (demandé)
- [x] Étape 17 — Retrait des commentaires du code — 2026-12-19 — docs/logs/2026-12-19_session-01.md
- [x] Étape 18 — `heuristiques.py` et heuristique 3 (menaces jouables) + tests — 2026-12-19 — docs/logs/2026-12-19_session-01.md
- [x] Étape 19 — h3 dans l'interface et la comparaison, choix de l'heuristique de chaque IA (la partie « heuristique » de l'étape 14 ; le choix de la profondeur n'est pas fait) — 2026-12-19 — docs/logs/2026-12-19_session-01.md

## Prochaine étape
Étape 16 — Relecture finale de `docs/EXPLICATIONS.md`. La formulation du jeu (question 1 de l'énoncé) y est ajoutée. L'étape 14 (bonus hors énoncé) n'est pas faite.
