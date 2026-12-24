"""Fabrique sons-cartes.js à partir des mp3 (à côté de ce fichier). Sons : Kenney « Casino Audio », CC0 (License.txt)."""
import base64, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FAMILLES = {'glisse': 4, 'pose': 3, 'retourne': 2, 'jeton': 3, 'jetons': 2, 'melange': 1, 'eventail': 1, 'paquet': 1}
data = {}
for nom, n in FAMILLES.items():
    noms = [f'{nom}{i}' for i in range(1, n + 1)] if n > 1 or os.path.exists(os.path.join(HERE, 'mp3', nom + '1.mp3')) else [nom]
    data[nom] = [base64.b64encode(open(os.path.join(HERE, 'mp3', x + '.mp3'), 'rb').read()).decode() for x in noms]
JS = """/* Bruits de cartes et de jetons, partagés par les 4 jeux. Fichier généré.
   Enregistrements : « Casino Audio » de Kenney (kenney.nl), licence Creative Commons Zero (domaine public). */
(function(){
if(window.CARTES)return;
var DATA=__DATA__;
var prets={},buf={},dernier={};
function octets(s){var b=atob(s),a=new Uint8Array(b.length);for(var i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a.buffer}
/* les bruits de distribution partent à l'attaque : on saute le silence du début de l'enregistrement */
function attaque(b){var d=b.getChannelData(0),m=0,i;for(i=0;i<d.length;i++)if(Math.abs(d[i])>m)m=Math.abs(d[i]);
  for(i=0;i<d.length;i++)if(Math.abs(d[i])>m*.15)break;return Math.max(0,i/b.sampleRate-.008)}
function charger(ctx,nom){
  if(!prets[nom]){buf[nom]=[];prets[nom]=Promise.all(DATA[nom].map(function(s,i){
    return new Promise(function(ok){ctx.decodeAudioData(octets(s),function(b){if(/^(glisse|pose|retourne|jeton)$/.test(nom))b.attaque=attaque(b);buf[nom][i]=b;ok()},function(){ok()})})}))}
  return prets[nom]}
/* joue un bruit dans le contexte audio du jeu ; delai en secondes, vol de 0 à 1, sortie facultative */
function jouer(ctx,nom,delai,vol,sortie){
  if(!ctx||!DATA[nom])return;
  var quand=ctx.currentTime+(delai||0);
  function lancer(){
    var l=buf[nom].filter(Boolean);if(!l.length)return;
    var i=(Math.random()*l.length)|0;if(l.length>1&&i===dernier[nom])i=(i+1)%l.length;dernier[nom]=i;
    var s=ctx.createBufferSource(),g=ctx.createGain();s.buffer=l[i];
    s.playbackRate.value=.95+Math.random()*.1; /* jamais deux fois exactement le même bruit */
    g.gain.value=vol==null?.7:vol;s.connect(g);g.connect(sortie||ctx.destination);
    s.start(Math.max(quand,ctx.currentTime),l[i].attaque||0)}
  if(buf[nom]&&buf[nom].filter(Boolean).length===DATA[nom].length)lancer();
  else charger(ctx,nom).then(function(){if(ctx.currentTime-quand<.25)lancer()})}
window.CARTES={jouer:jouer,precharger:function(ctx){for(var n in DATA)charger(ctx,n)},noms:Object.keys(DATA)};
})();
"""
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'sons-cartes.js')
open(out, 'w', encoding='utf-8').write(JS.replace('__DATA__', json.dumps(data, separators=(',', ':'))))
print(os.path.basename(out), os.path.getsize(out) // 1024, 'Ko')
