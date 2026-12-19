import random
import pygame

LARGEUR = 1060
HAUTEUR = 730
P = 3

FOND = (28, 18, 14)
CONTOUR = (30, 15, 11)
TEXTE = (250, 238, 205)
TEXTE_DISCRET = (222, 194, 156)
OR = (255, 205, 80)

BOIS = (108, 67, 48)
BOIS_CLAIR = (132, 84, 58)
BOIS_FONCE = (82, 48, 36)
BORD_CLAIR = (158, 104, 70)
BORD_FONCE = (60, 32, 27)
CREUX = (62, 30, 19)
CREUX_FONCE = (40, 18, 12)
CREUX_CLAIR = (88, 50, 35)
CARTE = (56, 32, 22)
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
ARRIERE_PLATEAU = (34, 22, 14)
HALO = (88, 50, 35)

BOUTON_PRINCIPAL = ((222, 156, 62), (240, 176, 84), (140, 84, 34))
BOUTON_SECONDAIRE = ((158, 100, 62), (178, 118, 76), (96, 56, 36))

POLICES = {}


def police(taille, gras=False):
    cle = (taille, gras)
    if cle not in POLICES:
        POLICES[cle] = pygame.font.SysFont("segoeui,helveticaneue,arial", taille, bold=gras)
    return POLICES[cle]


def ecrire(surface, texte, taille, couleur, position, gras=False, ancre="topleft"):
    image = police(taille, gras).render(texte, True, couleur)
    rect = image.get_rect(**{ancre: position})
    surface.blit(image, rect)
    return rect


CACHE = {}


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


def panneau(largeur, hauteur):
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
        for t in (0.35, 0.65):
            rivet(s, round(l * t), 2)
            rivet(s, round(l * t), h - 4)
        for t in (0.35, 0.65):
            rivet(s, 2, round(h * t))
            rivet(s, l - 4, round(h * t))
        arrondir_coins(s)
        CACHE[cle] = agrandir(s, total_l, total_h)
    return CACHE[cle]


def face_plateau(largeur, hauteur):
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


def dessiner_bouton(surface, zone, texte, survol, principal, taille=20):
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
    surface.blit(carte(zone.w, zone.h), zone)
    ecrire(surface, libelle, 15, TEXTE_DISCRET, (zone.x + 16, zone.y + 14))
    ecrire(surface, valeur, 28, TEXTE, (zone.x + 16, zone.y + 36), True)
