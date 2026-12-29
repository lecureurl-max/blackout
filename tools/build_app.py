"""Fabrique la version appli (PWA) de BLACKOUT dans le dossier app/ à partir de index.html.
Relancer après chaque changement du jeu :  python3 tools/build_app.py"""
import os, re, json, hashlib, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'index.html')
OUT = os.path.join(ROOT, 'app')
os.makedirs(os.path.join(OUT, 'fonts'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'icons'), exist_ok=True)

s = open(SRC, encoding='utf-8').read()

# 1. polices hébergées avec l'appli (marche hors connexion)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
css_url = 'https://fonts.googleapis.com/css2?family=Rubik+Mono+One&family=Manrope:wght@400;600;800&display=swap'
fonts_css_path = os.path.join(OUT, 'fonts', 'fonts.css')
try:
    css = urllib.request.urlopen(urllib.request.Request(css_url, headers={'User-Agent': UA}), timeout=20).read().decode()
    blocks = re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})', css, re.S)
    keep = []
    for subset, block in blocks:
        if subset not in ('latin', 'latin-ext'):
            continue
        url = re.search(r'url\((https://[^)]+)\)', block).group(1)
        name = hashlib.md5(url.encode()).hexdigest()[:10] + '.woff2'
        dst = os.path.join(OUT, 'fonts', name)
        if not os.path.exists(dst):
            open(dst, 'wb').write(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=20).read())
        keep.append(block.replace(url, name))
    open(fonts_css_path, 'w').write('\n'.join(keep) + '\n')
except Exception as e:
    if not os.path.exists(fonts_css_path):
        raise
    print('polices : on garde la version déjà téléchargée', e)

s = re.sub(r'<link rel="preconnect"[^>]*>\s*', '', s)
s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>', '<link rel="stylesheet" href="fonts/fonts.css">', s)
s = s.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')

# 2. textes : dans l'appli, le mode en ligne, le classement et la sauvegarde passent par Supabase (tools/sb-shim.js)
def rep(a, b):
    global s
    if a in s:
        s = s.replace(a, b)
    else:
        print('texte introuvable (à vérifier) :', a[:60])
rep('Le jeu en ligne n’est pas disponible ici. Ouvre BLACKOUT dans claude.ai, connecté à ton compte.',
    'Connexion impossible. Vérifie ta connexion internet et réessaie.')
rep('Le classement en ligne n’est pas disponible ici. Ouvre BLACKOUT dans claude.ai, connecté à ton compte.',
    'Le classement a besoin d’une connexion internet. Réessaie quand tu es connecté.')
rep('avec BLACKOUT ouvert dans claude.ai', 'avec l’appli BLACKOUT')
rep('sur un autre téléphone, ou entre l’appli et claude.ai.', 'sur un autre téléphone.')

# 3. document complet avec manifeste, icônes et service worker
title_end = s.index('</title>') + len('</title>')
head_extra = '''
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0f0a1d">
<meta name="description" content="Le blackjack des soirées entre potes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="BLACKOUT">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<style>html,body{margin:0;color-scheme:dark;-webkit-tap-highlight-color:transparent;overscroll-behavior:none}body{font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>'''
sw = '''
<script>/* mise à jour automatique : on vérifie à chaque retour dans l'appli, et on recharge dès qu'on n'est pas en pleine partie */
if('serviceWorker' in navigator)addEventListener('load',()=>{const had=!!navigator.serviceWorker.controller;let upd=false;
  navigator.serviceWorker.register('sw.js').then(r=>{const chk=()=>{try{r.update()}catch(e){}};document.addEventListener('visibilitychange',()=>{if(!document.hidden)chk()});setInterval(chk,15*60000)}).catch(()=>{});
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(had)upd=true});
  setInterval(()=>{if(!upd)return;const calm=['setup','shop','collection','profile','rules','rank','social','ach'].includes(S.phase)&&!(typeof NET!=='undefined'&&NET.on)&&!document.querySelector('input:focus,textarea:focus');if(calm){upd=false;location.reload()}},2000)});</script>'''
