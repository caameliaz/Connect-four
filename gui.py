# Interface graphique Pygame du jeu Connect Four.
# Elle réutilise ConnectFourBoard : elle ne réécrit jamais les règles du jeu
# (où tombe un pion, qui a gagné, match nul : tout vient de connect_four.py).
# L'apparence (couleurs, polices, bois, boutons, cartes) vient de theme.py ; les images des
# personnages viennent de assets_loader.py.
#
# Écrans : l'accueil, le choix du mode (avec le choix de l'adversaire), la partie,
# « Comparer les IA » et « Détails de la partie ».
#
# Dans le mode Humain contre IA, l'humain clique sur une colonne et l'IA répond.
# Dans le mode IA 1 contre IA 2, les deux IA jouent toutes seules.

import ctypes
import math
import pygame

import assets_loader as al
import theme
from connect_four import ConnectFourBoard, ROWS, COLS
from play import Play
import comparaison

# Profondeur de recherche de l'IA (nombre de coups regardés à l'avance)
PROFONDEUR_IA = 4
# Vitesse du mode IA 1 contre IA 2 : pause entre deux coups (en millisecondes), au choix de l'utilisateur.
# Chaque réglage : (clé, texte du bouton, pause).
VITESSES = [("lent", "Lent", 1500), ("normal", "Normal", 700), ("rapide", "Rapide", 150)]

# ---------- Dimensions (en pixels) ----------
CASE = 90                      # taille d'une case du plateau
CADRE = 16                     # épaisseur du cadre en bois autour de la grille
LARGEUR_GRILLE = COLS * CASE
HAUTEUR_GRILLE = ROWS * CASE
CADRE_X = 28                   # coin haut-gauche du cadre du plateau
CADRE_Y = 112
PLATEAU_X = CADRE_X + CADRE    # coin haut-gauche de la grille (les trous)
PLATEAU_Y = CADRE_Y + CADRE
PION_Y = 64                    # hauteur du pion qui suit la souris, au-dessus du plateau
TROU_R = 41                    # rayon des trous du plateau
PIECE_D = 78                   # diamètre d'une pièce (un peu plus petit que le trou)
HAUTEUR_TETE = 104             # hauteur des têtes dans le panneau de la partie

# Le panneau de droite, comme dans chess : un grand cadre en bois et des cartes à l'intérieur
PANNEAU_CADRE = pygame.Rect(704, 16, 332, 698)
PX = 720                       # bord gauche du contenu du panneau
PL = 300                       # largeur du contenu
CARTE_TETES = pygame.Rect(PX, 44, PL, 226)
PLAQUE_TOUR = pygame.Rect(PX, 282, PL, 60)
CARTE_COUPS = pygame.Rect(PX, 354, 144, 84)
CARTE_DERNIER = pygame.Rect(PX + 156, 354, 144, 84)
CARTE_IA = pygame.Rect(PX, 450, PL, 150)
BOUTON_REJOUER = pygame.Rect(PX, 612, 144, 46)
BOUTON_MENU = pygame.Rect(PX + 156, 612, 144, 46)
# Le bouton « Lab » qui apparaît à la fin de la partie, à la place des boutons de vitesse
BOUTON_DETAIL = pygame.Rect(PX + 32, 664, 236, 32)
# Les trois boutons de vitesse (mode IA 1 contre IA 2), sous « Rejouer » et « Menu »
BOUTONS_VITESSE = [pygame.Rect(PX + 32 + i * 78, 664, 72, 32) for i in range(3)]

# Les lignes de la carte « Infos de l'IA » (« - » tant qu'aucune IA n'a joué).
INFOS_IA = ["Heuristique", "Profondeur", "Noeuds explorés", "Temps de calcul"]

# Accueil et choix du mode
MILIEU = theme.LARGEUR // 2
ACCUEIL_Y = 138                # haut du bloc de l'accueil (le bloc fait environ 380 px : il est centré)
HAUTEUR_ACCUEIL_TETE = 150
BOUTON_JOUER = pygame.Rect(MILIEU - 410, ACCUEIL_Y + 324, 400, 58)
BOUTON_QUITTER = pygame.Rect(MILIEU + 10, ACCUEIL_Y + 324, 400, 58)
BOUTON_COMPARER = pygame.Rect(MILIEU - 200, ACCUEIL_Y + 398, 400, 58)
MODE_CARTE_1 = pygame.Rect(MILIEU - 400, 140, 380, 340)
MODE_CARTE_2 = pygame.Rect(MILIEU + 20, 140, 380, 340)
BOUTON_RETOUR = pygame.Rect(MILIEU - 130, 520, 260, 46)

# Fenêtre « Contre qui veux-tu jouer ? » (mode Humain contre IA)
FENETRE_ADVERSAIRE = pygame.Rect(MILIEU - 370, 110, 740, 480)
CARTE_SMART = pygame.Rect(MILIEU - 330, 200, 310, 270)
CARTE_GANON = pygame.Rect(MILIEU + 20, 200, 310, 270)
BOUTON_ANNULER = pygame.Rect(MILIEU - 110, 506, 220, 46)

# Les deux adversaires possibles de l'humain : le même algorithme (Minimax alpha-bêta), deux heuristiques.
# Smart Jack = le Robot, qui utilise l'heuristique 1 (celle du cours) comme l'IA 1 ;
# Ganon Jack = le robot méchant, qui utilise l'heuristique 2 comme l'IA 2.
ADVERSAIRES = {
    "smart": {"perso": "robot", "nom": "Smart Jack", "heuristique": 1,
              "texte": "Compte les lignes encore possibles"},
    "ganon": {"perso": "mechant", "nom": "Ganon Jack", "heuristique": 2,
             "texte": "Préfère les lignes presque complètes"},
}

# Les deux personnages affichés sur chaque carte du choix du mode
PERSOS_CARTE = {"humain_ia": ("jack", "robot"), "ia_ia": ("robot", "mechant")}

