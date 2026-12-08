#!/bin/sh
# Xcode Cloud : installe Node et Capacitor, puis prépare le jeu dans l'appli iOS.
set -e
brew install node
cd "$CI_PRIMARY_REPOSITORY_PATH"
npm ci
npm run www
npx cap sync ios
