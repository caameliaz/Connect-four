# Chargement des images des personnages (utilisé par gui.py) :
# - les têtes de Jack, du robot et du robot méchant (3 poses chacun : normal, content, triste) ;
# - les pièces rondes (une pièce en métal par personnage).
# Le décor, le bois et les couleurs sont dans theme.py.

import os
import pygame

DOSSIER_ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

# ---------- Les personnages ----------
# fichier : image avec les 3 têtes côte à côte (normal, content, triste) sur fond blanc.
# bloc    : taille d'un « gros pixel » de l'image, en largeur et en hauteur (mesurée). Les dessins de
#           Jack et du robot sont faits de blocs de 9 x 9 et de 6 x 6 pixels. Ceux du robot méchant
#           sont plus fins et pas tout à fait réguliers (environ 4,6 x 4,8).
# piece   : numéro de sa pièce dans l'image pieces.jpeg (de gauche à droite : or, argent, cuivre).
PERSONNAGES = {
    "jack": {"fichier": "jack_tetes.jpeg", "bloc": (9, 9), "piece": 0},
    "robot": {"fichier": "tetes_robot.jpeg", "bloc": (6, 6), "piece": 1},
    "mechant": {"fichier": "mechant_tetes_v2.jpeg", "bloc": (4.6, 4.81), "piece": 2},
}
FICHIER_PIECES = "pieces.jpeg"
BLOC_PIECES = (3.58, 3.58)     # les pièces sont dessinées avec des blocs d'environ 3,6 pixels


# =====================================================================
#  Têtes et pièces
# =====================================================================

def est_blanc(couleur):
    # Vrai si la couleur est (presque) blanche : c'est le fond de l'image.
    return couleur.r > 225 and couleur.g > 225 and couleur.b > 225


def ramener_a_la_grille(image, bloc_x, bloc_y):
    # Les images sont des dessins en gros pixels (des blocs de même couleur). On garde un seul pixel
    # par bloc (celui du milieu) : on obtient le dessin « vrai », petit et net, sans aucun flou.
    largeur = int(image.get_width() / bloc_x)
    hauteur = int(image.get_height() / bloc_y)
    petit = pygame.Surface((largeur, hauteur), pygame.SRCALPHA)
    for y in range(hauteur):
        for x in range(largeur):
            petit.set_at((x, y), image.get_at((int((x + 0.5) * bloc_x), int((y + 0.5) * bloc_y))))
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
        if fin - debut < largeur // 20:
            continue                      # une tache isolée, pas une tête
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
    # Charge l'image du personnage et retourne ses 3 têtes (normal, content, triste),
    # petites et nettes, sur fond transparent.
    infos = PERSONNAGES[cle]
    image = pygame.image.load(os.path.join(DOSSIER_ASSETS, infos["fichier"])).convert()
    petit = ramener_a_la_grille(image, infos["bloc"][0], infos["bloc"][1])
    enlever_fond_blanc(petit)
    return decouper_tetes(petit)


def redimensionner(image, largeur, hauteur):
    # Change la taille d'une image SANS aucun lissage : les pixels restent des carrés nets.
    return pygame.transform.scale(image, (largeur, hauteur))


def tete_a_hauteur(image, hauteur):
    largeur = int(image.get_width() * hauteur / image.get_height())
    return redimensionner(image, largeur, hauteur)


# Une version grisée d'une image (pour le personnage qui n'a pas la main).
def assombrir(image, force):
    # Une copie plus sombre et plus grise de l'image (pour celui qui n'a pas la main), transparence gardée.
    copie = pygame.transform.grayscale(image)
    copie.fill((force, force, force), special_flags=pygame.BLEND_RGB_MULT)
    return copie


def charger_pieces():
    # Charge l'image des 3 pièces (or, argent, cuivre) : petites et nettes, sur fond transparent.
    image = pygame.image.load(os.path.join(DOSSIER_ASSETS, FICHIER_PIECES)).convert()
    petit = ramener_a_la_grille(image, BLOC_PIECES[0], BLOC_PIECES[1])
    enlever_fond_blanc(petit)
    return decouper_tetes(petit)


def piece_a_taille(image, diametre):
    # La pièce agrandie ou réduite à la taille voulue, sans lissage.
    return redimensionner(image, diametre, diametre)