# Écran « Comparer les IA » (laboratoire) et écran « Détails de la partie »
CARTE_LABO_1 = pygame.Rect(40, 74, 980, 292)
CARTE_LABO_2 = pygame.Rect(40, 378, 980, 244)
BOUTON_RETOUR_LABO = pygame.Rect(MILIEU - 130, 664, 260, 46)
CARTE_JOUEUR_1 = pygame.Rect(40, 80, 380, 216)
CARTE_JOUEUR_2 = pygame.Rect(40, 306, 380, 216)
CARTE_RESULTAT = pygame.Rect(40, 532, 380, 108)
CARTE_COUPS_DETAIL = pygame.Rect(440, 80, 580, 560)
BOUTON_RETOUR_PARTIE = pygame.Rect(40, 652, 380, 46)
LIGNES_VISIBLES = 19           # lignes de la liste des coups visibles sans faire défiler

# ---------- Les deux modes de l'énoncé ----------
# persos : quel personnage joue quel joueur (1 ou 2). noms, tour et victoire : les textes affichés.
MODES = {
    "humain_ia": {
        "titre": "Humain contre IA",
        "sous_titre": "Tu joues contre l'IA",
        "persos": {1: "jack", 2: "robot"},
        "noms": {1: "Jack", 2: "Robot"},
        "tour": {1: "Tour de Jack", 2: "Tour du Robot"},
        "victoire": {1: "Jack a gagné !", 2: "Le Robot a gagné !"},
    },
    "ia_ia": {
        "titre": "IA 1 contre IA 2",
        "sous_titre": "Deux IA, deux heuristiques différentes",
        "persos": {1: "robot", 2: "mechant"},
        "noms": {1: "IA 1", 2: "IA 2"},
        "tour": {1: "Tour de l'IA 1", 2: "Tour de l'IA 2"},
        "victoire": {1: "L'IA 1 a gagné !", 2: "L'IA 2 a gagné !"},
    },
}


def desactiver_lissage_windows():
    # Sous Windows, si l'écran est réglé à 125 % ou 150 %, Windows agrandit la fenêtre en la lissant,
    # et tout devient flou. On prévient Windows que le programme gère lui-même la taille.
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass        # pas Windows : rien à faire


