# BLACKOUT

Le blackjack des soirées entre potes.

Jouer : https://lecureurl-max.github.io/blackout/

- Les fichiers à la racine sont l’appli (site + installation sur l’écran d’accueil).
- `source/` contient le code du jeu et les outils pour reconstruire l’appli (`python3 source/tools/build_app.py`).
- `native/` : l’appli iOS pour l’App Store (Capacitor). Les étapes sont dans `native/README.md`.

## Prototype : Tête en l'air (`devine/`)

Nouveau jeu (nom provisoire) : téléphone sur le front, les autres font deviner le mot, 1 minute par manche.
Pencher vers le bas = trouvé, vers le haut = passe. Tout est dans `devine/index.html`.