s = '<!doctype html>\n<html lang="fr">\n<head>\n' + s[:title_end] + head_extra + s[title_end:]
# polices et styles du jeu restent dans le head, le reste va dans le body
body_start = s.index('</style>', s.index('<style>\n/* Layout')) + len('</style>')
# en plein écran sur téléphone, le haut passe sous l'heure et la batterie : on décale le contenu
s = s[:body_start] + '\n<style>.app{padding-top:calc(16px + env(safe-area-inset-top,0px));padding-bottom:calc(24px + env(safe-area-inset-bottom,0px))}.hm-spacer{height:calc(92px + env(safe-area-inset-bottom,0px))}.hm-tabbar{padding-bottom:calc(8px + env(safe-area-inset-bottom,0px))}body::before{content:"";position:fixed;left:0;right:0;top:0;height:calc(env(safe-area-inset-top,0px) + 8px);background:linear-gradient(rgba(15,10,29,.78),rgba(15,10,29,0));z-index:80;pointer-events:none}</style>' + s[body_start:]
body_start = s.index('</style>', body_start + 10) + len('</style>')
s = s[:body_start] + '\n</head>\n<body>\n<script src="tapis-fx.js"></script>\n<script src="sons-cartes.js"></script>\n<script src="vendor/supabase.js"></script>\n<script src="sb-shim.js"></script>\n<script src="games-online.js"></script>\n' + s[body_start:] + sw + '\n<link rel="stylesheet" href="paysage.css">\n</body>\n</html>\n'
import shutil
os.makedirs(os.path.join(OUT, 'vendor'), exist_ok=True)
shutil.copy(os.path.join(ROOT, 'tools', 'vendor', 'supabase.js'), os.path.join(OUT, 'vendor', 'supabase.js'))
shutil.copy(os.path.join(ROOT, 'tools', 'sb-shim.js'), os.path.join(OUT, 'sb-shim.js'))
shutil.copy(os.path.join(ROOT, 'tools', 'tapis-fx.js'), os.path.join(OUT, 'tapis-fx.js'))
shutil.copy(os.path.join(ROOT, 'tools', 'sons-cartes.js'), os.path.join(OUT, 'sons-cartes.js'))
shutil.copy(os.path.join(ROOT, 'tools', 'privacy.html'), os.path.join(OUT, 'privacy.html'))
# autres jeux de l'appli : Pyramide, Le Vagon et Poker, chacun dans son dossier, + le pont profil/collection
shutil.copy(os.path.join(ROOT, 'tools', 'games-bridge.js'), os.path.join(OUT, 'games-bridge.js'))
shutil.copy(os.path.join(ROOT, 'tools', 'games-online.js'), os.path.join(OUT, 'games-online.js'))
shutil.copy(os.path.join(ROOT, 'tools', 'paysage.css'), os.path.join(OUT, 'paysage.css'))
shutil.copy(os.path.join(ROOT, 'tools', 'games-i18n.js'), os.path.join(OUT, 'games-i18n.js'))
import subprocess, sys
subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'i18n', 'build_games.py')], check=True)
shutil.rmtree(os.path.join(OUT, 'musique'), ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'tools', 'musique'), os.path.join(OUT, 'musique'))
for g in ('pyramide', 'vagon', 'poker'):
    shutil.rmtree(os.path.join(OUT, g), ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, 'tools', 'games', g), os.path.join(OUT, g))
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(s)

# 4. manifeste
manifest = {
    'name': 'BLACKOUT', 'short_name': 'BLACKOUT', 'description': 'Le blackjack des soirées entre potes',
    'lang': 'fr', 'start_url': './', 'scope': './', 'display': 'standalone', 'orientation': 'any',
    'background_color': '#0f0a1d', 'theme_color': '#0f0a1d',
    'icons': [
        {'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
        {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
        {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
    ],
}
open(os.path.join(OUT, 'manifest.webmanifest'), 'w').write(json.dumps(manifest, ensure_ascii=False, indent=2))

# 5. service worker : tout est mis en cache, la version change à chaque build
files = ['./', 'index.html', 'manifest.webmanifest', 'fonts/fonts.css', 'vendor/supabase.js', 'sb-shim.js'] + \
        ['fonts/' + f for f in sorted(os.listdir(os.path.join(OUT, 'fonts'))) if f.endswith('.woff2')] + \
        ['icons/' + f for f in ['icon-192.png', 'icon-512.png', 'maskable-512.png', 'apple-touch-icon.png', 'favicon-32.png']] + \
        ['tapis-fx.js', 'sons-cartes.js', 'games-bridge.js', 'games-online.js', 'paysage.css', 'games-i18n.js', 'pyramide/', 'pyramide/index.html', 'pyramide/blackout.css', 'vagon/', 'vagon/index.html', 'poker/', 'poker/index.html', 'pyramide/logo.png', 'vagon/logo.png', 'poker/logo.png'] + \
        [g + '/i18n/' + f for g in ('pyramide', 'vagon', 'poker') for f in sorted(os.listdir(os.path.join(OUT, g, 'i18n')))]  # traductions des jeux, pour jouer sans connexion
_games = ''.join(open(os.path.join(OUT, f), encoding='utf-8').read() for f in ['games-bridge.js', 'games-online.js', 'paysage.css', 'pyramide/index.html', 'pyramide/blackout.css', 'vagon/index.html', 'poker/index.html'])
_games += ''.join(hashlib.md5(open(os.path.join(OUT, f), 'rb').read()).hexdigest() for f in ['pyramide/logo.png', 'vagon/logo.png', 'poker/logo.png'])
ver = hashlib.md5((s + open(os.path.join(ROOT, 'tools', 'sb-shim.js')).read() + open(os.path.join(ROOT, 'tools', 'tapis-fx.js'), encoding='utf-8').read() + open(os.path.join(ROOT, 'tools', 'sons-cartes.js'), encoding='utf-8').read() + _games).encode()).hexdigest()[:8]
open(os.path.join(OUT, 'sw.js'), 'w').write(f'''/* BLACKOUT : fonctionne hors connexion. Version {ver} */
const CACHE='blackout-{ver}';
const FILES={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==CACHE&&n!=='blackout-musique').map(n=>caches.delete(n)))).then(()=>self.clients.claim()))}});
/* réseau d'abord (pour recevoir les mises à jour), cache si pas de connexion */
self.addEventListener('fetch',e=>{{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  if(new URL(e.request.url).pathname.includes('/musique/')){{e.respondWith(musique(e.request));return}}
  e.respondWith(fetch(e.request,{{cache:'no-cache'}}).then(r=>{{if(r.ok){{const cp=r.clone();caches.open(CACHE).then(c=>c.put(e.request,cp))}}return r}})
    /* la page d'accueil ne remplace que les pages : jamais un script ou une image manquante */
    .catch(()=>caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||(e.request.mode==='navigate'?caches.match('index.html'):Response.error()))));
}});
/* les morceaux ne changent pas : pris dans le téléphone dès qu'ils y sont */
async function musique(req){{
  const c=await caches.open('blackout-musique'),r=await c.match(req.url);if(r)return r;
  const n=await fetch(req.url);if(n.status===200)c.put(req.url,n.clone()).catch(()=>{{}});return n;
}}
''')
print('appli construite dans', OUT, '· version', ver)
