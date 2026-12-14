# Interface graphique Pygame du jeu Connect Four (étape 3 du plan).
# Elle réutilise ConnectFourBoard : elle ne réécrit jamais les règles du jeu
# (où tombe un pion, qui a gagné, match nul : tout vient de connect_four.py).
#
# Style : « le jardin de Jack », un mélange des deux projets précédents.
# - comme dans chess : le plateau et le panneau sont en bois sombre avec des coins en laiton,
#   dessinés par le code (on dessine en petits pixels puis on agrandit sans lissage) ;
# - comme dans Sokoban : le fond est le jardin du pack (herbe, buissons, lanternes, vases).
#
# Pour l'instant (étape 3), les deux joueurs jouent à tour de rôle avec la souris,
# pour voir le rendu. Ce sera remplacé par l'IA aux étapes 8 et 9.

import os
import pygame

from connect_four import ConnectFourBoard, ROWS, COLS

# ---------- Dimensions (en pixels) ----------
CASE = 76                      # taille d'une case du plateau
CADRE = 16                     # épaisseur du cadre en bois autour de la grille
LARGEUR_GRILLE = COLS * CASE
HAUTEUR_GRILLE = ROWS * CASE

CADRE_X = 24                   # coin haut-gauche du cadre du plateau
CADRE_Y = 68
CADRE_L = LARGEUR_GRILLE + 2 * CADRE
CADRE_H = HAUTEUR_GRILLE + 2 * CADRE
PLATEAU_X = CADRE_X + CADRE    # coin haut-gauche de la grille (les trous)
PLATEAU_Y = CADRE_Y + CADRE

PANNEAU_X = CADRE_X + CADRE_L + 20   # panneau de droite
PANNEAU_Y = CADRE_Y
PANNEAU_L = 288
PANNEAU_H = CADRE_H

LARGEUR = PANNEAU_X + PANNEAU_L + 24
HAUTEUR = CADRE_Y + CADRE_H + 52

PION_Y = 36                    # hauteur du pion qui suit la souris, au-dessus du plateau
TROU_R = 33                    # rayon des trous du plateau
PIECE_R = 31                   # rayon d'une pièce (un peu plus petit que le trou)
TETE_PIECE = 38                # taille de la tête dessinée sur la pièce

P = 3                          # un « gros pixel » du bois = 3 pixels de l'écran

# Zones du panneau de droite (positions relatives au coin haut-gauche du panneau)
TITRE_RECT = pygame.Rect(16, 16, 256, 50)
NICHE_RECT = pygame.Rect(16, 78, 256, 252)
TOUR_RECT = pygame.Rect(16, 342, 256, 50)
BOUTON_RECT = pygame.Rect(44, 408, 200, 54)

# ---------- Couleurs (bois et laiton : mêmes teintes que dans chess) ----------
CONTOUR = (30, 15, 11)
BOIS = (108, 67, 48)
BOIS_CLAIR = (132, 84, 58)
BOIS_FONCE = (82, 48, 36)
BORD_CLAIR = (158, 104, 70)
BORD_FONCE = (60, 32, 27)
CREUX = (62, 30, 19)
CREUX_FONCE = (40, 18, 12)
CREUX_CLAIR = (88, 50, 35)
LAITON = (176, 128, 68)
LAITON_CLAIR = (222, 174, 100)
LAITON_FONCE = (112, 72, 38)
PLANCHE = (166, 101, 53)
PLANCHE_CLAIR = (214, 152, 92)
PLANCHE_FONCE = (110, 64, 34)
CREME = (235, 209, 160)
CREME_CLAIR = (247, 230, 190)
CREME_FONCE = (205, 172, 124)
TEXTE_SOMBRE = (60, 34, 18)
ARRIERE_PLATEAU = (34, 22, 14)

BORD_JACK = (232, 128, 36)     # bord orange de la pièce du joueur 1
BORD_ROBOT = (86, 130, 196)    # bord bleu métal de la pièce du joueur 2
FACE_JACK = (244, 222, 168)    # fond crème au centre de la pièce de Jack
FACE_ROBOT = (70, 84, 110)     # fond bleu foncé au centre de la pièce du robot