# ---------- Fabrication de la face avant du plateau ----------
def creer_face_avant():
    # Le plateau vu de face : cadre en bois, planches, et 6 x 7 trous qui ont de l'épaisseur
    # (un rebord sombre, un reflet en bas à droite et une ombre à l'intérieur en haut à gauche).
    # Cette image passe DEVANT les pions : on ne les voit que par les trous.
    face = theme.cadre_plateau(LARGEUR_GRILLE, HAUTEUR_GRILLE, CADRE).copy()
    face.blit(theme.face_plateau(LARGEUR_GRILLE, HAUTEUR_GRILLE), (CADRE, CADRE))
    ombre = pygame.Surface((2 * TROU_R, 2 * TROU_R), pygame.SRCALPHA)
    pygame.draw.circle(ombre, (0, 0, 0, 105), (TROU_R, TROU_R), TROU_R)
    pygame.draw.circle(ombre, (0, 0, 0, 0), (TROU_R + 5, TROU_R + 5), TROU_R)
    for row in range(ROWS):
        for col in range(COLS):
            centre = (CADRE + col * CASE + CASE // 2, CADRE + row * CASE + CASE // 2)
            pygame.draw.circle(face, theme.PLANCHE_REFLET, (centre[0] + 2, centre[1] + 2), TROU_R + 4)
            pygame.draw.circle(face, theme.CONTOUR, centre, TROU_R + 4)
            pygame.draw.circle(face, (0, 0, 0, 0), centre, TROU_R)
            face.blit(ombre, (centre[0] - TROU_R, centre[1] - TROU_R))
    return face


def formater_nombre(n):
    # 14781 devient « 14 781 » (plus lisible).
    return "{:,}".format(n).replace(",", " ")


def formater_temps(secondes):
    # Un temps en millisecondes s'il est court, en secondes sinon.
    if secondes < 1:
        return str(int(secondes * 1000)) + " ms"
    return "{:.1f} s".format(secondes)


class Game:

    def __init__(self):
        desactiver_lissage_windows()
        pygame.init()
        pygame.display.set_caption("Connect Four")
        self.ecran = pygame.display.set_mode((theme.LARGEUR, theme.HAUTEUR))
        self.horloge = pygame.time.Clock()

        self.face_avant = creer_face_avant()

        # Personnages : 3 têtes chacun (0 = normal, 1 = content, 2 = triste), et une pièce
        self.tetes = {}
        self.tetes_panneau = {}  # les mêmes, à la taille du panneau
        self.tetes_grises = {}   # les têtes grisées, pour celui qui n'a pas la main
        self.pieces = {}
        images_pieces = al.charger_pieces()
        for cle in al.PERSONNAGES:
            tetes = al.charger_tetes(cle)
            self.tetes[cle] = tetes
            self.tetes_panneau[cle] = []
            self.tetes_grises[cle] = []
            for tete in tetes:
                grande = al.tete_a_hauteur(tete, HAUTEUR_TETE)
                self.tetes_panneau[cle].append(grande)
                self.tetes_grises[cle].append(al.assombrir(grande, 190))
            self.pieces[cle] = al.piece_a_taille(images_pieces[al.PERSONNAGES[cle]["piece"]], PIECE_D)

        self.en_cours = True
        self.ecran_courant = "accueil"     # "accueil", "mode" ou "jeu"
        self.mode = "humain_ia"
        # Laboratoire de comparaison : les mesures sont faites une par image (la fenêtre ne se fige pas)
        self.labo_taches = []
        for profondeur in comparaison.PROFONDEURS:
            self.labo_taches.append(("recherche", profondeur))
        for profondeur in comparaison.PROFONDEURS:
            self.labo_taches.append(("partie", profondeur, 1))
            self.labo_taches.append(("partie", profondeur, 2))
        self.labo_total = len(self.labo_taches)
        self.labo_recherche = {}       # profondeur -> les 3 mesures (Minimax simple, alpha-bêta h1, alpha-bêta h2)
        self.labo_parties = {}         # (profondeur, heuristique qui commence) -> (gagnant, coups, durée)
        self.decalage_detail = 0       # défilement de la liste des coups (écran des détails)
        self.vitesse = "normal"            # réglage de la vitesse du mode IA 1 contre IA 2 (gardé quand on rejoue)
        self.adversaire = "smart"          # "smart" ou "ganon" : contre qui joue l'humain
        self.appliquer_adversaire()
        self.nouvelle_partie()

    def nouvelle_partie(self):
        self.plateau = ConnectFourBoard()
        # La classe Play joue les coups sur ce même plateau. Dans le mode Humain contre IA,
        # l'humain est le joueur 1 (Jack) et l'IA le joueur 2 (Robot).
        self.partie = Play(self.plateau, PROFONDEUR_IA, ADVERSAIRES[self.adversaire]["heuristique"], 2)
        # Mode IA 1 contre IA 2 : chaque IA a son Play. IA 1 (pion 1) joue avec l'heuristique 1,
        # IA 2 (pion 2) avec l'heuristique 2 : les deux heuristiques sont distinctes.
        self.ias = {1: Play(self.plateau, PROFONDEUR_IA, 1, 1), 2: Play(self.plateau, PROFONDEUR_IA, 2, 2)}
        self.temps_dernier_coup = pygame.time.get_ticks()   # sert à la pause entre les coups des IA
        # Historique : un coup par ligne [joueur, colonne (1 à 7), noeuds, temps, valeur] ; None pour l'humain.
        self.historique = []
        self.decalage_detail = 0
        self.joueur = 1
        self.etat = "jeu"          # "jeu" : on attend un clic, "chute" : un pion tombe, "fin" : partie terminée
        self.gagnant = 0           # 1 ou 2 si quelqu'un a gagné, 0 sinon (match nul ou partie en cours)
        self.ligne_gagnante = []   # les 4 cases alignées, pour tracer la barre
        self.temps_fin = 0
        self.derniere_colonne = 0  # numéro (de 1 à 7) de la colonne du dernier coup, 0 s'il n'y en a pas encore
        # Données du pion qui tombe
        self.chute_row = 0
        self.chute_col = 0
        self.chute_y = 0
        self.chute_vitesse = 0

    # ---------- Positions ----------
    def centre_x(self, col):
        return PLATEAU_X + col * CASE + CASE // 2

    def centre_y(self, row):
        return PLATEAU_Y + row * CASE + CASE // 2

    def colonne_proche(self, x):
        # Colonne la plus proche de la souris. Si la souris sort du plateau à gauche ou à droite,
        # on reste sur la première ou la dernière colonne (le pion ne disparaît pas).
        col = (x - PLATEAU_X) // CASE
        if col < 0:
            col = 0
        if col > COLS - 1:
            col = COLS - 1
        return col

    def appliquer_adversaire(self):
        # Met le nom, la tête et les messages du joueur 2 du mode Humain contre IA
        # d'après l'adversaire choisi (Smart Jack ou Ganon Jack).
        adv = ADVERSAIRES[self.adversaire]
        mode = MODES["humain_ia"]
        mode["persos"][2] = adv["perso"]
        mode["noms"][2] = adv["nom"]
        mode["tour"][2] = "Tour de " + adv["nom"]
        mode["victoire"][2] = adv["nom"] + " a gagné !"

    def perso(self, joueur):
        return MODES[self.mode]["persos"][joueur]

    # ---------- Déroulement de la partie ----------
    def lancer_chute(self, coup):
        # Le coup (row, col) est déjà joué sur le plateau : on lance seulement l'animation du pion
        # qui tombe. Pendant la chute, la case d'arrivée reste cachée (voir dessiner_partie).
        self.chute_row = coup[0]
        self.chute_col = coup[1]
        self.chute_y = PION_Y
        self.chute_vitesse = 0
        self.etat = "chute"

    def clic_sur_colonne(self, col):
        # Le joueur a cliqué sur une colonne. Seul l'humain (joueur 1) clique, et seulement dans le
        # mode Humain contre IA : c'est Play.humanTurn qui joue son coup.
        if self.mode == "humain_ia" and self.joueur == 1:
            coup = self.partie.humanTurn(col)
            if coup is not None:
                self.historique.append([1, coup[1] + 1, None, None, None])
                self.lancer_chute(coup)

    def tour_de_l_ia(self):
        # Vrai quand c'est à une IA de jouer (aucun pion en train de tomber) :
        # le joueur 2 dans le mode Humain contre IA, les deux joueurs dans le mode IA 1 contre IA 2.
        if self.etat != "jeu":
            return False
        return self.mode == "ia_ia" or self.joueur == 2

    def ia_peut_jouer(self):
        # Dans le mode IA 1 contre IA 2, on attend un peu après chaque coup. Dans l'autre mode, l'IA répond tout de suite.
        if self.mode == "ia_ia":
            return pygame.time.get_ticks() - self.temps_dernier_coup >= self.pause_ms()
        return True

    def jeu_du_joueur(self, joueur):
        # L'objet Play de l'IA qui joue ce joueur (None pour l'humain du mode Humain contre IA).
        if self.mode == "ia_ia":
            return self.ias[joueur]
        if joueur == 2:
            return self.partie
        return None

    def pause_ms(self):
        # La pause entre deux coups des IA, d'après le réglage de vitesse choisi.
        for cle, texte, pause in VITESSES:
            if cle == self.vitesse:
                return pause
        return 700

    def faire_jouer_ia(self):
        # L'IA choisit son coup avec Minimax alpha-bêta (Play.computerTurn), puis le pion tombe.
        jeu = self.jeu_du_joueur(self.joueur)
        coup = jeu.computerTurn()
        if coup is not None:
            self.historique.append([self.joueur, coup[1] + 1, jeu.noeuds, jeu.temps, jeu.valeur])
            self.lancer_chute(coup)

    def avancer_chute(self):
        # Le pion accélère en tombant. Quand il arrive à sa case, on joue vraiment le coup.
        self.chute_vitesse += 1
        self.chute_y += self.chute_vitesse
        arrivee = self.centre_y(self.chute_row)
        if self.chute_y >= arrivee:
            self.chute_y = arrivee
            self.derniere_colonne = self.chute_col + 1
            self.apres_coup()

    def apres_coup(self):
        self.temps_dernier_coup = pygame.time.get_ticks()
        if self.plateau.win(self.joueur):
            self.gagnant = self.joueur
            self.ligne_gagnante = self.plateau.getWinningLine(self.joueur)
            self.temps_fin = pygame.time.get_ticks()
            self.etat = "fin"
        elif self.plateau.gameOver():
            self.gagnant = 0
            self.temps_fin = pygame.time.get_ticks()
            self.etat = "fin"
        else:
            self.joueur = 3 - self.joueur     # 1 devient 2, 2 devient 1
            self.etat = "jeu"

    def nombre_de_coups(self):
        # Combien de pions sont déjà posés sur le plateau.
        total = 0
        for row in range(ROWS):
            for col in range(COLS):
                if self.plateau.board[row][col] != 0:
                    total += 1
        return total

    # ---------- Boutons ----------
    def boutons(self):
        # La liste des boutons de l'écran courant : (zone, texte, action, principal).
        # Un texte None veut dire que le bouton est dessiné à part (cartes du choix du mode).
        if self.ecran_courant == "accueil":
            return [(BOUTON_JOUER, "Jouer", "jouer", True), (BOUTON_QUITTER, "Quitter", "quitter", False),
                    (BOUTON_COMPARER, "Comparer les IA", "labo", False)]
        if self.ecran_courant == "labo":
            return [(BOUTON_RETOUR_LABO, "Retour", "retour", False)]
        if self.ecran_courant == "detail":
            return [(BOUTON_RETOUR_PARTIE, "Retour à la partie", "retour_partie", True)]
        if self.ecran_courant == "mode":
            return self.boutons_mode()
        if self.ecran_courant == "adversaire":
            return [(CARTE_SMART, None, "smart", False), (CARTE_GANON, None, "ganon", False),
                    (BOUTON_ANNULER, "Annuler", "annuler", False)]
        liste = [(BOUTON_REJOUER, "Rejouer", "rejouer", True), (BOUTON_MENU, "Menu", "menu", False)]
        if self.etat == "fin":
            # La partie est finie : le bouton Lab ouvre les détails de la partie
            liste.append((BOUTON_DETAIL, "Lab : détails de la partie", "detail", False))
        elif self.mode == "ia_ia":
            # Le réglage de vitesse : le bouton du réglage actuel est en orange
            for i in range(len(VITESSES)):
                cle, texte, pause = VITESSES[i]
                liste.append((BOUTONS_VITESSE[i], texte, "vitesse_" + cle, cle == self.vitesse))
        return liste

    def boutons_mode(self):
        # Les boutons de l'écran de choix du mode (dessinés aussi derrière la fenêtre du choix de l'adversaire).
        return [(MODE_CARTE_1, None, "humain_ia", False), (MODE_CARTE_2, None, "ia_ia", False),
                (BOUTON_RETOUR, "Retour", "retour", False)]

    def executer(self, action):
        if action == "jouer":
            self.ecran_courant = "mode"
        elif action == "quitter":
            self.en_cours = False
        elif action == "humain_ia":
            # On demande d'abord contre qui l'humain veut jouer.
            self.ecran_courant = "adversaire"
        elif action == "smart" or action == "ganon":
            self.adversaire = action
            self.appliquer_adversaire()
            self.mode = "humain_ia"
            self.nouvelle_partie()
            self.ecran_courant = "jeu"
        elif action == "annuler":
            self.ecran_courant = "mode"
        elif action == "ia_ia":
            self.mode = action
            self.nouvelle_partie()
            self.ecran_courant = "jeu"
        elif action == "retour":
            self.ecran_courant = "accueil"
        elif action == "labo":
            self.ecran_courant = "labo"
        elif action == "detail":
            self.ecran_courant = "detail"
        elif action == "retour_partie":
            self.ecran_courant = "jeu"
        elif action.startswith("vitesse_"):
            self.vitesse = action[len("vitesse_"):]
        elif action == "rejouer":
            self.nouvelle_partie()
        elif action == "menu":
            self.ecran_courant = "mode"

    def dessiner_boutons(self, liste=None):
        # Les boutons en bois de l'écran courant (les cartes du choix du mode sont dessinées à part).
        souris = pygame.mouse.get_pos()
        if liste is None:
            liste = self.boutons()
        for zone, texte, action, principal in liste:
            if texte is not None:
                if self.ecran_courant == "accueil":
                    taille = 28
                elif action.startswith("vitesse_") or action == "detail":
                    taille = 15
                else:
                    taille = 20
                theme.dessiner_bouton(self.ecran, zone, texte, zone.collidepoint(souris), principal, taille)

    # ---------- Dessin des personnages ----------
    def dessiner_duo(self, zone, cle_gauche, cle_droite, hauteur, bas, ecart):
        # Deux personnages face à face avec « VS » entre eux (choix du mode).
        for cle, position in ((cle_gauche, ecart), (cle_droite, 1 - ecart)):
            tete = al.tete_a_hauteur(self.tetes[cle][0], hauteur)
            self.ecran.blit(tete, (zone.x + int(zone.w * position) - tete.get_width() // 2, bas - tete.get_height()))
        self.ecrire_vs(zone.centerx, bas - hauteur // 2)

    def ecrire_vs(self, x, y):
        theme.ecrire(self.ecran, "VS", 34, theme.CONTOUR, (x + 2, y + 2), True, "center")
        theme.ecrire(self.ecran, "VS", 34, theme.OR, (x, y), True, "center")

    # ---------- Dessin des trois écrans ----------
    def dessiner(self):
        self.ecran.fill(theme.FOND)
        if self.ecran_courant == "accueil":
            self.dessiner_accueil()
        elif self.ecran_courant == "mode":
            self.dessiner_choix_mode()
        elif self.ecran_courant == "adversaire":
            self.dessiner_choix_mode()
            self.dessiner_fenetre_adversaire()
        elif self.ecran_courant == "labo":
            self.dessiner_labo()
        elif self.ecran_courant == "detail":
            self.dessiner_detail()
        else:
            self.dessiner_partie()
        pygame.display.flip()

    def dessiner_accueil(self):
        # Un bloc centré dans la fenêtre : le titre, les trois personnages debout dessous,
        # puis « Jouer » et « Quitter » côte à côte.
        theme.ecrire(self.ecran, "Connect Four", 54, theme.TEXTE, (MILIEU, ACCUEIL_Y), True, "midtop")
        theme.ecrire(self.ecran, "Minimax avec élagage alpha-bêta", 20, theme.OR, (MILIEU, ACCUEIL_Y + 70), True, "midtop")
        maintenant = pygame.time.get_ticks()
        bas = ACCUEIL_Y + 135 + HAUTEUR_ACCUEIL_TETE
        for numero, cle in enumerate(("jack", "robot", "mechant")):
            tete = al.tete_a_hauteur(self.tetes[cle][0], HAUTEUR_ACCUEIL_TETE)
            # chacun respire à son rythme
            souffle = int(math.sin(maintenant / 350 + numero * 2) * 3)
            x = MILIEU + (numero - 1) * 260
            self.ecran.blit(tete, (x - tete.get_width() // 2, bas - tete.get_height() + souffle))
        self.dessiner_boutons()

    def dessiner_choix_mode(self):
        theme.ecrire(self.ecran, "Choisis un mode", 42, theme.TEXTE, (MILIEU, 56), True, "midtop")
        souris = pygame.mouse.get_pos()
        for zone, texte, action, principal in self.boutons_mode():
            if texte is not None:
                continue
            # Une carte de mode : les deux personnages et le nom du mode
            self.ecran.blit(theme.carte(zone.w, zone.h), zone)
            persos = PERSOS_CARTE[action]
            self.dessiner_duo(zone, persos[0], persos[1], 120, zone.y + 190, 0.25)
            theme.ecrire(self.ecran, MODES[action]["titre"], 28, theme.TEXTE, (zone.centerx, zone.y + 232), True, "midtop")
            theme.ecrire(self.ecran, MODES[action]["sous_titre"], 18, theme.TEXTE_DISCRET,
                         (zone.centerx, zone.y + 276), False, "midtop")
            if zone.collidepoint(souris) and self.ecran_courant == "mode":
                pygame.draw.rect(self.ecran, theme.OR, zone.inflate(8, 8), 3, border_radius=8)
        self.dessiner_boutons(self.boutons_mode())

    def dessiner_fenetre_adversaire(self):
        # La fenêtre qui s'ouvre quand on choisit Humain contre IA : contre qui veux-tu jouer ?
        # Le reste de l'écran est assombri, comme derrière une fenêtre de dialogue.
        voile = pygame.Surface((theme.LARGEUR, theme.HAUTEUR), pygame.SRCALPHA)
        voile.fill((0, 0, 0, 165))
        self.ecran.blit(voile, (0, 0))
        self.ecran.blit(theme.panneau(FENETRE_ADVERSAIRE.w, FENETRE_ADVERSAIRE.h), FENETRE_ADVERSAIRE)
        theme.ecrire(self.ecran, "Contre qui veux-tu jouer ?", 30, theme.TEXTE,
                     (MILIEU, FENETRE_ADVERSAIRE.y + 34), True, "midtop")
        souris = pygame.mouse.get_pos()
        for zone, cle in ((CARTE_SMART, "smart"), (CARTE_GANON, "ganon")):
            adv = ADVERSAIRES[cle]
            self.ecran.blit(theme.carte(zone.w, zone.h), zone)
            tete = al.tete_a_hauteur(self.tetes[adv["perso"]][0], 120)
            self.ecran.blit(tete, (zone.centerx - tete.get_width() // 2, zone.y + 24 + 120 - tete.get_height()))
            theme.ecrire(self.ecran, adv["nom"], 26, theme.TEXTE, (zone.centerx, zone.y + 164), True, "midtop")
            theme.ecrire(self.ecran, adv["texte"], 15, theme.TEXTE_DISCRET, (zone.centerx, zone.y + 208), False, "midtop")
            if zone.collidepoint(souris):
                pygame.draw.rect(self.ecran, theme.OR, zone.inflate(8, 8), 3, border_radius=8)
        self.dessiner_boutons()

    def dessiner_partie(self):
        # L'arrière du plateau est sombre : on le voit à travers les trous.
        pygame.draw.rect(self.ecran, theme.ARRIERE_PLATEAU, (PLATEAU_X, PLATEAU_Y, LARGEUR_GRILLE, HAUTEUR_GRILLE))

        # Pions déjà posés
        for row in range(ROWS):
            for col in range(COLS):
                piece = self.plateau.board[row][col]
                # Le pion qui tombe est déjà dans le plateau : on le cache jusqu'à son arrivée.
                cache = self.etat == "chute" and row == self.chute_row and col == self.chute_col
                if piece != 0 and not cache:
                    self.dessiner_piece(piece, self.centre_x(col), self.centre_y(row))

        # Pion en train de tomber : il passe derrière la face avant, on ne le voit que par les trous
        if self.etat == "chute":
            self.dessiner_piece(self.joueur, self.centre_x(self.chute_col), self.chute_y)

        # La face avant du plateau (avec ses trous) passe devant les pions
        self.ecran.blit(self.face_avant, (CADRE_X, CADRE_Y))

        # Pion qui suit la souris au-dessus du plateau (il reste sur la première ou la dernière colonne
        # si la souris sort du plateau)
        if self.etat == "jeu" and not self.tour_de_l_ia():
            col = self.colonne_proche(pygame.mouse.get_pos()[0])
            self.dessiner_piece(self.joueur, self.centre_x(col), PION_Y)

        self.dessiner_barre_gagnante()
        self.dessiner_panneau_droit()

    def dessiner_piece(self, joueur, x, y):
        image = self.pieces[self.perso(joueur)]
        self.ecran.blit(image, (x - PIECE_D // 2, y - PIECE_D // 2))

    def dessiner_barre_gagnante(self):
        # Une barre dorée qui se trace sur les 4 pions gagnants.
        if len(self.ligne_gagnante) != 4:
            return
        avancement = (pygame.time.get_ticks() - self.temps_fin) / 450
        if avancement > 1:
            avancement = 1
        row1, col1 = self.ligne_gagnante[0]
        row2, col2 = self.ligne_gagnante[3]
        x1 = self.centre_x(col1)
        y1 = self.centre_y(row1)
        x2 = x1 + (self.centre_x(col2) - x1) * avancement
        y2 = y1 + (self.centre_y(row2) - y1) * avancement
        pygame.draw.line(self.ecran, theme.CONTOUR, (x1, y1), (x2, y2), 20)
        pygame.draw.circle(self.ecran, theme.CONTOUR, (x1, y1), 10)
        pygame.draw.circle(self.ecran, theme.CONTOUR, (x2, y2), 10)
        pygame.draw.line(self.ecran, theme.OR, (x1, y1), (x2, y2), 12)
        pygame.draw.circle(self.ecran, theme.OR, (x1, y1), 6)
        pygame.draw.circle(self.ecran, theme.OR, (x2, y2), 6)

    # ---------- Le panneau de droite ----------
    def dessiner_tetes_panneau(self, zone, mode):
        # Les deux têtes face à face avec « VS ». Celui qui a la main est allumé et se lève un peu,
        # l'autre est grisé. À la fin : le gagnant est content et saute, le perdant est triste et grisé.
        maintenant = pygame.time.get_ticks()
        self.ecran.blit(theme.carte(zone.w, zone.h), zone)
        bas = zone.bottom - 50
        for joueur in (1, 2):
            cle = mode["persos"][joueur]
            pose = 0
            allume = False
            decalage = 0
            decalage_x = 0
            if self.etat == "fin" and self.gagnant != 0:
                if joueur == self.gagnant:
                    pose = 1
                    allume = True
                    decalage = -8 - int(abs(math.sin(maintenant / 170)) * 16)
                else:
                    pose = 2
                    decalage_x = int(math.sin(maintenant / 450) * 4)
            elif self.etat != "fin" and joueur == self.joueur:
                allume = True
                decalage = -8 + int(math.sin(maintenant / 280) * 2)
            if allume:
                image = self.tetes_panneau[cle][pose]
            else:
                image = self.tetes_grises[cle][pose]
            centre_x = zone.x + int(zone.w * (0.24 if joueur == 1 else 0.76))
            if allume:
                # un petit halo clair derrière la tête allumée
                halo = pygame.Rect(0, 0, image.get_width() + 14, image.get_height() + 14)
                halo.midbottom = (centre_x, bas + 6 + decalage)
                pygame.draw.rect(self.ecran, theme.HALO, halo, border_radius=10)
            self.ecran.blit(image, (centre_x - image.get_width() // 2 + decalage_x, bas - image.get_height() + decalage))
            if allume:
                couleur = theme.TEXTE
            else:
                couleur = theme.TEXTE_DISCRET
            theme.ecrire(self.ecran, mode["noms"][joueur], 20, couleur, (centre_x, zone.bottom - 28), True, "center")
        self.ecrire_vs(zone.centerx, bas - HAUTEUR_TETE // 2)

    def infos_derniere_ia(self):
        # Les 4 valeurs de la carte « Infos de l'IA » : celles du dernier coup joué par une IA.
        for i in range(len(self.historique) - 1, -1, -1):
            joueur, colonne, noeuds, temps, valeur = self.historique[i]
            if noeuds is not None:
                jeu = self.jeu_du_joueur(joueur)
                return [self.nom_heuristique(jeu), str(jeu.profondeur), formater_nombre(noeuds), formater_temps(temps)]
        return ["-", "-", "-", "-"]

    def nom_heuristique(self, jeu):
        # « 1 (cours) » pour l'heuristique du cours, « 2 » pour l'autre.
        if jeu.heuristique == 1:
            return "1 (cours)"
        return "2"

    def dessiner_panneau_droit(self):
        mode = MODES[self.mode]
        self.ecran.blit(theme.panneau(PANNEAU_CADRE.w, PANNEAU_CADRE.h), PANNEAU_CADRE)

        # En haut : les têtes face à face
        self.dessiner_tetes_panneau(CARTE_TETES, mode)

        # La plaque de parchemin : à qui le tour, ou le résultat de la partie
        self.ecran.blit(theme.plaque(PLAQUE_TOUR.w, PLAQUE_TOUR.h), PLAQUE_TOUR)
        if self.etat == "fin":
            if self.gagnant == 0:
                message = "Match nul !"
            else:
                message = mode["victoire"][self.gagnant]
        else:
            message = mode["tour"][self.joueur]
        theme.ecrire(self.ecran, message, 20, (60, 34, 18), (PLAQUE_TOUR.centerx, PLAQUE_TOUR.centery - 1), True, "center")

        # Les cartes d'infos : la partie (coups, colonne) puis le dernier coup de l'IA
        theme.dessiner_carte_info(self.ecran, CARTE_COUPS, "Coups joués", str(self.nombre_de_coups()))
        if self.derniere_colonne == 0:
            colonne = "-"
        else:
            colonne = "Col. " + str(self.derniere_colonne)
        theme.dessiner_carte_info(self.ecran, CARTE_DERNIER, "Dernier coup", colonne)

        self.ecran.blit(theme.carte(CARTE_IA.w, CARTE_IA.h), CARTE_IA)
        theme.ecrire(self.ecran, "Infos de l'IA", 18, theme.OR, (CARTE_IA.x + 16, CARTE_IA.y + 12), True)
        valeurs = self.infos_derniere_ia()
        for i in range(len(INFOS_IA)):
            y = CARTE_IA.y + 42 + i * 24
            theme.ecrire(self.ecran, INFOS_IA[i], 16, theme.TEXTE_DISCRET, (CARTE_IA.x + 16, y))
            theme.ecrire(self.ecran, valeurs[i], 16, theme.TEXTE, (CARTE_IA.right - 16, y), True, "topright")

        self.dessiner_boutons()
        # À la fin de la partie, le bouton « Lab » prend cette place : on n'écrit plus le message.
        if self.mode == "humain_ia" and self.etat != "fin":
            theme.ecrire(self.ecran, "Clique sur une colonne", 14, theme.TEXTE_DISCRET,
                         (PX + PL // 2, 668), False, "midtop")

    # ---------- Laboratoire : comparer les IA ----------
    def faire_une_mesure(self):
        # Fait la prochaine mesure de la liste (voir comparaison.py) : une recherche ou une partie.
        tache = self.labo_taches.pop(0)
        if tache[0] == "recherche":
            self.labo_recherche[tache[1]] = comparaison.mesurer_recherche(tache[1])
        else:
            self.labo_parties[(tache[1], tache[2])] = comparaison.jouer_partie_ia(tache[1], tache[2])

    def ecrire_cellules(self, y, textes, centres, couleur=None, gras=False):
        # Écrit une ligne de tableau : un texte centré sur chaque colonne.
        if couleur is None:
            couleur = theme.TEXTE
        for i in range(len(textes)):
            theme.ecrire(self.ecran, textes[i], 15, couleur, (centres[i], y), gras, "midtop")

    def dessiner_labo(self):
        theme.ecrire(self.ecran, "Comparer les IA", 36, theme.TEXTE, (MILIEU, 16), True, "midtop")
        fait = self.labo_total - len(self.labo_taches)
        if len(self.labo_taches) > 0:
            theme.ecrire(self.ecran, "Calcul en cours... " + str(fait) + " / " + str(self.labo_total), 16, theme.OR,
                         (1020, 28), True, "topright")

        # Tableau 1 : le coût de la recherche, depuis la même position (milieu de partie)
        self.ecran.blit(theme.carte(CARTE_LABO_1.w, CARTE_LABO_1.h), CARTE_LABO_1)
        x, y = CARTE_LABO_1.x, CARTE_LABO_1.y
        theme.ecrire(self.ecran, "Coût de la recherche pour choisir un coup (même position, milieu de partie)", 17, theme.OR,
                     (x + 20, y + 12), True)
        centres = [110, 245, 345, 485, 585, 725, 825, 950]
        theme.ecrire(self.ecran, "Minimax simple", 15, theme.TEXTE_DISCRET, (295, y + 48), True, "midtop")
        theme.ecrire(self.ecran, "Alpha-bêta, h1 (Smart Jack)", 15, theme.TEXTE_DISCRET, (535, y + 48), True, "midtop")
        theme.ecrire(self.ecran, "Alpha-bêta, h2 (Ganon Jack)", 15, theme.TEXTE_DISCRET, (775, y + 48), True, "midtop")
        self.ecrire_cellules(y + 72, ["Profondeur", "Noeuds", "Temps", "Noeuds", "Temps", "Noeuds", "Temps", "Noeuds évités"],
                             centres, theme.TEXTE_DISCRET)
        for i in range(len(comparaison.PROFONDEURS)):
            profondeur = comparaison.PROFONDEURS[i]
            ligne_y = y + 104 + i * 28
            if profondeur in self.labo_recherche:
                simple, h1, h2 = self.labo_recherche[profondeur]
                evites_1 = 100 - 100 * h1[0] // simple[0]
                evites_2 = 100 - 100 * h2[0] // simple[0]
                textes = [str(profondeur), formater_nombre(simple[0]), formater_temps(simple[1]),
                          formater_nombre(h1[0]), formater_temps(h1[1]), formater_nombre(h2[0]), formater_temps(h2[1]),
                          str(evites_1) + " % / " + str(evites_2) + " %"]
            else:
                textes = [str(profondeur), "...", "...", "...", "...", "...", "...", "..."]
            self.ecrire_cellules(ligne_y, textes, centres)

        # Tableau 2 : des parties complètes IA contre IA, même profondeur des deux côtés
        self.ecran.blit(theme.carte(CARTE_LABO_2.w, CARTE_LABO_2.h), CARTE_LABO_2)
        x, y = CARTE_LABO_2.x, CARTE_LABO_2.y
        theme.ecrire(self.ecran, "Parties h1 contre h2 (même profondeur des deux côtés)", 17, theme.OR, (x + 20, y + 12), True)
        centres = [110, 300, 400, 520, 720, 820, 940]
        theme.ecrire(self.ecran, "Quand h1 commence", 15, theme.TEXTE_DISCRET, (400, y + 44), True, "midtop")
        theme.ecrire(self.ecran, "Quand h2 commence", 15, theme.TEXTE_DISCRET, (820, y + 44), True, "midtop")
        self.ecrire_cellules(y + 68, ["Profondeur", "Gagnant", "Coups", "Temps", "Gagnant", "Coups", "Temps"],
                             centres, theme.TEXTE_DISCRET)
        for i in range(len(comparaison.PROFONDEURS)):
            profondeur = comparaison.PROFONDEURS[i]
            ligne_y = y + 92 + i * 26
            textes = [str(profondeur)]
            for premier in [1, 2]:
                if (profondeur, premier) in self.labo_parties:
                    gagnant, coups, duree = self.labo_parties[(profondeur, premier)]
                    if gagnant == 0:
                        nom = "Nul"
                    else:
                        nom = "h" + str(gagnant)
                    textes = textes + [nom, str(coups), formater_temps(duree)]
                else:
                    textes = textes + ["...", "...", "..."]
            self.ecrire_cellules(ligne_y, textes, centres)

        theme.ecrire(self.ecran, "h1 = heuristique du cours (X - O), h2 = lignes pondérées par le nombre de pions. "
                     "Mêmes profondeur et algorithme des deux côtés : seule l'heuristique change.",
                     14, theme.TEXTE_DISCRET, (MILIEU, 634), False, "midtop")
        self.dessiner_boutons()

    # ---------- Détails de la partie ----------
    def dessiner_detail(self):
        mode = MODES[self.mode]
        theme.ecrire(self.ecran, "Détails de la partie", 36, theme.TEXTE, (MILIEU, 16), True, "midtop")
        # Une carte par joueur : ses chiffres, d'après l'historique des coups
        for joueur, zone in ((1, CARTE_JOUEUR_1), (2, CARTE_JOUEUR_2)):
            self.ecran.blit(theme.carte(zone.w, zone.h), zone)
            jeu = self.jeu_du_joueur(joueur)
            coups = 0
            noeuds = 0
            temps_total = 0.0
            temps_max = 0.0
            for ligne in self.historique:
                if ligne[0] == joueur:
                    coups += 1
                    if ligne[2] is not None:
                        noeuds += ligne[2]
                        temps_total += ligne[3]
                        temps_max = max(temps_max, ligne[3])
            nom = mode["noms"][joueur]
            if jeu is None:
                lignes = [("Type", "Humain"), ("Coups joués", str(coups))]
            else:
                if coups > 0:
                    moyenne = noeuds // coups
                else:
                    moyenne = 0
                lignes = [("Type", "IA, Minimax alpha-bêta"), ("Heuristique", self.nom_heuristique(jeu)),
                          ("Profondeur", str(jeu.profondeur)), ("Coups joués", str(coups)),
                          ("Noeuds explorés (total)", formater_nombre(noeuds)),
                          ("Noeuds par coup (moyenne)", formater_nombre(moyenne)),
                          ("Temps de calcul (total)", formater_temps(temps_total)),
                          ("Temps du coup le plus long", formater_temps(temps_max))]
            couleur_nom = theme.OR
            if self.gagnant == joueur:
                nom = nom + "  (gagnant)"
            theme.ecrire(self.ecran, nom, 20, couleur_nom, (zone.x + 16, zone.y + 12), True)
            for i in range(len(lignes)):
                y = zone.y + 44 + i * 20
                theme.ecrire(self.ecran, lignes[i][0], 15, theme.TEXTE_DISCRET, (zone.x + 16, y))
                theme.ecrire(self.ecran, lignes[i][1], 15, theme.TEXTE, (zone.right - 16, y), True, "topright")

        # Le résultat
        self.ecran.blit(theme.carte(CARTE_RESULTAT.w, CARTE_RESULTAT.h), CARTE_RESULTAT)
        if self.gagnant == 0:
            resultat = "Match nul"
        else:
            resultat = mode["noms"][self.gagnant] + " a gagné"
        theme.ecrire(self.ecran, "Résultat", 20, theme.OR, (CARTE_RESULTAT.x + 16, CARTE_RESULTAT.y + 12), True)
        theme.ecrire(self.ecran, "Résultat", 15, theme.TEXTE_DISCRET, (CARTE_RESULTAT.x + 16, CARTE_RESULTAT.y + 46))
        theme.ecrire(self.ecran, resultat, 15, theme.TEXTE, (CARTE_RESULTAT.right - 16, CARTE_RESULTAT.y + 46), True, "topright")
        theme.ecrire(self.ecran, "Coups joués", 15, theme.TEXTE_DISCRET, (CARTE_RESULTAT.x + 16, CARTE_RESULTAT.y + 70))
        theme.ecrire(self.ecran, str(len(self.historique)), 15, theme.TEXTE,
                     (CARTE_RESULTAT.right - 16, CARTE_RESULTAT.y + 70), True, "topright")

        # La liste des coups, dans l'ordre (la molette fait défiler)
        zone = CARTE_COUPS_DETAIL
        self.ecran.blit(theme.carte(zone.w, zone.h), zone)
        theme.ecrire(self.ecran, "Les coups, un par un", 20, theme.OR, (zone.x + 16, zone.y + 12), True)
        centres = [zone.x + 40, zone.x + 150, zone.x + 250, zone.x + 350, zone.x + 440, zone.x + 530]
        self.ecrire_cellules(zone.y + 48, ["N°", "Joueur", "Colonne", "Noeuds", "Temps", "Valeur"], centres, theme.TEXTE_DISCRET)
        fin = min(len(self.historique), self.decalage_detail + LIGNES_VISIBLES)
        for i in range(self.decalage_detail, fin):
            joueur, colonne, noeuds, temps, valeur = self.historique[i]
            if noeuds is None:
                textes = [str(i + 1), mode["noms"][joueur], str(colonne), "-", "-", "-"]
            else:
                if valeur >= 100000:
                    texte_valeur = "gagne"
                elif valeur <= -100000:
                    texte_valeur = "perd"
                else:
                    texte_valeur = str(valeur)
                textes = [str(i + 1), mode["noms"][joueur], str(colonne), formater_nombre(noeuds),
                          formater_temps(temps), texte_valeur]
            self.ecrire_cellules(zone.y + 78 + (i - self.decalage_detail) * 23, textes, centres)
        theme.ecrire(self.ecran, "Valeur = la note du meilleur coup pour l'IA qui joue (grande = bon pour elle).",
                     13, theme.TEXTE_DISCRET, (zone.x + 16, zone.bottom - 30))
        if len(self.historique) > LIGNES_VISIBLES:
            theme.ecrire(self.ecran, "Molette : faire défiler", 14, theme.TEXTE_DISCRET,
                         (zone.right - 16, zone.y + 16), False, "topright")
        self.dessiner_boutons()

    # ---------- Boucle principale ----------
    def gerer_clic(self, position):
        for zone, texte, action, principal in self.boutons():
            if zone.collidepoint(position):
                self.executer(action)
                return
        if self.ecran_courant == "jeu" and self.etat == "jeu" and position[0] < PANNEAU_CADRE.x:
            # Un clic à gauche du panneau lâche le pion dans la colonne affichée
            self.clic_sur_colonne(self.colonne_proche(position[0]))

    def run(self):
        while self.en_cours:
            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    self.en_cours = False
                elif evenement.type == pygame.KEYDOWN and evenement.key == pygame.K_ESCAPE:
                    self.en_cours = False
                elif evenement.type == pygame.MOUSEBUTTONDOWN and evenement.button == 1:
                    self.gerer_clic(evenement.pos)
                elif evenement.type == pygame.MOUSEWHEEL and self.ecran_courant == "detail":
                    # La molette fait défiler la liste des coups
                    maximum = max(0, len(self.historique) - LIGNES_VISIBLES)
                    self.decalage_detail = min(maximum, max(0, self.decalage_detail - evenement.y))
            if self.ecran_courant == "jeu" and self.etat == "chute":
                self.avancer_chute()
            self.dessiner()
            # L'IA réfléchit après l'affichage, pour que le pion de l'humain soit déjà visible.
            if self.ecran_courant == "jeu" and self.tour_de_l_ia() and self.ia_peut_jouer():
                self.faire_jouer_ia()
            # Laboratoire : une mesure par image, après l'affichage (on voit « Calcul en cours »)
            if self.ecran_courant == "labo" and len(self.labo_taches) > 0:
                self.faire_une_mesure()
            self.horloge.tick(60)
        pygame.quit()
