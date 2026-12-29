# Sommer Labs

Site statique de Sommer Labs (https://sommerlabs.ch), servi par GitHub Pages depuis la racine de la branche `main`.

- `index.html`, `en/`, `de/` : accueil public en français, anglais et allemand (Perspective seulement ; la page des appareils reste protégée par mot de passe et n'est pas liée)
- `perspective/` : page de l'app Perspective en français, anglais, allemand et italien, générée par `outils/page_perspective.py` (images dans `perspective/images/`) et sa politique de confidentialité
- `perspective/voir/` : page que touche un lien vers un point de vue (`/perspective/voir/#at=46.5062,6.6262&name=Lausanne`) ; elle ouvre l’app à cet endroit. Le lieu est après le « # » : il n’est envoyé à aucun serveur
- `appareils/` : page du Compagnon de table, avec le modèle 3D en forme d'onigiri (`appareils/modeles/onigiri.glb` pour le navigateur, `onigiri.usdz` pour la réalité augmentée sur iPhone et iPad) et la vignette de l'accueil (`appareils/images/onigiri-vignette.png`)
- `assets/model-viewer.min.js` : [model-viewer](https://modelviewer.dev) 4.3.1, servi depuis le site (licence BSD dans `assets/model-viewer-LICENSE.txt`)
- `outils/maquette_onigiri.py` : génère les deux fichiers du modèle 3D d'après les cotes de la maquette Onigiri (`pip install trimesh numpy scipy shapely mapbox_earcut usd-core`, puis `cd outils && python3 maquette_onigiri.py`) ; il reprend les fonctions d'export de `outils/maquette_appareil.py` (première maquette, retirée de la page)
- `style.css` : styles communs (clair et sombre)
- `CNAME` : domaine personnalisé pour GitHub Pages
