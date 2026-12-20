/* BLACKOUT : fonctionne hors connexion. Version 0774e7bd */
const CACHE='blackout-0774e7bd';
const FILES=["./", "index.html", "manifest.webmanifest", "fonts/fonts.css", "vendor/supabase.js", "sb-shim.js", "fonts/3b4c7ebaae.woff2", "fonts/443c7e9243.woff2", "fonts/4f18573e82.woff2", "fonts/6440ee64b9.woff2", "fonts/66cfc06567.woff2", "fonts/b28a985e9c.woff2", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "icons/apple-touch-icon.png", "icons/favicon-32.png", "games-bridge.js", "games-i18n.js", "pyramide/", "pyramide/index.html", "pyramide/blackout.css", "vagon/", "vagon/index.html", "vagon/lib/peerjs.min.js", "pyramide/logo.png", "vagon/logo.png"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim()))});
/* réseau d'abord (pour recevoir les mises à jour), cache si pas de connexion */
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{const cp=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('index.html'))));
});
