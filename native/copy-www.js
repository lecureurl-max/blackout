// Copie les fichiers de l'appli (racine du dépôt) dans www/, le dossier que Capacitor met dans l'appli iOS.
const fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..'),out=path.join(root,'www');
fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
for(const f of ['index.html','manifest.webmanifest','sb-shim.js','sw.js','privacy.html','games-bridge.js','games-i18n.js','games-online.js','paysage.css','tapis-fx.js','sons-cartes.js','fonts','icons','vendor','pyramide','vagon','poker','musique']){
  const src=path.join(root,f);if(fs.existsSync(src))fs.cpSync(src,path.join(out,f),{recursive:true});
}
console.log('www prêt');
