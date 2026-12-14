# PLAN — Connect Four

Une étape par tour de travail. Cocher, dater et indiquer le log au fur et à mesure. Ne jamais contredire `docs/SPEC.md`.

- [x] Étape 0 — Mise en place du dépôt et du projet — 2026-12-14 — docs/logs/2026-12-14_session-01.md
- [ ] Étape 1 — Plateau (`connect_four.py`) : `board`, `getPossibleMoves`, `makeMove` + tests de base
- [ ] Étape 2 — Victoire et fin de partie : `win`, `gameOver` + tests (4 directions, match nul)
- [ ] Étape 3 — Heuristique 1 : `heuristicEval(piece)` (fenêtres de 4 cases, centre) + tests
- [ ] Étape 4 — Heuristique 2 (différente de la 1, pour le mode IA contre IA) + tests
- [ ] Étape 5 — `MinimaxAlphaBetaPruning` (Figure 4.13 du chapitre) + tests
- [ ] Étape 6 — Classe `Play` : `humanTurn`, `computerTurn`, boucle de partie en mode console (`main.py --console`)
- [ ] Étape 7 — Validation du cœur : parties IA contre IA en console, comparaison des deux heuristiques
- [ ] Étape 8 — GUI : plateau et jeu Humain contre IA
- [ ] Étape 9 — GUI : menu (mode, profondeur, heuristique) et mode IA 1 contre IA 2
- [ ] Étape 10 — Relecture finale
- [ ] Étape 11 — Explications (`docs/EXPLICATIONS.md`)

## Prochaine étape
Étape 1 — Plateau. Dans `connect_four.py`, écrire la classe `ConnectFourBoard` : matrice 6 lignes × 7 colonnes remplie de 0, `getPossibleMoves()` (case libre la plus basse de chaque colonne non pleine, sous forme `(row, col)`) et `makeMove(row, col, piece)`. Ajouter les tests dans `test_core.py`, les lancer, puis cocher l'étape.
