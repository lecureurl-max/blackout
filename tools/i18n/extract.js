// Extrait les textes français du jeu -> keys.json (exacts + motifs {0})
const fs=require('fs'),acorn=require('acorn'),walk=require('acorn-walk');
// usage : node extract.js keys.json page1.html [page2.html…]  -> ajoute les nouveaux textes à la fin de keys.json (ordre stable)
const MASTER=process.argv[2],FILES=process.argv.slice(3);
let js='';
const H0='\u0001',H1='\u0002';
const ENT={'&nbsp;':' ','&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&#39;':"'",'&rsquo;':'’','&hellip;':'…','&middot;':'·','&times;':'×','&laquo;':'«','&raquo;':'»','&thinsp;':' ','&#8239;':' '};
const dec=s=>s.replace(/&[a-z#0-9]+;/gi,m=>ENT[m]!=null?ENT[m]:m);
const out=new Map(); // key -> {n, ctx}
let ast;
const consumed=new Set();
function partsOf(n){ // -> array of strings or {h:true}
  if(n.type==='Literal'&&typeof n.value==='string')return[n.value];
  if(n.type==='TemplateLiteral'){const r=[];n.quasis.forEach((q,i)=>{r.push(q.value.cooked);if(i<n.expressions.length)r.push({h:1})});return r}
  if(n.type==='BinaryExpression'&&n.operator==='+'&&isStr(n))return[...partsOf(n.left),...partsOf(n.right)];
  return[{h:1}];
}
function isStr(n){
  if(n.type==='Literal'&&typeof n.value==='string')return true;
  if(n.type==='TemplateLiteral')return true;
  if(n.type==='BinaryExpression'&&n.operator==='+')return isStr(n.left)||isStr(n.right);
  return false;
}
function markChildren(n){ if(n.type==='BinaryExpression'){[n.left,n.right].forEach(c=>{if(c.type==='Literal'||c.type==='TemplateLiteral'||c.type==='BinaryExpression'){consumed.add(c);markChildren(c)}})}}
const LET=/[A-Za-zÀ-ÿŒœ]/;
function add(k,ctx){
  k=k.replace(/\s+/g,' ').trim();
  if(!k)return;
  const stat=k.replace(/\{\d+\}/g,'');
  if(!LET.test(stat))return;
  if(/^\{\d+\}$/.test(k))return;
  const e=out.get(k);if(e)e.n++;else out.set(k,{n:1,ctx});
}
function units(parts,ctx,isLiteralOnly){
  let s='',h=0;
  for(const p of parts){if(typeof p==='string')s+=p;else s+=H0+(h++)+H1}
  const hasTag=/<\/?[a-zA-Z][^>]*>/.test(s.replace(new RegExp(H0+'\\d+'+H1,'g'),'x'));
  if(!hasTag){
    if(isLiteralOnly&&!looksText(s))return;
    pushRun(s,ctx);return;
  }
  // tokenize
  const re=/<(\/?)([a-zA-Z][\w-]*)((?:[^>"']|"[^"]*"|'[^']*')*)>/g;
  let last=0,m,skip=0;
  while((m=re.exec(s))){
    const txt=s.slice(last,m.index);
    if(!skip)pushRun(txt,ctx);
    const tag=m[2].toLowerCase();
    if(tag==='style'||tag==='script')skip=m[1]?0:1;
    const attrs=m[3];
    attrs.replace(/\b(aria-label|title|placeholder|alt|data-tip)\s*=\s*("([^"]*)"|'([^']*)')/g,(x,n,y,v1,v2)=>{pushRun(v1!=null?v1:v2,ctx)});
    last=re.lastIndex;
  }
  pushRun(s.slice(last),ctx);
}
function pushRun(t,ctx){
  t=dec(t);
  // runs may start/end inside a tag fragment (partial html): drop leftovers like 'class="x">'
  if(/^[^<]*>/.test(t)&&/=["']/.test(t.split('>')[0]))t=t.slice(t.indexOf('>')+1);
  if(/<[a-zA-Z/][^>]*$/.test(t))t=t.slice(0,t.search(/<[a-zA-Z/][^>]*$/));
  let i=0;const map={};
  const k=t.replace(new RegExp(H0+'(\\d+)'+H1,'g'),(x,d)=>{if(!(d in map))map[d]=i++;return'{'+map[d]+'}'});
  add(k,ctx);
}
function looksText(s){
  const st=s.replace(new RegExp(H0+'\\d+'+H1,'g'),'');
  if(!LET.test(st))return false;
  if(/[À-ÿŒœ’]/.test(st))return true;
  if(/^[a-z0-9_$.#:\-\[\]=*>~+ ,()'"%/]+$/.test(st.trim()))return false; // code/class lists
  if(/^[a-z]+[A-Z]\w*$/.test(st.trim()))return false; // camelCase
  if(/^(https?:|\/|\.|#|data:|blob:)/.test(st.trim()))return false;
  if(/[{};]|=>|\\n/.test(st)&&!/ /.test(st))return false;
  if(/^[A-Z0-9_]+$/.test(st.trim())&&st.trim().length<4)return false;
  return /^[A-ZÀ-Ý¡¿!?«“"'(✓✕+\-–—•·…🎁👑🍺🥤⚡🔥 \p{Extended_Pictographic}]/u.test(st.trim())||/ [a-zà-ÿ]/.test(st);
}
function ctxOf(n){return js.slice(Math.max(0,n.start-60),Math.min(js.length,n.end+20)).replace(/\s+/g,' ')}
for(const F of FILES){const html=fs.readFileSync(F,'utf8');const re=/<script>([\s\S]*?)<\/script>/g;let m;while((m=re.exec(html))){js=m[1];ast=acorn.parse(js,{ecmaVersion:'latest',sourceType:'script'});
const inPlus=(anc)=>{const p=anc[anc.length-2];return p&&p.type==='BinaryExpression'&&p.operator==='+'&&isStr(p)};
walk.fullAncestor(ast,(n,st,anc)=>{
  const isS=(n.type==='BinaryExpression'&&n.operator==='+'&&isStr(n))||n.type==='TemplateLiteral'||(n.type==='Literal'&&typeof n.value==='string');
  if(!isS)return;
  if(inPlus(anc))return; // part of a bigger concatenation
  if(n.type==='Literal')units([n.value],ctxOf(n),true);
  else units(partsOf(n),ctxOf(n),false);
});
}}
const NOPE=new Set(['Français','English','Deutsch','Español','Italiano','Português','Nederlands','Polski','Română','Ελληνικά','Čeština','Magyar','Svenska','Български','Dansk','Suomi','Slovenčina','Hrvatski','Lietuvių','Slovenščina','Latviešu','Eesti','Gaeilge','Malti','Language','ABCDEFGHJKMNPQRSTUVWXYZ23456789','ABCD','RIFF','WAVE','VS','OK','Max','BJ','VIP','Pack','Packs','Rare','Solo','Social','Menu','Arcade','Synthwave','Disco','Champagne','Fusion','Jungle','Cosmos','Marathon','Blackjack','Blackjacks','BLACKJACK','BLACKOUT','Blackout','PARTY','Joker','JOKER','Bust','BUST','Busts','{0} h','×{0}','+{0} XP','{0} XP','{0} / {1} XP','{0}k','s','Bronze']);
const JUNK=k=>{if(NOPE.has(k))return true;const st=k.replace(/\{\d+\}/g,'');
  return /data-|\w=["'{]|=>|translate|scale|rotate|background|url\(|\[|px\b|^[a-z]+\{0\}$|^[A-Z]\{0\}$|^[A-Z♠♥♦♣0-9]{1,3}$|^[AJKQ]♠|^[AJKQ][♥♦♣]$|^(BLK\d:|scores\/|data\/|blackout-|pname-|top t|sp f-|card back|pick"|w\{|b\{)/.test(k)||/^[A-Z]{4,}$/.test(k)&&!/[ÀÉÈ]/.test(k)&&!['BLACKOUT','BLACKJACK','JOKER','CLASSIQUE','PARTY','BUST','TIRER'].includes(k)||k==='INPUT'||/^[a-z]+$/.test(k)&&k.length<3};
const prev=fs.existsSync(MASTER)?JSON.parse(fs.readFileSync(MASTER,'utf8')):[];
const have=new Set(prev);let added=0;
for(const [k] of out){if(JUNK(k)||have.has(k))continue;prev.push(k);have.add(k);added++}
fs.writeFileSync(MASTER,JSON.stringify(prev,null,0).replace(/","/g,'",\n"'));
console.log(prev.length,'clés,',added,'nouvelles');
