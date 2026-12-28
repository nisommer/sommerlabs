"""Images de la page Perspective, à partir des captures du simulateur (lieux publics seulement).

Les captures viennent de l'atelier « site » du Mac (outils/mac/atelier.sh du dépôt de l'app) :
écrans entiers de 1206 × 2622 px. On coupe le bas (ligne de version, boutons), on recadre et on réduit.

    python3 outils/images_perspective.py <dossier des captures> [fr|en]

En anglais, les fichiers prennent le suffixe -en ; une capture absente est sautée.
"""
import sys
from pathlib import Path

from PIL import Image

SORTIE = Path(__file__).resolve().parent.parent / "perspective" / "images"
DEMO = ["0", "0.12", "0.25", "0.37", "0.5", "0.62", "0.75", "0.87", "1"]


def charger(chemin, bas=0.935):
    im = Image.open(chemin).convert("RGB")
    return im.crop((0, 0, im.width, int(im.height * bas)))


def proportion(im, y0, r):
    """Recadre toute la largeur à la proportion largeur / hauteur r, à partir de la fraction y0."""
    w = im.width
    h = int(w / r)
    top = int(im.height * y0)
    return im.crop((0, top, w, top + h))


def bande(im, y0, y1):
    return im.crop((0, int(im.height * y0), im.width, int(im.height * y1)))


def enregistrer(im, nom, largeur, qualite=80):
    im = im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS)
    im.save(SORTIE / nom, quality=qualite, optimize=True, progressive=True)
    print(nom, im.size, (SORTIE / nom).stat().st_size // 1024, "ko")


def main():
    src = Path(sys.argv[1])
    langue = sys.argv[2] if len(sys.argv) > 2 else "fr"
    s = "" if langue == "fr" else "-en"
    c = lambda nom: src / nom.format(l=langue)
    travaux = [
        # (capture, fichier, transformation, largeur)
        ("d-gorner-0-{l}.png", "perspective-accueil", lambda p: charger(p), 600),
        ("h-niesen-sol-{l}.png", "perspective-alignement", lambda p: proportion(charger(p), 0.4, 1206 / 820), 900),
        # Survol au-dessus de l'Oberland bernois depuis le Gurten, sans zone orange ni cercles (choisi le 2/12)
        ("s1-gurten-b20-{l}.png", "perspective-survol-massif", lambda p: charger(p).crop((0, 460, 1206, 1280)), 900),
        # Le Cervin vu du ciel, zone orange allumée (-lieu gornergrat -t 0.62 -showVisibleArea true -showVisibleAreaAway true)
        ("zone-{l}.png", "perspective-zone", lambda p: bande(charger(p, 1.0), 0.22, 0.845), 700),
        ("h-gurten-sol-{l}.png", "perspective-camera", lambda p: charger(p), 600),
        ("h-chasseral-sol-{l}.png", "perspective-photo", lambda p: charger(p), 600),
        # La lumière de l'heure au Gornergrat (-terrainLight hour -terrainLightHour 0.10, 0.50, 0.87)
        ("lumiere-008-{l}.png", "perspective-lumiere-matin", lambda p: charger(p), 600),
        ("lumiere-050-{l}.png", "perspective-lumiere-midi", lambda p: charger(p), 600),
        ("lumiere-087-{l}.png", "perspective-lumiere-soir", lambda p: charger(p), 600),
    ]
    # Démo « Du sol au survol » : 9 hauteurs au Gornergrat, du sol (0) au survol (1)
    for i, t in enumerate(DEMO):
        travaux.append((f"d-gorner-{t}-{{l}}.png", f"perspective-demo-{i}", lambda p: charger(p), 600))
    for capture, nom, f, largeur in travaux:
        chemin = c(capture.replace("{l}j", "hj" if langue == "fr" else "ej").replace("{l}m", "hm" if langue == "fr" else "em"))
        if not chemin.exists():
            print("absente :", chemin.name)
            continue
        enregistrer(f(chemin), f"{nom}{s}.jpg", largeur)


if __name__ == "__main__":
    main()
