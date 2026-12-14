# Le « design system » du jeu : tout ce qui décide de l'apparence, au même endroit.
# C'est le style « Cavalier Jack » du projet chess (Knight's Tour), repris tel quel :
# fond brun foncé, panneaux en bois avec des coins en laiton, cartes creusées, boutons en bois,
# texte crème. Les écrans (gui.py) n'écrivent aucune couleur ni aucune police eux-mêmes.
#
# Le bois est dessiné par le code : on dessine sur une petite surface (1 « gros pixel » = P pixels
# de l'écran), puis on l'agrandit sans lissage. Ça donne l'aspect pixel art.

import random
import pygame

# ---------- Fenêtre ----------
LARGEUR = 1060
HAUTEUR = 730
P = 3                          # un gros pixel du bois = 3 pixels de l'écran

# ---------- Couleurs ----------
FOND = (28, 18, 14)            # fond de la fenêtre
CONTOUR = (30, 15, 11)         # trait sombre autour de toutes les pièces de bois
TEXTE = (250, 238, 205)        # texte principal (crème)
TEXTE_DISCRET = (222, 194, 156)  # petits libellés
OR = (255, 205, 80)            # sous-titres, barre gagnante

BOIS = (108, 67, 48)
BOIS_CLAIR = (132, 84, 58)
BOIS_FONCE = (82, 48, 36)
BORD_CLAIR = (158, 104, 70)
BORD_FONCE = (60, 32, 27)
CREUX = (62, 30, 19)
CREUX_FONCE = (40, 18, 12)
CREUX_CLAIR = (88, 50, 35)
CARTE = (56, 32, 22)           # fond d'une carte creusée
LAITON = (176, 128, 68)
LAITON_CLAIR = (222, 174, 100)
LAITON_FONCE = (112, 72, 38)
PLANCHE = (166, 101, 53)
PLANCHE_CLAIR = (188, 120, 64)
PLANCHE_FONCE = (142, 84, 44)
PLANCHE_REFLET = (214, 152, 92)
PLANCHE_OMBRE = (110, 64, 34)
CREME = (235, 209, 160)
CREME_CLAIR = (247, 230, 190)
CREME_FONCE = (205, 172, 124)
ARRIERE_PLATEAU = (34, 22, 14)  # on le voit à travers les trous du plateau
HALO = (88, 50, 35)            # derrière la tête de celui qui a la main

# Boutons : (face, face quand la souris est dessus, ombre)
BOUTON_PRINCIPAL = ((222, 156, 62), (240, 176, 84), (140, 84, 34))
BOUTON_SECONDAIRE = ((158, 100, 62), (178, 118, 76), (96, 56, 36))

# ---------- Polices (lisses, comme dans chess) ----------
POLICES = {}


def police(taille, gras=False):
    cle = (taille, gras)
    if cle not in POLICES:
        POLICES[cle] = pygame.font.SysFont("segoeui,helveticaneue,arial", taille, bold=gras)
    return POLICES[cle]


def ecrire(surface, texte, taille, couleur, position, gras=False, ancre="topleft"):
    # Écrit le texte et retourne son rectangle. L'ancre est un nom d'attribut de pygame.Rect :
    # "topleft", "center", "midtop", "topright"...
    image = police(taille, gras).render(texte, True, couleur)
    rect = image.get_rect(**{ancre: position})
    surface.blit(image, rect)
    return rect


# ---------- Petits outils de dessin du bois ----------
CACHE = {}                     # chaque image de bois n'est fabriquée qu'une fois


