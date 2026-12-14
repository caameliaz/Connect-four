# Interface graphique Pygame du jeu Connect Four (étape 3 du plan).
# Elle réutilise ConnectFourBoard : elle ne réécrit jamais les règles du jeu
# (où tombe un pion, qui a gagné, match nul : tout vient de connect_four.py).
#
# Pour l'instant (étape 3), les deux joueurs jouent à tour de rôle avec la souris,
# pour voir le rendu. Ce sera remplacé par l'IA aux étapes 8 et 9.

import os
import pygame

from connect_four import ConnectFourBoard, ROWS, COLS

# ---------- Dimensions (en pixels) ----------
CASE = 88                      # taille d'une case du plateau
MARGE_X = 40                   # marge à gauche et à droite du plateau
HAUT = 110                     # hauteur libre au-dessus du plateau (le pion suit la souris ici)
BAS = 70                       # hauteur de la barre d'information en bas
BORD = 12                      # épaisseur du cadre en bois autour du plateau
LARGEUR = COLS * CASE + 2 * MARGE_X
HAUTEUR = HAUT + ROWS * CASE + BAS
PLATEAU_X = MARGE_X            # coin haut-gauche de la grille
PLATEAU_Y = HAUT

TROU_R = 38                    # rayon des trous du plateau
PIECE_R = 36                   # rayon d'une pièce (un peu plus petit que le trou)
TETE_MAX = 46                  # taille maximale de la tête dessinée sur la pièce

# ---------- Couleurs ----------
BOIS_FOND = (104, 70, 42)
BOIS_FOND_FONCE = (84, 55, 32)
BOIS_PLATEAU = (178, 118, 62)
BOIS_PLATEAU_FONCE = (130, 82, 40)
ARRIERE_PLATEAU = (34, 22, 14)
TEXTE = (252, 238, 205)
BORD_JACK = (232, 128, 36)     # bord orange de la pièce du joueur 1
BORD_ROBOT = (86, 130, 196)    # bord bleu métal de la pièce du joueur 2
FACE_PIECE = (244, 222, 168)   # fond crème au centre de la pièce
CONTOUR = (50, 28, 14)

NOMS = {1: "Jack", 2: "le Robot"}

# ---------- Images ----------
DOSSIER_ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
FICHIER_TETES_JACK = os.path.join(DOSSIER_ASSETS, "jack_tetes.jpeg")

# Rectangles (x, y, largeur, hauteur) des 3 têtes de Jack dans jack_tetes.jpeg :
# 0 = normal, 1 = content, 2 = triste. Relevés à la main sur l'image.
RECTS_TETES_JACK = [
    (59, 50, 503, 476),
    (635, 50, 503, 476),
    (1166, 50, 547, 476),
]


def est_blanc(couleur):
    # Vrai si la couleur est (presque) blanche : c'est le fond de l'image.
    return couleur.r > 225 and couleur.g > 225 and couleur.b > 225


def enlever_fond_blanc(image):
    # Rend transparent le fond blanc autour de la tête.
    # On part des bords de l'image et on avance tant qu'on trouve du blanc,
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


def charger_tete_jack(numero):
    # Découpe la tête numéro 'numero' (0, 1 ou 2) dans l'image et enlève son fond.
    # Retourne None si l'image n'existe pas.
    if not os.path.exists(FICHIER_TETES_JACK):
        return None
    planche = pygame.image.load(FICHIER_TETES_JACK).convert()
    morceau = planche.subsurface(pygame.Rect(RECTS_TETES_JACK[numero])).copy()
    morceau = morceau.convert_alpha()
    enlever_fond_blanc(morceau)
    return morceau


def creer_tete_robot():
    # Tête de robot PROVISOIRE dessinée par code, en attendant l'image du robot.
    taille = 120
    tete = pygame.Surface((taille, taille), pygame.SRCALPHA)
    # antenne
    pygame.draw.line(tete, CONTOUR, (78, 30), (86, 8), 4)
    pygame.draw.circle(tete, (220, 60, 50), (86, 8), 6)
    # visage gris-bleu
    pygame.draw.circle(tete, CONTOUR, (60, 72), 44)
    pygame.draw.circle(tete, (150, 168, 190), (60, 72), 40)
    # yeux cyan
    pygame.draw.circle(tete, CONTOUR, (44, 74), 13)
    pygame.draw.circle(tete, CONTOUR, (76, 74), 13)
    pygame.draw.circle(tete, (90, 230, 245), (44, 74), 10)
    pygame.draw.circle(tete, (90, 230, 245), (76, 74), 10)
    # bouche
    pygame.draw.line(tete, CONTOUR, (50, 96), (70, 96), 4)
    # bonnet vert avec son bord beige
    pygame.draw.polygon(tete, CONTOUR, [(18, 50), (102, 50), (70, 6), (84, 30), (100, 44)])
    pygame.draw.polygon(tete, (58, 156, 66), [(24, 48), (96, 48), (66, 12)])
    pygame.draw.rect(tete, CONTOUR, (14, 42, 92, 20), border_radius=6)
    pygame.draw.rect(tete, (222, 190, 130), (18, 45, 84, 14), border_radius=5)
    return tete


