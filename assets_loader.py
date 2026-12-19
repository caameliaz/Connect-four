import os
import pygame

DOSSIER_ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

PERSONNAGES = {
    "jack": {"fichier": "jack_tetes.jpeg", "bloc": (9, 9), "piece": 0},
    "robot": {"fichier": "tetes_robot.jpeg", "bloc": (6, 6), "piece": 1},
    "mechant": {"fichier": "mechant_tetes_v2.jpeg", "bloc": (4.6, 4.81), "piece": 2},
}
FICHIER_PIECES = "pieces.jpeg"
BLOC_PIECES = (3.58, 3.58)


def est_blanc(couleur):
    return couleur.r > 225 and couleur.g > 225 and couleur.b > 225


def ramener_a_la_grille(image, bloc_x, bloc_y):
    largeur = int(image.get_width() / bloc_x)
    hauteur = int(image.get_height() / bloc_y)
    petit = pygame.Surface((largeur, hauteur), pygame.SRCALPHA)
    for y in range(hauteur):
        for x in range(largeur):
            petit.set_at((x, y), image.get_at((int((x + 0.5) * bloc_x), int((y + 0.5) * bloc_y))))
    return petit


def enlever_fond_blanc(image):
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
        if fin - debut < largeur // 20:
            continue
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


def charger_tetes(cle):
    infos = PERSONNAGES[cle]
    image = pygame.image.load(os.path.join(DOSSIER_ASSETS, infos["fichier"])).convert()
    petit = ramener_a_la_grille(image, infos["bloc"][0], infos["bloc"][1])
    enlever_fond_blanc(petit)
    return decouper_tetes(petit)


def redimensionner(image, largeur, hauteur):
    return pygame.transform.scale(image, (largeur, hauteur))


def tete_a_hauteur(image, hauteur):
    largeur = int(image.get_width() * hauteur / image.get_height())
    return redimensionner(image, largeur, hauteur)


def assombrir(image, force):
    copie = pygame.transform.grayscale(image)
    copie.fill((force, force, force), special_flags=pygame.BLEND_RGB_MULT)
    return copie


def charger_pieces():
    image = pygame.image.load(os.path.join(DOSSIER_ASSETS, FICHIER_PIECES)).convert()
    petit = ramener_a_la_grille(image, BLOC_PIECES[0], BLOC_PIECES[1])
    enlever_fond_blanc(petit)
    return decouper_tetes(petit)


def piece_a_taille(image, diametre):
    return redimensionner(image, diametre, diametre)