def petite(largeur, hauteur):
    return pygame.Surface((max(1, -(-largeur // P)), max(1, -(-hauteur // P))), pygame.SRCALPHA)


def agrandir(surface, largeur, hauteur):
    return pygame.transform.scale(surface, (largeur, hauteur))


def eclaircir(couleur, part):
    return (min(255, round(couleur[0] + (255 - couleur[0]) * part)),
            min(255, round(couleur[1] + (255 - couleur[1]) * part)),
            min(255, round(couleur[2] + (255 - couleur[2]) * part)))


def assombrir_couleur(couleur, part):
    return (round(couleur[0] * (1 - part)), round(couleur[1] * (1 - part)), round(couleur[2] * (1 - part)))


def veines(surface, zone, base, clair, fonce, graine, vertical=False, densite=0.55):
    # Du bois : une couleur unie avec de petites veines plus claires ou plus foncées.
    # La graine fixe le hasard : le dessin est toujours le même.
    x0, y0, largeur, hauteur = zone
    surface.fill(base, zone)
    hasard = random.Random(graine)
    if vertical:
        lignes = largeur
        longueur_max = hauteur
    else:
        lignes = hauteur
        longueur_max = largeur
    for i in range(lignes):
        if hasard.random() > densite:
            continue
        if hasard.random() < 0.5:
            couleur = clair
        else:
            couleur = fonce
        longueur = hasard.randint(3, max(4, longueur_max // 2))
        debut = hasard.randint(0, max(0, longueur_max - longueur))
        if vertical:
            surface.fill(couleur, (x0 + i, y0 + debut, 1, longueur))
        else:
            surface.fill(couleur, (x0 + debut, y0 + i, longueur, 1))


def arrondir_coins(surface):
    largeur, hauteur = surface.get_size()
    for x, y in ((0, 0), (largeur - 1, 0), (0, hauteur - 1), (largeur - 1, hauteur - 1)):
        surface.set_at((x, y), (0, 0, 0, 0))


def biseau(surface, zone, clair, fonce):
    # Un pixel de lumière en haut et à gauche, un pixel d'ombre en bas et à droite.
    x, y, largeur, hauteur = zone
    surface.fill(clair, (x, y, largeur, 1))
    surface.fill(clair, (x, y, 1, hauteur))
    surface.fill(fonce, (x, y + hauteur - 1, largeur, 1))
    surface.fill(fonce, (x + largeur - 1, y, 1, hauteur))


def plaque_laiton(surface, x, y, taille=6):
    surface.fill(LAITON_FONCE, (x, y, taille, taille))
    surface.fill(LAITON, (x, y, taille - 1, taille - 1))
    surface.fill(LAITON_CLAIR, (x, y, taille - 1, 1))
    surface.fill(LAITON_CLAIR, (x, y, 1, taille - 1))
    surface.set_at((x + taille // 2, y + taille // 2), BORD_FONCE)


def rivet(surface, x, y):
    surface.set_at((x, y), LAITON_CLAIR)
    surface.set_at((x + 1, y), LAITON_FONCE)
    surface.set_at((x, y + 1), LAITON_FONCE)
    surface.set_at((x + 1, y + 1), BORD_FONCE)


# ---------- Les pièces du design system ----------
def panneau(largeur, hauteur):
    # Grand cadre en bois avec un creux sombre au milieu et une plaque de laiton à chaque coin.
    cle = ("panneau", largeur, hauteur)
    if cle not in CACHE:
        s = petite(largeur, hauteur)
        l, h = s.get_size()
        s.fill(CONTOUR)
        veines(s, (1, 1, l - 2, h - 2), BOIS, BOIS_CLAIR, BOIS_FONCE, l * 31 + h)
        biseau(s, (1, 1, l - 2, h - 2), BORD_CLAIR, BORD_FONCE)
        creux = pygame.Rect(5, 5, l - 10, h - 10)
        s.fill(CONTOUR, creux.inflate(2, 2))
        s.fill(CREUX, creux)
        biseau(s, creux, CREUX_FONCE, CREUX_CLAIR)
        for x, y in ((creux.x + 1, creux.y + 1), (creux.right - 7, creux.y + 1),
                     (creux.x + 1, creux.bottom - 7), (creux.right - 7, creux.bottom - 7)):
            plaque_laiton(s, x, y)
        arrondir_coins(s)
        CACHE[cle] = agrandir(s, largeur, hauteur)
    return CACHE[cle]


def carte(largeur, hauteur):
    # Une carte creusée qui contient des chiffres : un cadre en bois autour d'un creux sombre.
    cle = ("carte", largeur, hauteur)
    if cle not in CACHE:
        s = petite(largeur, hauteur)
        l, h = s.get_size()
        s.fill(CONTOUR)
        veines(s, (1, 1, l - 2, h - 2), BOIS, BOIS_CLAIR, BOIS_FONCE, l * 7 + h, densite=0.4)
        biseau(s, (1, 1, l - 2, h - 2), BORD_CLAIR, BORD_FONCE)
        creux = pygame.Rect(3, 3, l - 6, h - 6)
        s.fill(CONTOUR, creux.inflate(2, 2))
        s.fill(CARTE, creux)
        biseau(s, creux, (36, 19, 13), (84, 52, 36))
        arrondir_coins(s)
        CACHE[cle] = agrandir(s, largeur, hauteur)
    return CACHE[cle]


def plaque(largeur, hauteur):
    # Une plaque de parchemin dans un cadre de bois, avec 4 rivets (le message « Tour de … »).
    cle = ("plaque", largeur, hauteur)
    if cle not in CACHE:
        s = petite(largeur, hauteur)
        l, h = s.get_size()
        s.fill(CONTOUR)
        veines(s, (1, 1, l - 2, h - 2), BOIS, BOIS_CLAIR, BOIS_FONCE, l * 13 + h)
        biseau(s, (1, 1, l - 2, h - 2), BORD_CLAIR, BORD_FONCE)
        face = pygame.Rect(5, 5, l - 10, h - 10)
        s.fill(CONTOUR, face.inflate(2, 2))
        veines(s, face, CREME, CREME_CLAIR, CREME_FONCE, l + h * 3, densite=0.15)
        biseau(s, face, CREME_FONCE, CREME_CLAIR)
        for x, y in ((2, 2), (l - 4, 2), (2, h - 4), (l - 4, h - 4)):
            rivet(s, x, y)
        arrondir_coins(s)
        CACHE[cle] = agrandir(s, largeur, hauteur)
    return CACHE[cle]


def bouton(largeur, hauteur, face, ombre):
    # Une touche de bois en relief : bord haut éclairé, bande du bas plus sombre.
    cle = ("bouton", largeur, hauteur, face, ombre)
    if cle not in CACHE:
        s = petite(largeur, hauteur)
        l, h = s.get_size()
        s.fill(CONTOUR)
        veines(s, (1, 1, l - 2, h - 4), face, eclaircir(face, 0.12), assombrir_couleur(face, 0.10),
               l * 3 + h, densite=0.35)
        s.fill(ombre, (1, h - 3, l - 2, 2))
        s.fill(eclaircir(face, 0.35), (1, 1, l - 2, 1))
        s.fill(eclaircir(face, 0.2), (1, 1, 1, h - 4))
        s.fill(assombrir_couleur(face, 0.25), (l - 2, 1, 1, h - 4))
        arrondir_coins(s)
        CACHE[cle] = agrandir(s, largeur, hauteur)
    return CACHE[cle]


def cadre_plateau(largeur, hauteur, marge):
    # Le cadre en bois autour de la grille (largeur x hauteur), avec ses plaques de laiton et ses clous.
    # L'image est plus grande que la grille de la marge, des quatre côtés.
    total_l = largeur + 2 * marge
    total_h = hauteur + 2 * marge
    cle = ("cadre", largeur, hauteur, marge)
    if cle not in CACHE:
        s = petite(total_l, total_h)
        l, h = s.get_size()
        s.fill(CONTOUR)
        veines(s, (1, 1, l - 2, h - 2), BOIS, BOIS_CLAIR, BOIS_FONCE, l * 17)
        biseau(s, (1, 1, l - 2, h - 2), BORD_CLAIR, BORD_FONCE)
        trou = marge // P
        s.fill(CONTOUR, (trou - 1, trou - 1, l - 2 * trou + 2, h - 2 * trou + 2))
        equerre = max(4, trou - 2)
        for x, y in ((2, 2), (l - 2 - equerre, 2), (2, h - 2 - equerre), (l - 2 - equerre, h - 2 - equerre)):
            plaque_laiton(s, x, y, equerre)
        for t in (0.35, 0.65):                         # des clous au milieu des côtés
            rivet(s, round(l * t), 2)
            rivet(s, round(l * t), h - 4)
        for t in (0.35, 0.65):
            rivet(s, 2, round(h * t))
            rivet(s, l - 4, round(h * t))
        arrondir_coins(s)
        CACHE[cle] = agrandir(s, total_l, total_h)
    return CACHE[cle]


def face_plateau(largeur, hauteur):
    # La face du plateau : des planches claires avec des joints, des veines et des clous.
    cle = ("face", largeur, hauteur)
    if cle not in CACHE:
        s = petite(largeur, hauteur)
        l, h = s.get_size()
        hauteur_planche = 12
        numero = 0
        for y in range(0, h, hauteur_planche):
            veines(s, (0, y, l, min(hauteur_planche, h - y)), PLANCHE, PLANCHE_CLAIR, PLANCHE_FONCE, numero * 5 + 1)
            s.fill(PLANCHE_OMBRE, (0, y, l, 1))
            s.fill(CONTOUR, (1 + (numero % 2) * 2, y + 5, 1, 1))
            s.fill(CONTOUR, (l - 2 - (numero % 2) * 2, y + 5, 1, 1))
            numero += 1
        CACHE[cle] = agrandir(s, largeur, hauteur)
    return CACHE[cle]


# ---------- Éléments prêts à poser sur un écran ----------
def dessiner_bouton(surface, zone, texte, survol, principal, taille=20):
    # Un bouton orange (action principale) ou brun (les autres), avec son texte au centre.
    if principal:
        face, face_survol, ombre = BOUTON_PRINCIPAL
    else:
        face, face_survol, ombre = BOUTON_SECONDAIRE
    if survol:
        face = face_survol
    surface.blit(bouton(zone.w, zone.h, face, ombre), zone)
    ecrire(surface, texte, taille, (38, 20, 14), (zone.centerx + 1, zone.centery - 1), True, "center")
    ecrire(surface, texte, taille, TEXTE, (zone.centerx, zone.centery - 2), True, "center")


def dessiner_carte_info(surface, zone, libelle, valeur):
    # Une carte creusée avec un petit libellé et une grosse valeur (comme « Squares visited 1 / 64 »).
    surface.blit(carte(zone.w, zone.h), zone)
    ecrire(surface, libelle, 15, TEXTE_DISCRET, (zone.x + 16, zone.y + 14))
    ecrire(surface, valeur, 28, TEXTE, (zone.x + 16, zone.y + 36), True)