TEXTE_TOUR = {1: "Tour de Jack", 2: "Tour du Robot"}
TEXTE_VICTOIRE = {1: "Jack a gagné !", 2: "Le Robot a gagné !"}

# ---------- Images ----------
DOSSIER_ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
DOSSIER_DECOR = os.path.join(DOSSIER_ASSETS, "decor")
FICHIER_TETES_JACK = os.path.join(DOSSIER_ASSETS, "jack_tetes.jpeg")
FICHIER_TETES_ROBOT = os.path.join(DOSSIER_ASSETS, "tetes_robot.jpeg")

# Les deux images de têtes sont des dessins en gros pixels agrandis (3 têtes : normal, content, triste).
# Taille d'un gros pixel dans chaque image (mesurée : 9 pour Jack, 6 pour le robot).
BLOC_JACK = 9
BLOC_ROBOT = 6


# =====================================================================
#  Têtes des personnages
# =====================================================================

def est_blanc(couleur):
    # Vrai si la couleur est (presque) blanche : c'est le fond de l'image.
    return couleur.r > 225 and couleur.g > 225 and couleur.b > 225


def ramener_a_la_grille(image, bloc):
    # Les images sont des dessins en gros pixels (bloc x bloc pixels de même couleur).
    # On garde un seul pixel par bloc (celui du milieu) : on obtient le dessin « vrai »,
    # petit et net, sans aucun flou.
    largeur = image.get_width() // bloc
    hauteur = image.get_height() // bloc
    petit = pygame.Surface((largeur, hauteur), pygame.SRCALPHA)
    for y in range(hauteur):
        for x in range(largeur):
            petit.set_at((x, y), image.get_at((x * bloc + bloc // 2, y * bloc + bloc // 2)))
    return petit


def enlever_fond_blanc(image):
    # Rend transparent le fond blanc autour des têtes.
    # On part des bords et on avance tant qu'on trouve du blanc,
    # comme ça les reflets blancs dans les yeux restent intacts.
    largeur, hauteur = image.get_size()
    vu = []
    for x in range(largeur):
        vu.append([False] * hauteur)
    pile = []
    for x in range(largeur):
        pile.append((x, 0))
        pile.append((x, hauteur - 1))
    for y in range(hauteur):
        pile.append((0, y))
        pile.append((largeur - 1, y))
    while len(pile) > 0:
        x, y = pile.pop()
        if x < 0 or x >= largeur or y < 0 or y >= hauteur:
            continue
        if vu[x][y]:
            continue
        vu[x][y] = True
        if not est_blanc(image.get_at((x, y))):
            continue
        image.set_at((x, y), (0, 0, 0, 0))
        pile.append((x + 1, y))
        pile.append((x - 1, y))
        pile.append((x, y + 1))
        pile.append((x, y - 1))


def decouper_tetes(image):
    # Découpe les têtes côte à côte dans l'image (une tête = un groupe de colonnes non vides).
    # Retourne la liste des têtes de gauche à droite : [normal, content, triste].
    largeur, hauteur = image.get_size()
    colonnes_pleines = []
    for x in range(largeur):
        pleine = False
        for y in range(hauteur):
            if image.get_at((x, y)).a > 0:
                pleine = True
                break
        colonnes_pleines.append(pleine)
    tetes = []
    x = 0
    while x < largeur:
        if not colonnes_pleines[x]:
            x += 1
            continue
        debut = x
        while x < largeur and colonnes_pleines[x]:
            x += 1
        fin = x
        haut = hauteur
        bas = 0
        for xx in range(debut, fin):
            for y in range(hauteur):
                if image.get_at((xx, y)).a > 0:
                    if y < haut:
                        haut = y
                    if y > bas:
                        bas = y
        tetes.append(image.subsurface(pygame.Rect(debut, haut, fin - debut, bas - haut + 1)).copy())
    return tetes


def charger_tetes(fichier, bloc):
    # Charge une image de têtes et retourne les 3 têtes, petites et nettes, sur fond transparent.
    image = pygame.image.load(fichier).convert()
    petit = ramener_a_la_grille(image, bloc)
    enlever_fond_blanc(petit)
    return decouper_tetes(petit)


def agrandir_net(image, hauteur):
    # Change la taille d'une image SANS lissage (pixels nets), en gardant les proportions.
    largeur_voulue = int(image.get_width() * hauteur / image.get_height())
    return pygame.transform.scale(image, (largeur_voulue, hauteur))


# =====================================================================
#  Le bois et le laiton, dessinés par le code (comme dans chess)
#  On dessine sur une petite surface (1 pixel = P pixels de l'écran)
#  puis on l'agrandit sans lissage : ça donne l'aspect pixel art.
# =====================================================================

def petite(largeur, hauteur):
    return pygame.Surface(((largeur + P - 1) // P, (hauteur + P - 1) // P), pygame.SRCALPHA)


def agrandir(surface, largeur, hauteur):
    return pygame.transform.scale(surface, (largeur, hauteur))


def veines(surface, x0, y0, largeur, hauteur, base, clair, fonce, graine):
    # Bois : une couleur unie avec de petites veines plus claires ou plus foncées.
    # (Formules simples, pas de hasard : le dessin est toujours le même.)
    surface.fill(base, (x0, y0, largeur, hauteur))
    for y in range(hauteur):
        if (y * 7 + graine) % 3 != 0:
            continue
        longueur = 3 + (y * 13 + graine * 5) % max(4, largeur // 2)
        debut = (y * 29 + graine * 11) % max(1, largeur - longueur)
        if (y + graine) % 2 == 0:
            couleur = clair
        else:
            couleur = fonce
        surface.fill(couleur, (x0 + debut, y0 + y, longueur, 1))


def arrondir_coins(surface):
    largeur, hauteur = surface.get_size()
    for x, y in ((0, 0), (largeur - 1, 0), (0, hauteur - 1), (largeur - 1, hauteur - 1)):
        surface.set_at((x, y), (0, 0, 0, 0))


def cadre_bois(largeur, hauteur):
    # Un cadre en bois sombre (contour, veines, reflet en haut et à gauche, ombre en bas et à droite).
    s = petite(largeur, hauteur)
    l, h = s.get_size()
    s.fill(CONTOUR)
    veines(s, 1, 1, l - 2, h - 2, BOIS, BOIS_CLAIR, BOIS_FONCE, 3)
    s.fill(BORD_CLAIR, (1, 1, l - 2, 1))
    s.fill(BORD_CLAIR, (1, 1, 1, h - 2))
    s.fill(BORD_FONCE, (1, h - 2, l - 2, 1))
    s.fill(BORD_FONCE, (l - 2, 1, 1, h - 2))
    arrondir_coins(s)
    return agrandir(s, largeur, hauteur)


def plaque_laiton():
    # Petite plaque de laiton avec un rivet, pour les coins des cadres.
    s = pygame.Surface((6, 6), pygame.SRCALPHA)
    s.fill(CONTOUR)
    s.fill(LAITON, (1, 1, 4, 4))
    s.fill(LAITON_CLAIR, (1, 1, 2, 1))
    s.fill(LAITON_CLAIR, (1, 1, 1, 2))
    s.fill(LAITON_FONCE, (3, 4, 2, 1))
    s.fill(LAITON_FONCE, (4, 3, 1, 2))
    s.set_at((2, 2), CONTOUR)
    arrondir_coins(s)
    return agrandir(s, 6 * P, 6 * P)


def coins_laiton(surface):
    plaque = plaque_laiton()
    largeur, hauteur = surface.get_size()
    t = plaque.get_width()
    surface.blit(plaque, (3, 3))
    surface.blit(plaque, (largeur - t - 3, 3))
    surface.blit(plaque, (3, hauteur - t - 3))
    surface.blit(plaque, (largeur - t - 3, hauteur - t - 3))


def creux(largeur, hauteur):
    # Un creux sombre (une niche) : bords plus foncés en haut et à gauche, plus clairs en bas et à droite.
    s = petite(largeur, hauteur)
    l, h = s.get_size()
    s.fill(CONTOUR)
    s.fill(CREUX, (1, 1, l - 2, h - 2))
    s.fill(CREUX_FONCE, (1, 1, l - 2, 1))
    s.fill(CREUX_FONCE, (1, 1, 1, h - 2))
    s.fill(CREUX_CLAIR, (1, h - 2, l - 2, 1))
    s.fill(CREUX_CLAIR, (l - 2, 1, 1, h - 2))
    arrondir_coins(s)
    return agrandir(s, largeur, hauteur)


def parchemin(largeur, hauteur):
    # Une plaque de parchemin dans un petit cadre de bois, avec 4 rivets en laiton.
    s = petite(largeur, hauteur)
    l, h = s.get_size()
    s.fill(CONTOUR)
    s.fill(BOIS, (1, 1, l - 2, h - 2))
    s.fill(CREME, (2, 2, l - 4, h - 4))
    s.fill(CREME_CLAIR, (2, 2, l - 4, 1))
    s.fill(CREME_FONCE, (2, h - 3, l - 4, 1))
    for x, y in ((3, 3), (l - 4, 3), (3, h - 4), (l - 4, h - 4)):
        s.set_at((x, y), LAITON)
    arrondir_coins(s)
    return agrandir(s, largeur, hauteur)


def bouton_bois(largeur, hauteur, survol):
    # Un bouton en planche de bois (plus clair quand la souris est dessus).
    s = petite(largeur, hauteur)
    l, h = s.get_size()
    if survol:
        base = PLANCHE_CLAIR
    else:
        base = PLANCHE
    s.fill(CONTOUR)
    s.fill(base, (1, 1, l - 2, h - 2))
    s.fill(PLANCHE_CLAIR, (1, 1, l - 2, 1))
    s.fill(PLANCHE_CLAIR, (1, 1, 1, h - 2))
    s.fill(PLANCHE_FONCE, (1, h - 3, l - 2, 2))
    s.fill(PLANCHE_FONCE, (l - 2, 1, 1, h - 2))
    arrondir_coins(s)
    return agrandir(s, largeur, hauteur)


def planches(largeur, hauteur):
    # La face du plateau : des planches claires avec des joints, des veines et des clous.
    s = petite(largeur, hauteur)
    l, h = s.get_size()
    hauteur_planche = 12
    numero = 0
    for y in range(0, h, hauteur_planche):
        veines(s, 0, y, l, min(hauteur_planche, h - y), PLANCHE, PLANCHE_CLAIR, PLANCHE_FONCE, numero * 5 + 1)
        s.fill(PLANCHE_FONCE, (0, y, l, 1))
        s.fill(CONTOUR, (1 + (numero % 2) * 2, y + 5, 1, 1))
        s.fill(CONTOUR, (l - 2 - (numero % 2) * 2, y + 5, 1, 1))
        numero += 1
    return agrandir(s, largeur, hauteur)


# =====================================================================
#  Pièces, plateau, panneau, décor
# =====================================================================

def creer_piece(couleur_bord, couleur_face, tete):
    # Fabrique une pièce ronde rustique : bord de couleur, face de couleur, tête au centre.
    diametre = 2 * PIECE_R
    piece = pygame.Surface((diametre, diametre), pygame.SRCALPHA)
    centre = (PIECE_R, PIECE_R)
    pygame.draw.circle(piece, CONTOUR, centre, PIECE_R)
    pygame.draw.circle(piece, couleur_bord, centre, PIECE_R - 2)
    pygame.draw.circle(piece, CONTOUR, centre, PIECE_R - 7)
    pygame.draw.circle(piece, couleur_face, centre, PIECE_R - 9)
    # Tête réduite sans lissage : les gros pixels du dessin restent nets.
    if tete.get_width() > tete.get_height():
        echelle = TETE_PIECE / tete.get_width()
    else:
        echelle = TETE_PIECE / tete.get_height()
    nouvelle_taille = (int(tete.get_width() * echelle), int(tete.get_height() * echelle))
    petite_tete = pygame.transform.scale(tete, nouvelle_taille)
    piece.blit(petite_tete, (PIECE_R - nouvelle_taille[0] // 2, PIECE_R - nouvelle_taille[1] // 2))
    return piece


def creer_panneau_avant():
    # Face avant du plateau : un cadre en bois sombre, des planches, et 6 x 7 trous.
    panneau = cadre_bois(CADRE_L, CADRE_H)
    panneau.blit(planches(LARGEUR_GRILLE, HAUTEUR_GRILLE), (CADRE, CADRE))
    for row in range(ROWS):
        for col in range(COLS):
            centre = (CADRE + col * CASE + CASE // 2, CADRE + row * CASE + CASE // 2)
            pygame.draw.circle(panneau, (0, 0, 0, 0), centre, TROU_R)
            pygame.draw.circle(panneau, CONTOUR, centre, TROU_R + 1, 3)
    coins_laiton(panneau)
    return panneau


def decouper_decor(feuille, x, y, largeur, hauteur, hauteur_voulue):
    # Découpe un objet dans une feuille du pack et le met à la taille voulue (sans lissage).
    objet = feuille.subsurface(pygame.Rect(x, y, largeur, hauteur)).copy()
    return agrandir_net(objet, hauteur_voulue)


def creer_fond():
    # Le jardin de Sokoban : de l'herbe partout, avec des buissons, des lanternes et des vases
    # dans les marges (les coordonnées des objets viennent du Sokoban).
    herbe_feuille = pygame.image.load(os.path.join(DOSSIER_DECOR, "TX Tileset Grass.png")).convert_alpha()
    plantes = pygame.image.load(os.path.join(DOSSIER_DECOR, "TX Plant.png")).convert_alpha()
    props = pygame.image.load(os.path.join(DOSSIER_DECOR, "TX Props with Shadow.png")).convert_alpha()

    herbe = herbe_feuille.subsurface(pygame.Rect(0, 0, 32, 32)).copy()
    herbe.fill((30, 32, 0), special_flags=pygame.BLEND_RGB_ADD)     # herbe un peu plus vive, comme dans Sokoban
    herbe = pygame.transform.scale(herbe, (64, 64))

    fond = pygame.Surface((LARGEUR, HAUTEUR))
    for y in range(0, HAUTEUR, 64):
        for x in range(0, LARGEUR, 64):
            fond.blit(herbe, (x, y))

    buisson = decouper_decor(plantes, 98, 195, 27, 25, 40)
    buisson2 = decouper_decor(plantes, 156, 190, 38, 32, 44)
    lanterne = decouper_decor(props, 448, 114, 32, 44, 66)
    vase = decouper_decor(props, 160, 214, 32, 40, 54)

    # (objet, x du milieu, y du bas)
    bas = HAUTEUR - 6
    decor = [
        (buisson2, 56, bas), (lanterne, 170, bas), (buisson, 262, bas), (vase, 360, bas),
        (buisson2, 456, bas), (lanterne, 560, bas),
        (buisson, 650, bas), (vase, 740, bas), (buisson2, 830, bas), (lanterne, 890, bas),
        (lanterne, 640, CADRE_Y - 6), (buisson, 730, CADRE_Y - 6), (vase, 820, CADRE_Y - 6),
        (buisson2, 900, CADRE_Y - 6),
    ]
    for objet, x, y in decor:
        fond.blit(objet, (x - objet.get_width() // 2, y - objet.get_height()))
    return fond


def texte_ajuste(texte, largeur_max, couleur):
    # Écrit le texte avec la plus grande police qui tient dans la largeur donnée.
    for taille in (28, 26, 24, 22, 20, 18):
        police = pygame.font.SysFont("georgia,timesnewroman,serif", taille, bold=True)
        image = police.render(texte, True, couleur)
        if image.get_width() <= largeur_max:
            return image
    return image


class Game:

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Connect Four")
        self.ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
        self.horloge = pygame.time.Clock()

        # Décor et éléments en bois
        self.fond = creer_fond().convert()
        self.panneau_avant = creer_panneau_avant()
        self.panneau_droit = self.creer_panneau_droit()
        self.parchemin_tour = parchemin(TOUR_RECT.w, TOUR_RECT.h)
        self.bouton = bouton_bois(BOUTON_RECT.w, BOUTON_RECT.h, False)
        self.bouton_survol = bouton_bois(BOUTON_RECT.w, BOUTON_RECT.h, True)

        # Têtes (normal, content, triste) : pour l'instant seules les têtes « normal » servent.
        self.tetes = {
            1: charger_tetes(FICHIER_TETES_JACK, BLOC_JACK),
            2: charger_tetes(FICHIER_TETES_ROBOT, BLOC_ROBOT),
        }
        self.tetes_grandes = {
            1: agrandir_net(self.tetes[1][0], NICHE_RECT.h - 52),
            2: agrandir_net(self.tetes[2][0], NICHE_RECT.h - 52),
        }

        # Pièces : joueur 1 = Jack (bord orange), joueur 2 = robot (bord bleu métal)
        self.pieces = {
            1: creer_piece(BORD_JACK, FACE_JACK, self.tetes[1][0]),
            2: creer_piece(BORD_ROBOT, FACE_ROBOT, self.tetes[2][0]),
        }

        self.nouvelle_partie()

    def creer_panneau_droit(self):
        # Le panneau de droite (partie qui ne change jamais) : cadre, titre, niche pour la tête.
        panneau = cadre_bois(PANNEAU_L, PANNEAU_H)
        coins_laiton(panneau)
        panneau.blit(parchemin(TITRE_RECT.w, TITRE_RECT.h), TITRE_RECT.topleft)
        panneau.blit(creux(NICHE_RECT.w, NICHE_RECT.h), NICHE_RECT.topleft)
        titre = texte_ajuste("Connect Four", TITRE_RECT.w - 40, TEXTE_SOMBRE)
        panneau.blit(titre, (TITRE_RECT.centerx - titre.get_width() // 2,
                             TITRE_RECT.centery - titre.get_height() // 2))
        return panneau

    def nouvelle_partie(self):
        self.plateau = ConnectFourBoard()
        self.joueur = 1
        self.etat = "jeu"          # "jeu" : on attend un clic, "chute" : un pion tombe, "fin" : partie terminée
        self.message = ""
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

    def rect_bouton(self):
        return BOUTON_RECT.move(PANNEAU_X, PANNEAU_Y)

    # ---------- Déroulement de la partie ----------
    def jouer_colonne(self, col):
        # On demande à ConnectFourBoard où le pion tomberait dans cette colonne.
        for row, c in self.plateau.getPossibleMoves():
            if c == col:
                self.chute_row = row
                self.chute_col = col
                self.chute_y = PION_Y
                self.chute_vitesse = 0
                self.etat = "chute"
                return
        # Colonne pleine : on ne fait rien.

    def avancer_chute(self):
        # Le pion accélère en tombant. Quand il arrive à sa case, on joue vraiment le coup.
        self.chute_vitesse += 1
        self.chute_y += self.chute_vitesse
        arrivee = self.centre_y(self.chute_row)
        if self.chute_y >= arrivee:
            self.chute_y = arrivee
            self.plateau.makeMove(self.chute_row, self.chute_col, self.joueur)
            self.apres_coup()

    def apres_coup(self):
        if self.plateau.win(self.joueur):
            self.message = TEXTE_VICTOIRE[self.joueur]
            self.etat = "fin"
        elif self.plateau.gameOver():
            self.message = "Match nul !"
            self.etat = "fin"
        else:
            self.joueur = 3 - self.joueur     # 1 devient 2, 2 devient 1
            self.etat = "jeu"

    # ---------- Dessin ----------
    def dessiner(self):
        self.ecran.blit(self.fond, (0, 0))

        # L'arrière du plateau est sombre : on le voit à travers les trous.
        pygame.draw.rect(self.ecran, ARRIERE_PLATEAU, (PLATEAU_X, PLATEAU_Y, LARGEUR_GRILLE, HAUTEUR_GRILLE))

        # Pions déjà posés
        for row in range(ROWS):
            for col in range(COLS):
                piece = self.plateau.board[row][col]
                if piece != 0:
                    self.dessiner_piece(piece, self.centre_x(col), self.centre_y(row))

        # Pion en train de tomber
        if self.etat == "chute":
            self.dessiner_piece(self.joueur, self.centre_x(self.chute_col), self.chute_y)

        # Pion qui suit la souris au-dessus du plateau (il reste sur la première ou la dernière colonne
        # si la souris sort du plateau)
        if self.etat == "jeu":
            col = self.colonne_proche(pygame.mouse.get_pos()[0])
            self.dessiner_piece(self.joueur, self.centre_x(col), PION_Y)

        # La face avant du plateau (avec ses trous) passe devant les pions
        self.ecran.blit(self.panneau_avant, (CADRE_X, CADRE_Y))

        self.dessiner_panneau_droit()
        pygame.display.flip()

    def dessiner_piece(self, joueur, x, y):
        image = self.pieces[joueur]
        self.ecran.blit(image, (x - PIECE_R, y - PIECE_R))

    def dessiner_panneau_droit(self):
        self.ecran.blit(self.panneau_droit, (PANNEAU_X, PANNEAU_Y))

        # La tête du joueur qui joue (ou du gagnant), en grand, dans la niche
        tete = self.tetes_grandes[self.joueur]
        niche = NICHE_RECT.move(PANNEAU_X, PANNEAU_Y)
        self.ecran.blit(tete, (niche.centerx - tete.get_width() // 2, niche.centery - tete.get_height() // 2))

        # La plaque de parchemin : à qui le tour, ou le résultat de la partie
        zone = TOUR_RECT.move(PANNEAU_X, PANNEAU_Y)
        self.ecran.blit(self.parchemin_tour, zone.topleft)
        if self.etat == "fin":
            texte = texte_ajuste(self.message, zone.w - 40, TEXTE_SOMBRE)
        else:
            texte = texte_ajuste(TEXTE_TOUR[self.joueur], zone.w - 40, TEXTE_SOMBRE)
        self.ecran.blit(texte, (zone.centerx - texte.get_width() // 2, zone.centery - texte.get_height() // 2))

        # Le bouton « Rejouer »
        zone_bouton = self.rect_bouton()
        if zone_bouton.collidepoint(pygame.mouse.get_pos()):
            image_bouton = self.bouton_survol
        else:
            image_bouton = self.bouton
        self.ecran.blit(image_bouton, zone_bouton.topleft)
        libelle = texte_ajuste("Rejouer", zone_bouton.w - 40, CONTOUR)
        self.ecran.blit(libelle, (zone_bouton.centerx - libelle.get_width() // 2,
                                  zone_bouton.centery - libelle.get_height() // 2))

    # ---------- Boucle principale ----------
    def gerer_clic(self, position):
        if self.rect_bouton().collidepoint(position):
            self.nouvelle_partie()
        elif self.etat == "jeu" and position[0] < PANNEAU_X:
            # Un clic à gauche du panneau lâche le pion dans la colonne affichée
            self.jouer_colonne(self.colonne_proche(position[0]))

    def run(self):
        en_cours = True
        while en_cours:
            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    en_cours = False
                elif evenement.type == pygame.KEYDOWN and evenement.key == pygame.K_ESCAPE:
                    en_cours = False
                elif evenement.type == pygame.MOUSEBUTTONDOWN and evenement.button == 1:
                    self.gerer_clic(evenement.pos)
            if self.etat == "chute":
                self.avancer_chute()
            self.dessiner()
            self.horloge.tick(60)
        pygame.quit()
