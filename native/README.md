# BLACKOUT sur l’App Store

L’appli iOS est un projet **Capacitor** : le jeu (les fichiers à la racine du dépôt) est mis dans une vraie appli iPhone.

- Identifiant de l’appli (Bundle ID) : `io.github.lecureurlmax.blackout`
- iPhone uniquement, en mode portrait, iOS 16 minimum

## Une seule fois sur le Mac

1. Installer **Xcode** (Mac App Store), l’ouvrir une fois et accepter les composants.
2. Installer **Node.js 24 LTS** depuis https://nodejs.org.
3. Récupérer le projet : `git clone https://github.com/lecureurl-max/blackout.git`, puis `cd blackout`.
4. Installer les outils : `npm install`

## À chaque nouvelle version

```
npm run ios
```

Cette commande copie le jeu dans l’appli, met le projet à jour et ouvre Xcode.

Dans Xcode :
1. Cliquer sur **App** (en haut à gauche), onglet **Signing & Capabilities**, choisir ton **Team** (ton compte développeur).
2. Avant chaque envoi, augmenter **Build** de 1 dans l’onglet **General** (et **Version** pour une nouvelle version publique).
3. Tester : brancher l’iPhone, le choisir en haut, bouton ▶.
4. Envoyer : choisir **Any iOS Device (arm64)**, puis **Product → Archive**, puis **Distribute App → App Store Connect**.

## Côté serveur (une seule fois)

Coller le contenu de `tools/supabase-delete.sql` dans Supabase → SQL Editor → New query → Run.
Sans ça, le bouton « Supprimer mon compte » affiche une erreur.

## Liens pour la fiche App Store

- Politique de confidentialité : https://lecureurl-max.github.io/blackout/privacy.html
- Assistance : https://github.com/lecureurl-max/blackout/issues
