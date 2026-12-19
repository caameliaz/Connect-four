import ctypes
import math
import pygame

import assets_loader as al
import theme
from connect_four import ConnectFourBoard, ROWS, COLS
from play import Play
import comparaison

PROFONDEUR_IA = 4
VITESSES = [("lent", "Lent", 1500), ("normal", "Normal", 700), ("rapide", "Rapide", 150)]

CASE = 90
CADRE = 16
LARGEUR_GRILLE = COLS * CASE
HAUTEUR_GRILLE = ROWS * CASE
CADRE_X = 28
CADRE_Y = 112
PLATEAU_X = CADRE_X + CADRE
PLATEAU_Y = CADRE_Y + CADRE
PION_Y = 64
TROU_R = 41
PIECE_D = 78
HAUTEUR_TETE = 104

PANNEAU_CADRE = pygame.Rect(704, 16, 332, 698)
PX = 720
PL = 300
CARTE_TETES = pygame.Rect(PX, 44, PL, 226)
PLAQUE_TOUR = pygame.Rect(PX, 282, PL, 60)
CARTE_COUPS = pygame.Rect(PX, 354, 144, 84)
CARTE_DERNIER = pygame.Rect(PX + 156, 354, 144, 84)
CARTE_IA = pygame.Rect(PX, 450, PL, 150)
BOUTON_REJOUER = pygame.Rect(PX, 612, 144, 46)
BOUTON_MENU = pygame.Rect(PX + 156, 612, 144, 46)
BOUTON_DETAIL = pygame.Rect(PX + 32, 664, 236, 32)
BOUTONS_VITESSE = [pygame.Rect(PX + 32 + i * 78, 664, 72, 32) for i in range(3)]

INFOS_IA = ["Heuristique", "Profondeur", "Noeuds explorés", "Temps de calcul"]

MILIEU = theme.LARGEUR // 2
ACCUEIL_Y = 138
HAUTEUR_ACCUEIL_TETE = 150
BOUTON_JOUER = pygame.Rect(MILIEU - 410, ACCUEIL_Y + 324, 400, 58)
BOUTON_QUITTER = pygame.Rect(MILIEU + 10, ACCUEIL_Y + 324, 400, 58)
BOUTON_COMPARER = pygame.Rect(MILIEU - 200, ACCUEIL_Y + 398, 400, 58)
MODE_CARTE_1 = pygame.Rect(MILIEU - 400, 140, 380, 340)
MODE_CARTE_2 = pygame.Rect(MILIEU + 20, 140, 380, 340)
BOUTON_RETOUR = pygame.Rect(MILIEU - 130, 520, 260, 46)

FENETRE_ADVERSAIRE = pygame.Rect(MILIEU - 500, 110, 1000, 480)
CARTE_SMART = pygame.Rect(MILIEU - 470, 200, 300, 270)
CARTE_GANON = pygame.Rect(MILIEU - 150, 200, 300, 270)
CARTE_SUPER = pygame.Rect(MILIEU + 170, 200, 300, 270)
BOUTON_ANNULER = pygame.Rect(MILIEU - 110, 506, 220, 46)

FENETRE_IA = pygame.Rect(MILIEU - 300, 170, 600, 360)
BOUTONS_IA = {}
for joueur in (1, 2):
    for numero in (1, 2, 3):
        BOUTONS_IA[(joueur, numero)] = pygame.Rect(MILIEU - 90 + (numero - 1) * 110, 164 + joueur * 82, 96, 46)
BOUTON_COMMENCER = pygame.Rect(MILIEU - 230, 446, 220, 46)
BOUTON_ANNULER_IA = pygame.Rect(MILIEU + 10, 446, 220, 46)

ADVERSAIRES = {
    "smart": {"perso": "robot", "nom": "Smart Jack", "heuristique": 1,
              "texte": "Compte les lignes encore possibles"},
    "ganon": {"perso": "mechant", "nom": "Ganon Jack", "heuristique": 2,
             "texte": "Préfère les lignes presque complètes"},
    "super": {"perso": "mechant", "nom": "Super Ganon", "heuristique": 3,
             "texte": "Repère aussi les menaces jouables"},
}