def creer_piece(couleur_bord, tete):
    # Fabrique une pièce ronde rustique : bord de couleur, face crème, tête au centre.
    diametre = 2 * PIECE_R
    piece = pygame.Surface((diametre, diametre), pygame.SRCALPHA)
    centre = (PIECE_R, PIECE_R)
    pygame.draw.circle(piece, CONTOUR, centre, PIECE_R)
    pygame.draw.circle(piece, couleur_bord, centre, PIECE_R - 2)
    pygame.draw.circle(piece, CONTOUR, centre, PIECE_R - 8)
    pygame.draw.circle(piece, FACE_PIECE, centre, PIECE_R - 10)
    if tete is not None:
        # On réduit la tête pour qu'elle tienne dans la face de la pièce, sans la remplir.
        largeur, hauteur = tete.get_size()
        echelle = TETE_MAX / max(largeur, hauteur)
        nouvelle_taille = (int(largeur * echelle), int(hauteur * echelle))
        petite = pygame.transform.smoothscale(tete, nouvelle_taille)
        piece.blit(petite, (PIECE_R - nouvelle_taille[0] // 2, PIECE_R - nouvelle_taille[1] // 2))
    return piece


def creer_planches(largeur, hauteur, couleur, couleur_fonce):
    # Dessine une surface en planches de bois (lignes et veines, sans hasard).
    surface = pygame.Surface((largeur, hauteur), pygame.SRCALPHA)
    hauteur_planche = 44
    numero = 0
    for y in range(0, hauteur, hauteur_planche):
        decalage = (numero * 9) % 18
        teinte = (couleur[0] + decalage - 8, couleur[1] + decalage // 2 - 4, couleur[2] + decalage // 3 - 3)
        pygame.draw.rect(surface, teinte, (0, y, largeur, hauteur_planche))
        # veines du bois
        for k in range(8):
            x = (k * 97 + numero * 41) % largeur
            longueur = 40 + (k * 31) % 70
            pygame.draw.line(surface, couleur_fonce, (x, y + 10 + (k * 7) % 22), (x + longueur, y + 10 + (k * 7) % 22), 1)
        # joint entre deux planches
        pygame.draw.line(surface, couleur_fonce, (0, y), (largeur, y), 2)
        # petit clou aux deux bouts
        pygame.draw.circle(surface, couleur_fonce, (10 + (numero % 2) * 6, y + hauteur_planche // 2), 3)
        pygame.draw.circle(surface, couleur_fonce, (largeur - 10 - (numero % 2) * 6, y + hauteur_planche // 2), 3)
        numero += 1
    return surface


def creer_panneau_avant():
    # Face avant du plateau : une planche de bois percée de 6 x 7 trous.
    largeur = COLS * CASE + 2 * BORD
    hauteur = ROWS * CASE + 2 * BORD
    panneau = creer_planches(largeur, hauteur, BOIS_PLATEAU, BOIS_PLATEAU_FONCE)
    for row in range(ROWS):
        for col in range(COLS):
            centre = (BORD + col * CASE + CASE // 2, BORD + row * CASE + CASE // 2)
            pygame.draw.circle(panneau, (0, 0, 0, 0), centre, TROU_R)
            pygame.draw.circle(panneau, CONTOUR, centre, TROU_R + 1, 3)
    # cadre autour du plateau
    pygame.draw.rect(panneau, CONTOUR, (0, 0, largeur, hauteur), 4, border_radius=8)
    return panneau


class Game:

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Connect Four")
        self.ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
        self.horloge = pygame.time.Clock()
        self.police = pygame.font.SysFont("georgia,timesnewroman,serif", 30, bold=True)
        self.police_petite = pygame.font.SysFont("georgia,timesnewroman,serif", 22, bold=True)

        # Décor
        self.fond = creer_planches(LARGEUR, HAUTEUR, BOIS_FOND, BOIS_FOND_FONCE).convert_alpha()
        self.panneau = creer_panneau_avant()

        # Pièces : joueur 1 = Jack (bord orange), joueur 2 = robot (bord bleu métal)
        self.pieces = {
            1: creer_piece(BORD_JACK, charger_tete_jack(0)),
            2: creer_piece(BORD_ROBOT, creer_tete_robot()),
        }

        self.nouvelle_partie()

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
        self.rect_bouton = pygame.Rect(0, 0, 0, 0)

    # ---------- Positions ----------
    def centre_x(self, col):
        return PLATEAU_X + col * CASE + CASE // 2

    def centre_y(self, row):
        return PLATEAU_Y + row * CASE + CASE // 2

    def colonne_sous_souris(self, x):
        # Retourne le numéro de colonne sous la souris, ou -1 si la souris est hors du plateau.
        if x < PLATEAU_X or x >= PLATEAU_X + COLS * CASE:
            return -1
        return (x - PLATEAU_X) // CASE

    # ---------- Déroulement de la partie ----------
    def jouer_colonne(self, col):
        # On demande à ConnectFourBoard où le pion tomberait dans cette colonne.
        for row, c in self.plateau.getPossibleMoves():
            if c == col:
                self.chute_row = row
                self.chute_col = col
                self.chute_y = HAUT // 2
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
            self.message = NOMS[self.joueur].capitalize() + " a gagné !"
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
        zone = pygame.Rect(PLATEAU_X - BORD, PLATEAU_Y - BORD, COLS * CASE + 2 * BORD, ROWS * CASE + 2 * BORD)
        pygame.draw.rect(self.ecran, ARRIERE_PLATEAU, zone)

        # Pions déjà posés
        for row in range(ROWS):
            for col in range(COLS):
                piece = self.plateau.board[row][col]
                if piece != 0:
                    self.dessiner_piece(piece, self.centre_x(col), self.centre_y(row))

        # Pion en train de tomber
        if self.etat == "chute":
            self.dessiner_piece(self.joueur, self.centre_x(self.chute_col), self.chute_y)

        # Pion qui suit la souris au-dessus du plateau
        if self.etat == "jeu":
            col = self.colonne_sous_souris(pygame.mouse.get_pos()[0])
            if col != -1:
                self.dessiner_piece(self.joueur, self.centre_x(col), HAUT // 2)

        # La face avant du plateau (avec ses trous) passe devant les pions
        self.ecran.blit(self.panneau, (PLATEAU_X - BORD, PLATEAU_Y - BORD))

        self.dessiner_barre_du_bas()
        pygame.display.flip()

    def dessiner_piece(self, joueur, x, y):
        image = self.pieces[joueur]
        self.ecran.blit(image, (x - PIECE_R, y - PIECE_R))

    def dessiner_barre_du_bas(self):
        barre = pygame.Rect(MARGE_X - BORD, PLATEAU_Y + ROWS * CASE + BORD + 8, COLS * CASE + 2 * BORD, BAS - 24)
        pygame.draw.rect(self.ecran, CONTOUR, barre, border_radius=10)
        pygame.draw.rect(self.ecran, BOIS_PLATEAU_FONCE, barre.inflate(-6, -6), border_radius=8)

        if self.etat == "fin":
            texte = self.police.render(self.message, True, TEXTE)
            self.ecran.blit(texte, (barre.x + 20, barre.centery - texte.get_height() // 2))
            # Bouton « Rejouer »
            self.rect_bouton = pygame.Rect(barre.right - 160, barre.y + 8, 148, barre.height - 16)
            pygame.draw.rect(self.ecran, CONTOUR, self.rect_bouton, border_radius=8)
            pygame.draw.rect(self.ecran, BORD_JACK, self.rect_bouton.inflate(-4, -4), border_radius=7)
            libelle = self.police_petite.render("Rejouer", True, CONTOUR)
            self.ecran.blit(libelle, (self.rect_bouton.centerx - libelle.get_width() // 2,
                                      self.rect_bouton.centery - libelle.get_height() // 2))
        else:
            texte = self.police.render("Tour de " + NOMS[self.joueur], True, TEXTE)
            self.ecran.blit(texte, (barre.x + 20, barre.centery - texte.get_height() // 2))

    # ---------- Boucle principale ----------
    def gerer_clic(self, position):
        if self.etat == "jeu":
            col = self.colonne_sous_souris(position[0])
            if col != -1:
                self.jouer_colonne(col)
        elif self.etat == "fin":
            if self.rect_bouton.collidepoint(position):
                self.nouvelle_partie()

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
