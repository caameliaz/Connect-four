# PLAN — Connect Four

Une étape par tour de travail. Cocher, dater et indiquer le log au fur et à mesure. Ne jamais contredire `docs/SPEC.md`.

L'interface vient tôt dans le plan, pour voir le jeu à l'écran. Les règles restent toujours dans `ConnectFourBoard` : l'interface les réutilise, elle ne les réécrit pas.

## Ce que demande l'énoncé (étapes 0 à 10)
- [x] Étape 0 — Mise en place du dépôt et du projet — 2026-12-14 — docs/logs/2026-12-14_session-01.md
- [x] Étape 1 — Plateau (`connect_four.py`) : `board`, `getPossibleMoves`, `makeMove` + tests de base — 2026-12-14 — docs/logs/2026-12-14_session-02.md
- [x] Étape 2 — Victoire et fin de partie : `win`, `gameOver` + tests (4 directions, match nul) — 2026-12-14 — docs/logs/2026-12-14_session-02.md
- [x] Étape 3 — Interface : fenêtre Pygame, plateau en bois, pièces rustiques (têtes de Jack), clic sur une colonne, chute du pion, annonce de la victoire ou du match nul. Provisoire : les deux joueurs alternent à la souris, pour voir le rendu (retiré à l'étape 8) — 2026-12-14 — docs/logs/2026-12-14_session-03.md
- [ ] Étape 4 — Interface : menu avec les deux modes de l'énoncé (Humain contre IA, IA 1 contre IA 2) et retour au menu
- [ ] Étape 5 — Heuristique 1 : `heuristicEval(piece)` + tests
- [ ] Étape 6 — Heuristique 2, différente de la 1 (pour le mode IA 1 contre IA 2) + tests
- [ ] Étape 7 — `MinimaxAlphaBetaPruning` (Figure 4.13 du chapitre) + tests
- [ ] Étape 8 — Classe `Play` (`humanTurn`, `computerTurn`) et mode Humain contre IA dans l'interface (l'IA joue avec l'heuristique 1)
- [ ] Étape 9 — Mode IA 1 contre IA 2 dans l'interface (heuristique 1 contre heuristique 2, petite pause fixe entre les coups pour suivre la partie)
- [ ] Étape 10 — Relecture : vérifier une par une les lignes de l'énoncé (`docs/SPEC.md`, section 1)

## Bonus hors énoncé (étapes 11 à 14) — seulement une fois les étapes 0 à 10 terminées
- [ ] Étape 11 — Réactions de Jack et du robot (content quand il gagne, triste quand il perd)
- [ ] Étape 12 — Réglage de la vitesse dans le mode IA 1 contre IA 2
- [ ] Étape 13 — Affichage du nombre de nœuds explorés et du temps de calcul de l'IA
- [ ] Étape 14 — Menu de choix de la profondeur et de l'heuristique de chaque IA

## Fin
- [ ] Étape 15 — Relecture finale
- [ ] Étape 16 — Explications (`docs/EXPLICATIONS.md`)

## Prochaine étape
Étape 4 — Interface : menu. Ajouter dans `gui.py` un écran de menu avec les deux modes de l'énoncé (« Humain contre IA » et « IA 1 contre IA 2 ») et un moyen de revenir au menu depuis la partie. À ce stade les modes ne sont pas encore branchés sur une IA (elle n'existe pas) : le menu mène à l'écran de jeu actuel. Les têtes du robot (`assets/`, même style que `jack_tetes.jpeg`) remplaceront la tête provisoire dessinée par code dès qu'elles seront fournies.