PERSOS_CARTE = {"humain_ia": ("jack", "robot"), "ia_ia": ("robot", "mechant")}

CARTE_LABO_1 = pygame.Rect(40, 74, 980, 292)
CARTE_LABO_2 = pygame.Rect(40, 378, 980, 244)
BOUTON_RETOUR_LABO = pygame.Rect(MILIEU - 130, 664, 260, 46)
CARTE_JOUEUR_1 = pygame.Rect(40, 80, 380, 216)
CARTE_JOUEUR_2 = pygame.Rect(40, 306, 380, 216)
CARTE_RESULTAT = pygame.Rect(40, 532, 380, 108)
CARTE_COUPS_DETAIL = pygame.Rect(440, 80, 580, 560)
BOUTON_RETOUR_PARTIE = pygame.Rect(40, 652, 380, 46)
LIGNES_VISIBLES = 19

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
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass


def creer_face_avant():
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
    return "{:,}".format(n).replace(",", " ")


def formater_temps(secondes):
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

        self.tetes = {}
        self.tetes_panneau = {}
        self.tetes_grises = {}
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
        self.ecran_courant = "accueil"
        self.mode = "humain_ia"
        self.labo_taches = []
        for profondeur in comparaison.PROFONDEURS:
            self.labo_taches.append(("recherche", profondeur))
        for profondeur in comparaison.PROFONDEURS:
            for a, b in comparaison.PAIRES:
                self.labo_taches.append(("partie", profondeur, a, b))
                self.labo_taches.append(("partie", profondeur, b, a))
        self.labo_total = len(self.labo_taches)
        self.labo_recherche = {}
        self.labo_parties = {}
        self.decalage_detail = 0
        self.vitesse = "normal"
        self.adversaire = "smart"
        self.choix_ia = {1: 1, 2: 2}
        self.appliquer_adversaire()
        self.nouvelle_partie()

    def nouvelle_partie(self):
        self.plateau = ConnectFourBoard()
        self.partie = Play(self.plateau, PROFONDEUR_IA, ADVERSAIRES[self.adversaire]["heuristique"], 2)
        self.ias = {1: Play(self.plateau, PROFONDEUR_IA, self.choix_ia[1], 1),
                    2: Play(self.plateau, PROFONDEUR_IA, self.choix_ia[2], 2)}
        self.temps_dernier_coup = pygame.time.get_ticks()
        self.historique = []
        self.decalage_detail = 0
        self.joueur = 1
        self.etat = "jeu"
        self.gagnant = 0
        self.ligne_gagnante = []
        self.temps_fin = 0
        self.derniere_colonne = 0
        self.chute_row = 0
        self.chute_col = 0
        self.chute_y = 0
        self.chute_vitesse = 0

    def centre_x(self, col):
        return PLATEAU_X + col * CASE + CASE // 2

    def centre_y(self, row):
        return PLATEAU_Y + row * CASE + CASE // 2

    def colonne_proche(self, x):
        col = (x - PLATEAU_X) // CASE
        if col < 0:
            col = 0
        if col > COLS - 1:
            col = COLS - 1
        return col

    def appliquer_adversaire(self):
        adv = ADVERSAIRES[self.adversaire]
        mode = MODES["humain_ia"]
        mode["persos"][2] = adv["perso"]
        mode["noms"][2] = adv["nom"]
        mode["tour"][2] = "Tour de " + adv["nom"]
        mode["victoire"][2] = adv["nom"] + " a gagné !"

    def perso(self, joueur):
        return MODES[self.mode]["persos"][joueur]

    def lancer_chute(self, coup):
        self.chute_row = coup[0]
        self.chute_col = coup[1]
        self.chute_y = PION_Y
        self.chute_vitesse = 0
        self.etat = "chute"

    def clic_sur_colonne(self, col):
        if self.mode == "humain_ia" and self.joueur == 1:
            coup = self.partie.humanTurn(col)
            if coup is not None:
                self.historique.append([1, coup[1] + 1, None, None, None])
                self.lancer_chute(coup)

    def tour_de_l_ia(self):
        if self.etat != "jeu":
            return False
        return self.mode == "ia_ia" or self.joueur == 2

    def ia_peut_jouer(self):
        if self.mode == "ia_ia":
            return pygame.time.get_ticks() - self.temps_dernier_coup >= self.pause_ms()
        return True

    def jeu_du_joueur(self, joueur):
        if self.mode == "ia_ia":
            return self.ias[joueur]
        if joueur == 2:
            return self.partie
        return None

    def pause_ms(self):
        for cle, texte, pause in VITESSES:
            if cle == self.vitesse:
                return pause
        return 700

    def faire_jouer_ia(self):
        jeu = self.jeu_du_joueur(self.joueur)
        coup = jeu.computerTurn()
        if coup is not None:
            self.historique.append([self.joueur, coup[1] + 1, jeu.noeuds, jeu.temps, jeu.valeur])
            self.lancer_chute(coup)

    def avancer_chute(self):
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
            self.joueur = 3 - self.joueur
            self.etat = "jeu"

    def nombre_de_coups(self):
        total = 0
        for row in range(ROWS):
            for col in range(COLS):
                if self.plateau.board[row][col] != 0:
                    total += 1
        return total

    def boutons(self):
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
                    (CARTE_SUPER, None, "super", False), (BOUTON_ANNULER, "Annuler", "annuler", False)]
        if self.ecran_courant == "choix_ia":
            liste = []
            for (joueur, numero), zone in BOUTONS_IA.items():
                action = "h_" + str(joueur) + "_" + str(numero)
                liste.append((zone, "h" + str(numero), action, self.choix_ia[joueur] == numero))
            liste.append((BOUTON_COMMENCER, "Commencer", "commencer", True))
            liste.append((BOUTON_ANNULER_IA, "Annuler", "annuler", False))
            return liste
        liste = [(BOUTON_REJOUER, "Rejouer", "rejouer", True), (BOUTON_MENU, "Menu", "menu", False)]
        if self.etat == "fin":
            liste.append((BOUTON_DETAIL, "Lab : détails de la partie", "detail", False))
        elif self.mode == "ia_ia":
            for i in range(len(VITESSES)):
                cle, texte, pause = VITESSES[i]
                liste.append((BOUTONS_VITESSE[i], texte, "vitesse_" + cle, cle == self.vitesse))
        return liste

    def boutons_mode(self):
        return [(MODE_CARTE_1, None, "humain_ia", False), (MODE_CARTE_2, None, "ia_ia", False),
                (BOUTON_RETOUR, "Retour", "retour", False)]

    def executer(self, action):
        if action == "jouer":
            self.ecran_courant = "mode"
        elif action == "quitter":
            self.en_cours = False
        elif action == "humain_ia":
            self.ecran_courant = "adversaire"
        elif action in ADVERSAIRES:
            self.adversaire = action
            self.appliquer_adversaire()
            self.mode = "humain_ia"
            self.nouvelle_partie()
            self.ecran_courant = "jeu"
        elif action == "annuler":
            self.ecran_courant = "mode"
        elif action == "ia_ia":
            self.ecran_courant = "choix_ia"
        elif action.startswith("h_"):
            joueur, numero = action.split("_")[1:]
            self.choix_ia[int(joueur)] = int(numero)
        elif action == "commencer":
            self.mode = "ia_ia"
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

    def dessiner_duo(self, zone, cle_gauche, cle_droite, hauteur, bas, ecart):
        for cle, position in ((cle_gauche, ecart), (cle_droite, 1 - ecart)):
            tete = al.tete_a_hauteur(self.tetes[cle][0], hauteur)
            self.ecran.blit(tete, (zone.x + int(zone.w * position) - tete.get_width() // 2, bas - tete.get_height()))
        self.ecrire_vs(zone.centerx, bas - hauteur // 2)

    def ecrire_vs(self, x, y):
        theme.ecrire(self.ecran, "VS", 34, theme.CONTOUR, (x + 2, y + 2), True, "center")
        theme.ecrire(self.ecran, "VS", 34, theme.OR, (x, y), True, "center")

    def dessiner(self):
        self.ecran.fill(theme.FOND)
        if self.ecran_courant == "accueil":
            self.dessiner_accueil()
        elif self.ecran_courant == "mode":
            self.dessiner_choix_mode()
        elif self.ecran_courant == "adversaire":
            self.dessiner_choix_mode()
            self.dessiner_fenetre_adversaire()
        elif self.ecran_courant == "choix_ia":
            self.dessiner_choix_mode()
            self.dessiner_fenetre_ia()
        elif self.ecran_courant == "labo":
            self.dessiner_labo()
        elif self.ecran_courant == "detail":
            self.dessiner_detail()
        else:
            self.dessiner_partie()
        pygame.display.flip()

    def dessiner_accueil(self):
        theme.ecrire(self.ecran, "Connect Four", 54, theme.TEXTE, (MILIEU, ACCUEIL_Y), True, "midtop")
        theme.ecrire(self.ecran, "Minimax avec élagage alpha-bêta", 20, theme.OR, (MILIEU, ACCUEIL_Y + 70), True, "midtop")
        maintenant = pygame.time.get_ticks()
        bas = ACCUEIL_Y + 135 + HAUTEUR_ACCUEIL_TETE
        for numero, cle in enumerate(("jack", "robot", "mechant")):
            tete = al.tete_a_hauteur(self.tetes[cle][0], HAUTEUR_ACCUEIL_TETE)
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
        voile = pygame.Surface((theme.LARGEUR, theme.HAUTEUR), pygame.SRCALPHA)
        voile.fill((0, 0, 0, 165))
        self.ecran.blit(voile, (0, 0))
        self.ecran.blit(theme.panneau(FENETRE_ADVERSAIRE.w, FENETRE_ADVERSAIRE.h), FENETRE_ADVERSAIRE)
        theme.ecrire(self.ecran, "Contre qui veux-tu jouer ?", 30, theme.TEXTE,
                     (MILIEU, FENETRE_ADVERSAIRE.y + 34), True, "midtop")
        souris = pygame.mouse.get_pos()
        for zone, cle in ((CARTE_SMART, "smart"), (CARTE_GANON, "ganon"), (CARTE_SUPER, "super")):
            adv = ADVERSAIRES[cle]
            self.ecran.blit(theme.carte(zone.w, zone.h), zone)
            tete = al.tete_a_hauteur(self.tetes[adv["perso"]][0], 120)
            self.ecran.blit(tete, (zone.centerx - tete.get_width() // 2, zone.y + 24 + 120 - tete.get_height()))
            theme.ecrire(self.ecran, adv["nom"], 26, theme.TEXTE, (zone.centerx, zone.y + 164), True, "midtop")
            theme.ecrire(self.ecran, adv["texte"], 15, theme.TEXTE_DISCRET, (zone.centerx, zone.y + 208), False, "midtop")
            if zone.collidepoint(souris):
                pygame.draw.rect(self.ecran, theme.OR, zone.inflate(8, 8), 3, border_radius=8)
        self.dessiner_boutons()

    def dessiner_fenetre_ia(self):
        voile = pygame.Surface((theme.LARGEUR, theme.HAUTEUR), pygame.SRCALPHA)
        voile.fill((0, 0, 0, 165))
        self.ecran.blit(voile, (0, 0))
        self.ecran.blit(theme.panneau(FENETRE_IA.w, FENETRE_IA.h), FENETRE_IA)
        theme.ecrire(self.ecran, "Quelle heuristique pour chaque IA ?", 30, theme.TEXTE,
                     (MILIEU, FENETRE_IA.y + 34), True, "midtop")
        for joueur in (1, 2):
            theme.ecrire(self.ecran, "IA " + str(joueur), 26, theme.OR,
                         (MILIEU - 170, BOUTONS_IA[(joueur, 1)].centery), True, "center")
        theme.ecrire(self.ecran, "h1 : cours   h2 : lignes pondérées   h3 : menaces jouables", 15, theme.TEXTE_DISCRET,
                     (MILIEU, 408), False, "midtop")
        self.dessiner_boutons()

    def dessiner_partie(self):
        pygame.draw.rect(self.ecran, theme.ARRIERE_PLATEAU, (PLATEAU_X, PLATEAU_Y, LARGEUR_GRILLE, HAUTEUR_GRILLE))

        for row in range(ROWS):
            for col in range(COLS):
                piece = self.plateau.board[row][col]
                cache = self.etat == "chute" and row == self.chute_row and col == self.chute_col
                if piece != 0 and not cache:
                    self.dessiner_piece(piece, self.centre_x(col), self.centre_y(row))

        if self.etat == "chute":
            self.dessiner_piece(self.joueur, self.centre_x(self.chute_col), self.chute_y)

        self.ecran.blit(self.face_avant, (CADRE_X, CADRE_Y))

        if self.etat == "jeu" and not self.tour_de_l_ia():
            col = self.colonne_proche(pygame.mouse.get_pos()[0])
            self.dessiner_piece(self.joueur, self.centre_x(col), PION_Y)

        self.dessiner_barre_gagnante()
        self.dessiner_panneau_droit()

    def dessiner_piece(self, joueur, x, y):
        image = self.pieces[self.perso(joueur)]
        self.ecran.blit(image, (x - PIECE_D // 2, y - PIECE_D // 2))

    def dessiner_barre_gagnante(self):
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

    def dessiner_tetes_panneau(self, zone, mode):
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
        for i in range(len(self.historique) - 1, -1, -1):
            joueur, colonne, noeuds, temps, valeur = self.historique[i]
            if noeuds is not None:
                jeu = self.jeu_du_joueur(joueur)
                return [self.nom_heuristique(jeu), str(jeu.profondeur), formater_nombre(noeuds), formater_temps(temps)]
        return ["-", "-", "-", "-"]

    def nom_heuristique(self, jeu):
        if jeu.heuristique == 1:
            return "1 (cours)"
        return str(jeu.heuristique)

    def dessiner_panneau_droit(self):
        mode = MODES[self.mode]
        self.ecran.blit(theme.panneau(PANNEAU_CADRE.w, PANNEAU_CADRE.h), PANNEAU_CADRE)

        self.dessiner_tetes_panneau(CARTE_TETES, mode)

        self.ecran.blit(theme.plaque(PLAQUE_TOUR.w, PLAQUE_TOUR.h), PLAQUE_TOUR)
        if self.etat == "fin":
            if self.gagnant == 0:
                message = "Match nul !"
            else:
                message = mode["victoire"][self.gagnant]
        else:
            message = mode["tour"][self.joueur]
        theme.ecrire(self.ecran, message, 20, (60, 34, 18), (PLAQUE_TOUR.centerx, PLAQUE_TOUR.centery - 1), True, "center")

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
        if self.mode == "humain_ia" and self.etat != "fin":
            theme.ecrire(self.ecran, "Clique sur une colonne", 14, theme.TEXTE_DISCRET,
                         (PX + PL // 2, 668), False, "midtop")

    def faire_une_mesure(self):
        tache = self.labo_taches.pop(0)
        if tache[0] == "recherche":
            self.labo_recherche[tache[1]] = comparaison.mesurer_recherche(tache[1])
        else:
            self.labo_parties[(tache[1], tache[2], tache[3])] = comparaison.jouer_partie_ia(tache[1], tache[2], tache[3])

    def ecrire_cellules(self, y, textes, centres, couleur=None, gras=False):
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

        self.ecran.blit(theme.carte(CARTE_LABO_1.w, CARTE_LABO_1.h), CARTE_LABO_1)
        x, y = CARTE_LABO_1.x, CARTE_LABO_1.y
        theme.ecrire(self.ecran, "Coût de la recherche pour choisir un coup (même position, milieu de partie)", 17, theme.OR,
                     (x + 20, y + 12), True)
        centres = [90, 190, 270, 360, 440, 530, 610, 700, 780, 920]
        theme.ecrire(self.ecran, "Minimax simple", 15, theme.TEXTE_DISCRET, (230, y + 48), True, "midtop")
        theme.ecrire(self.ecran, "Alpha-bêta, h1", 15, theme.TEXTE_DISCRET, (400, y + 48), True, "midtop")
        theme.ecrire(self.ecran, "Alpha-bêta, h2", 15, theme.TEXTE_DISCRET, (570, y + 48), True, "midtop")
        theme.ecrire(self.ecran, "Alpha-bêta, h3", 15, theme.TEXTE_DISCRET, (740, y + 48), True, "midtop")
        theme.ecrire(self.ecran, "Noeuds évités", 15, theme.TEXTE_DISCRET, (920, y + 48), True, "midtop")
        self.ecrire_cellules(y + 72, ["Profondeur", "Noeuds", "Temps", "Noeuds", "Temps", "Noeuds", "Temps",
                                      "Noeuds", "Temps", "h1 / h2 / h3"], centres, theme.TEXTE_DISCRET)
        for i in range(len(comparaison.PROFONDEURS)):
            profondeur = comparaison.PROFONDEURS[i]
            ligne_y = y + 104 + i * 28
            textes = [str(profondeur)]
            if profondeur in self.labo_recherche:
                mesures = self.labo_recherche[profondeur]
                evites = []
                for noeuds, temps in mesures:
                    textes = textes + [formater_nombre(noeuds), formater_temps(temps)]
                for noeuds, temps in mesures[1:]:
                    evites.append(str(100 - 100 * noeuds // mesures[0][0]) + " %")
                textes.append(" / ".join(evites))
            else:
                textes = textes + ["..."] * 9
            self.ecrire_cellules(ligne_y, textes, centres)

        self.ecran.blit(theme.carte(CARTE_LABO_2.w, CARTE_LABO_2.h), CARTE_LABO_2)
        x, y = CARTE_LABO_2.x, CARTE_LABO_2.y
        theme.ecrire(self.ecran, "Parties entre heuristiques : gagnant, coups, temps", 17, theme.OR, (x + 20, y + 12), True)
        centres = [90, 200, 350, 500, 650, 800, 950]
        colonne = 1
        sous_titres = ["Profondeur"]
        for a, b in comparaison.PAIRES:
            theme.ecrire(self.ecran, "h" + str(a) + " contre h" + str(b), 15, theme.TEXTE_DISCRET,
                         ((centres[colonne] + centres[colonne + 1]) // 2, y + 44), True, "midtop")
            sous_titres = sous_titres + ["h" + str(a) + " commence", "h" + str(b) + " commence"]
            colonne += 2
        self.ecrire_cellules(y + 68, sous_titres, centres, theme.TEXTE_DISCRET)
        for i in range(len(comparaison.PROFONDEURS)):
            profondeur = comparaison.PROFONDEURS[i]
            ligne_y = y + 92 + i * 26
            textes = [str(profondeur)]
            for a, b in comparaison.PAIRES:
                for premier, second in [(a, b), (b, a)]:
                    if (profondeur, premier, second) in self.labo_parties:
                        gagnant, coups, duree = self.labo_parties[(profondeur, premier, second)]
                        if gagnant == 0:
                            nom = "Nul"
                        else:
                            nom = "h" + str(gagnant)
                        textes.append(nom + " · " + str(coups) + " · " + formater_temps(duree))
                    else:
                        textes.append("...")
            self.ecrire_cellules(ligne_y, textes, centres)

        theme.ecrire(self.ecran, "h1 = cours (X - O), h2 = lignes pondérées, h3 = h2 + menaces jouables. "
                     "Même profondeur et même algorithme : seule l'heuristique change.",
                     14, theme.TEXTE_DISCRET, (MILIEU, 634), False, "midtop")
        self.dessiner_boutons()

    def dessiner_detail(self):
        mode = MODES[self.mode]
        theme.ecrire(self.ecran, "Détails de la partie", 36, theme.TEXTE, (MILIEU, 16), True, "midtop")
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

    def gerer_clic(self, position):
        for zone, texte, action, principal in self.boutons():
            if zone.collidepoint(position):
                self.executer(action)
                return
        if self.ecran_courant == "jeu" and self.etat == "jeu" and position[0] < PANNEAU_CADRE.x:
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
                    maximum = max(0, len(self.historique) - LIGNES_VISIBLES)
                    self.decalage_detail = min(maximum, max(0, self.decalage_detail - evenement.y))
            if self.ecran_courant == "jeu" and self.etat == "chute":
                self.avancer_chute()
            self.dessiner()
            if self.ecran_courant == "jeu" and self.tour_de_l_ia() and self.ia_peut_jouer():
                self.faire_jouer_ia()
            if self.ecran_courant == "labo" and len(self.labo_taches) > 0:
                self.faire_une_mesure()
            self.horloge.tick(60)
        pygame.quit()
