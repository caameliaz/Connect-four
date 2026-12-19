# CLAUDE.md — Connect Four (Problem Solving, M1 Visual Computing, USTHB)

Projet Python 3 + Pygame (Projet 4 : jeu Puissance 4 avec Minimax et élagage alpha-bêta). Le travail se fait en plusieurs sessions, donc tout doit être traçable dans le dépôt : https://github.com/caameliaz/Connect-four, branche `main`.

## 1. Sources de vérité (à lire dans cet ordre en reprenant le travail)
1. `docs/PLAN.md` — la checklist des étapes. Elle dit ce qui est fait et ce qui vient ensuite.
2. `docs/logs/` — un fichier par session de travail (le plus récent en dernier). Lire les 2 ou 3 derniers.
3. `docs/SPEC.md` — la spécification complète (énoncé + extraits du cours + contrat technique). **Ne jamais la contredire.** Si elle semble fausse, le dire à l'utilisatrice et attendre.
4. `docs/Project 4.pdf` et `docs/Chapter 4.pdf` — documents d'origine. Ne pas les modifier. Ne les relire que si une étape a besoin des figures.

## 2. Règles de travail
- **Une étape de `docs/PLAN.md` par tour, jamais plus.** Finir l'étape, la vérifier, la cocher, écrire le log, puis S'ARRÊTER et résumer en 5 lignes maximum (ce qui a été fait, comment c'est vérifié, étape suivante). Attendre que l'utilisatrice dise « continue ».
- Si une étape est trop grosse, la découper d'abord dans `docs/PLAN.md`.
- Ne pas coller des fichiers entiers dans le chat, ne pas relire ce qu'on vient d'écrire, ne pas relire les PDF une fois `docs/SPEC.md` écrit, rester bref.
- Ne poser une question que si on est bloqué. Ne jamais inventer d'identité git ni d'identifiants.
- Ne jamais utiliser `git push --force` ni `git reset --hard`, ne jamais supprimer un fichier que l'utilisatrice n'a pas demandé de supprimer.

## 3. Règles de code
- Le code doit avoir l'air **fait par une étudiante** : simple, lisible, fonctions et classes ordinaires, boucles et `if`. Pas de dataclasses, de décorateurs, de classes abstraites, de threads, de typage lourd ni de one-liners malins.
- **Le code n'a plus de commentaires ni de docstrings** : ne pas en ajouter. Les explications vont dans `docs/EXPLICATIONS.md` (en français). Identifiants en anglais pour les noms de l'énoncé, qui sont exacts (`ConnectFourBoard`, `getPossibleMoves`, `makeMove`, `win`, `gameOver`, `heuristicEval`, `Play`, `humanTurn`, `computerTurn`, `MinimaxAlphaBetaPruning`), tout le reste en snake_case.
- Bibliothèque standard + `pygame` uniquement.
- Ne rien ajouter que l'énoncé ne demande pas : pas de Negamax, pas de table de transposition, pas de classes supplémentaires en dehors de celles de `docs/SPEC.md`.
- Chaque règle du jeu vit à **un seul endroit** : la classe `ConnectFourBoard`. L'interface graphique et `Play` la réutilisent, ils ne la réécrivent jamais.
- Les tests sont de simples scripts avec `assert` (`python test_core.py`), pas de pytest. Lancer les tests de l'étape avant de la cocher.

## 4. Journal de session (obligatoire)
À la **fin de chaque étape** (et aussi avant de s'arrêter en cours de route), créer ou mettre à jour le log de session :

- Fichier : `docs/logs/AAAA-MM-JJ_session-NN.md` (NN = 01, 02, … pour une même journée ; un fichier par session, en **français**).
- Modèle :

```
# Session NN — AAAA-MM-JJ
- Auteur : cam
- Étape(s) du plan : <numéros>
- Statut en fin de session : terminé | en cours (préciser où on s'est arrêté)

## Ce qui a été fait
<liste courte et concrète>

## Fichiers créés / modifiés
<liste>

## Décisions prises et pourquoi
<choix de conception, interprétation d'une règle, alternatives écartées>

## Vérifications
<commandes lancées, résultats : tests, parties, temps de calcul>

## Problèmes / questions ouvertes
<ce qui bloque, doutes, à demander à la prof>

## Prochaine étape
<étape exacte du plan à faire ensuite + tout ce qu'il faut savoir pour la reprendre>
```

- Ensuite mettre à jour `docs/PLAN.md` : cocher l'étape (`[x]`), écrire la date et le nom du log à côté, et mettre à jour la section « Prochaine étape ».
- Les logs ne sont jamais supprimés ni réécrits après coup (on ajoute une nouvelle session). Une correction va dans le log suivant.

## 5. Workflow git
- **Claude ne fait jamais `git commit` ni `git push`** : c'est l'utilisatrice qui les lance elle-même. Claude prépare les fichiers et fournit les commandes et le message de commit.
- Aucune mention de Claude ni d'IA dans les messages de commit, les fichiers ou les logs (pas de ligne `Co-Authored-By`).
- En début de session : `git pull --rebase origin main`, puis `git status`.
- Un commit par étape terminée (code + tests + `docs/PLAN.md` + log ensemble), message en français au format `Étape N : <résumé court>`. Ne jamais committer `__pycache__/`, `.venv/`, `.vscode/`.
- Push vers `origin main` à la fin de chaque étape.

## 6. Le projet en un coup d'œil
```
CLAUDE.md                  ce fichier
README.md                  présentation et lancement
docs/                      PDF, SPEC.md, PLAN.md, logs/, EXPLICATIONS.md (complété à chaque étape)
connect_four.py            classe ConnectFourBoard (plateau, règles)
heuristiques.py            les 3 heuristiques
play.py                    classe Play (tour humain, tour de l'IA, MinimaxAlphaBetaPruning)
comparaison.py             bonus : mesures de l'écran « Comparer les IA » (Minimax simple, alpha-bêta h1, h2 et h3, parties entre heuristiques)
gui.py                     interface Pygame (accueil, choix du mode, partie)
theme.py                   design system (style de chess) : couleurs, police, bois, cartes, boutons
assets_loader.py           chargement des têtes et des pièces des personnages
assets/                    images fournies (têtes et pièces de Jack et des robots)
main.py                    point d'entrée : python main.py
test_core.py               tests (simples assert)
```
Lancer : `python main.py` · Tester : `python test_core.py`
