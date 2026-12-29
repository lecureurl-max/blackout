/* BLACKOUT : fonctionne hors connexion. Version 16e80e06 */
const CACHE='blackout-16e80e06';
const FILES=["./", "index.html", "manifest.webmanifest", "fonts/fonts.css", "vendor/supabase.js", "sb-shim.js", "fonts/3b4c7ebaae.woff2", "fonts/443c7e9243.woff2", "fonts/4f18573e82.woff2", "fonts/6440ee64b9.woff2", "fonts/66cfc06567.woff2", "fonts/b28a985e9c.woff2", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "icons/apple-touch-icon.png", "icons/favicon-32.png", "tapis-fx.js", "sons-cartes.js", "games-bridge.js", "games-online.js", "paysage.css", "games-i18n.js", "pyramide/", "pyramide/index.html", "pyramide/blackout.css", "vagon/", "vagon/index.html", "poker/", "poker/index.html", "pyramide/logo.png", "vagon/logo.png", "poker/logo.png", "pyramide/i18n/bg.js", "pyramide/i18n/cs.js", "pyramide/i18n/da.js", "pyramide/i18n/de.js", "pyramide/i18n/el.js", "pyramide/i18n/en.js", "pyramide/i18n/es.js", "pyramide/i18n/et.js", "pyramide/i18n/fi.js", "pyramide/i18n/ga.js", "pyramide/i18n/hr.js", "pyramide/i18n/hu.js", "pyramide/i18n/it.js", "pyramide/i18n/lt.js", "pyramide/i18n/lv.js", "pyramide/i18n/mt.js", "pyramide/i18n/nl.js", "pyramide/i18n/pl.js", "pyramide/i18n/pt.js", "pyramide/i18n/ro.js", "pyramide/i18n/sk.js", "pyramide/i18n/sl.js", "pyramide/i18n/sv.js", "vagon/i18n/bg.js", "vagon/i18n/cs.js", "vagon/i18n/da.js", "vagon/i18n/de.js", "vagon/i18n/el.js", "vagon/i18n/en.js", "vagon/i18n/es.js", "vagon/i18n/et.js", "vagon/i18n/fi.js", "vagon/i18n/ga.js", "vagon/i18n/hr.js", "vagon/i18n/hu.js", "vagon/i18n/it.js", "vagon/i18n/lt.js", "vagon/i18n/lv.js", "vagon/i18n/mt.js", "vagon/i18n/nl.js", "vagon/i18n/pl.js", "vagon/i18n/pt.js", "vagon/i18n/ro.js", "vagon/i18n/sk.js", "vagon/i18n/sl.js", "vagon/i18n/sv.js", "poker/i18n/bg.js", "poker/i18n/cs.js", "poker/i18n/da.js", "poker/i18n/de.js", "poker/i18n/el.js", "poker/i18n/en.js", "poker/i18n/es.js", "poker/i18n/et.js", "poker/i18n/fi.js", "poker/i18n/ga.js", "poker/i18n/hr.js", "poker/i18n/hu.js", "poker/i18n/it.js", "poker/i18n/lt.js", "poker/i18n/lv.js", "poker/i18n/mt.js", "poker/i18n/nl.js", "poker/i18n/pl.js", "poker/i18n/pt.js", "poker/i18n/ro.js", "poker/i18n/sk.js", "poker/i18n/sl.js", "poker/i18n/sv.js"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==CACHE&&n!=='blackout-musique').map(n=>caches.delete(n)))).then(()=>self.clients.claim()))});
/* réseau d'abord (pour recevoir les mises à jour), cache si pas de connexion */
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  if(new URL(e.request.url).pathname.includes('/musique/')){e.respondWith(musique(e.request));return}
  e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const cp=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cp))}return r})
    /* la page d'accueil ne remplace que les pages : jamais un script ou une image manquante */
    .catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||(e.request.mode==='navigate'?caches.match('index.html'):Response.error()))));
});
/* les morceaux ne changent pas : pris dans le téléphone dès qu'ils y sont */
async function musique(req){
  const c=await caches.open('blackout-musique'),r=await c.match(req.url);if(r)return r;
  const n=await fetch(req.url);if(n.status===200)c.put(req.url,n.clone()).catch(()=>{});return n;
}
