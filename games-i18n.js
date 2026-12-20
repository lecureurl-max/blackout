/* Traduction des autres jeux de l'appli (Pyramide, Le Vagon) : le même moteur que BLACKOUT.
   Le jeu est écrit en français ; chaque texte affiché est traduit à la volée avec le dictionnaire i18n/<langue>.js du jeu.
   La langue est celle choisie dans BLACKOUT. Fichier généré à partir de BLACKOUT, ne pas modifier à la main. */
(()=>{
const LANGS=[['fr','🇫🇷','Français'],['en','🇬🇧','English'],['de','🇩🇪','Deutsch'],['es','🇪🇸','Español'],['it','🇮🇹','Italiano'],['pt','🇵🇹','Português'],['nl','🇳🇱','Nederlands'],['pl','🇵🇱','Polski'],['ro','🇷🇴','Română'],['el','🇬🇷','Ελληνικά'],['cs','🇨🇿','Čeština'],['hu','🇭🇺','Magyar'],['sv','🇸🇪','Svenska'],['bg','🇧🇬','Български'],['da','🇩🇰','Dansk'],['fi','🇫🇮','Suomi'],['sk','🇸🇰','Slovenčina'],['hr','🇭🇷','Hrvatski'],['lt','🇱🇹','Lietuvių'],['sl','🇸🇮','Slovenščina'],['lv','🇱🇻','Latviešu'],['et','🇪🇪','Eesti'],['ga','🇮🇪','Gaeilge'],['mt','🇲🇹','Malti']];
const I18N={lang:'fr',ex:new Map(),pat:[],cache:new Map()};
const LOC=()=>I18N.lang==='fr'?'fr-FR':I18N.lang;
const i18nHas=l=>LANGS.some(z=>z[0]===l);
function i18nLoad(lang){
  I18N.lang=lang;I18N.ex=new Map();I18N.pat=[];I18N.cache=new Map();document.documentElement.lang=lang;
  if(lang==='fr')return;
  const DD=window.I18N_DATA;if(!DD||!Array.isArray(DD.k))return;const K=DD.k,D=DD.t,E=[];
  const esc=x=>x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
  K.forEach((k,i)=>{const t=D[i]!=null?D[i]:E[i];if(t==null)return;
    if(!/\{\d+\}/.test(k)){if(t!==k)I18N.ex.set(k,t);return}
    const parts=k.split(/\{\d+\}/),n=parts.length-1;let re='^';
    for(let j=0;j<=n;j++){let lit=parts[j];
      if(j===0&&n>0&&lit===''&&parts[1][0]===' '){re+='(?:([\\s\\S]*?) )?';parts[1]=parts[1].slice(1);continue}
      re+=esc(lit);if(j===n)break;
      /* « bust{5}{6} » : le premier des deux est un pluriel (s/x) */
      if(/[A-Za-zÀ-ÿ]$/.test(lit)&&j+1<n&&parts[j+1]==='')re+='([sx]?)';
      else if(/[A-Za-zÀ-ÿ]$/.test(lit))re+='([sx]?|\\s[\\s\\S]*?)';
      else if(j===n-1&&parts[n]===''&&/ $/.test(lit)){re=re.slice(0,-1)+'(?: ([\\s\\S]*?))?'}
      else re+='([\\s\\S]*?)'}
    I18N.pat.push({re:new RegExp(re+'$'),t,dot:k.includes('·'),lit:parts.reduce((a,b)=>b.length>a.length?b:a,'').trim(),w:parts.join('').length})});
  I18N.pat.sort((a,b)=>b.w-a.w);
}
function i18nPl(c,f){const n=parseInt(String(c).replace(/\D/g,''),10),F={};f.slice(1).split('|').forEach(x=>{const j=x.indexOf(':');F[x.slice(0,j)]=x.slice(j+1)});
  let cat='other';try{cat=new Intl.PluralRules(LOC()).select(isNaN(n)?0:n)}catch(e){}return F[cat]!=null?F[cat]:(F.other!=null?F.other:'')}
const I18N_NUM=/^[\s\d.,:+\-−×%/]*$/;
function i18nPat(s,d,dot){
  for(const p of I18N.pat){if((dot&&!p.dot)||(p.lit&&!s.includes(p.lit)))continue;const m=p.re.exec(s);if(!m)continue;const C=m.slice(1);let bad=false;
    const r=p.t.replace(/\{(\d+)((?:\|[^{}|]*)*)\}/g,(x,i,f)=>{const c=C[+i]!=null?C[+i]:'';if(f)return i18nPl(c,f);const ct=c.trim();if(!ct||I18N_NUM.test(ct))return c;
      const tt=i18nTr(ct,d+1);if(tt==null&&(ct.match(/ /g)||[]).length>=2&&!dot)bad=true;return tt==null?c:c.replace(ct,tt)});
    if(!bad)return r.replace(/\s+/g,' ').trim()}
  return null}
function i18nTr(s,d){
  if(!s)return null;let r=I18N.cache.get(s);if(r!==undefined)return r;
  r=I18N.ex.has(s)?I18N.ex.get(s):null;
  if(r==null&&/^[a-zà-ÿ]/.test(s)){const u=I18N.ex.get(s[0].toUpperCase()+s.slice(1));if(u!=null)r=u[0].toLowerCase()+u.slice(1)}
  if(r==null&&d<4){
    const hasDot=s.includes(' · ');
    if(s.includes('·'))r=i18nPat(s,d,true);
    if(r==null&&hasDot){const seg=s.split(' · ');let ok=true,any=false;const out=seg.map(x=>{const t=x.trim();if(!t||I18N_NUM.test(t)||!/[A-Za-zÀ-ÿ]/.test(t)||/^\S+$/.test(t)&&!/[a-zà-ÿ]{2}/.test(t))return x;const v=i18nTr(t,d+1);if(v==null){if(/^[A-ZÀ-Ý]?[a-zà-ÿ]+$/.test(t)&&t.length<8)return x;ok=false;return x}any=true;return v});if(ok&&any)r=out.join(' · ')}
    if(r==null)r=i18nPat(s,d,false);
    if(r==null){const m=/^(.+?)([.!:…]+)$/.exec(s);if(m){const v=i18nTr(m[1],d+1);if(v!=null)r=v+m[2]}}
    if(r==null&&!hasDot){let m=/^([+\-−×]?[\d\s.,]*\d) (.+)$/.exec(s);if(m){const v=i18nTr(m[2],d+1);if(v!=null)r=m[1]+' '+v}
      if(r==null&&(m=/^(.+?) ([+\-−×]?[\d\s.,]*\d)$/.exec(s))){const v=i18nTr(m[1],d+1);if(v!=null)r=v+' '+m[2]}
      if(r==null&&(m=/^(.+?) \((.+)\)$/.exec(s))){let any=false;const tr=x=>{const v=i18nTr(x,d+1);if(v!=null)any=true;return v==null?x:v};const h=tr(m[1]),it=m[2].split(', ').map(tr).join(', ');if(any)r=h+' ('+it+')'}}
  }
  if(I18N.cache.size>5000)I18N.cache.clear();I18N.cache.set(s,r);return r;
}
/* traduit une chaîne JS (partages, copies) */
const LX=s=>{if(I18N.lang==='fr'||s==null)return s;const t=i18nTr(String(s).replace(/\s+/g,' ').trim(),0);return t==null?s:t};
const I18N_SKIP={SCRIPT:1,STYLE:1,TEXTAREA:1},I18N_AT=['aria-label','title','placeholder','alt'],i18nT=new WeakMap(),i18nA=new WeakMap();
function i18nText(n){const v=n.nodeValue;if(!v||i18nT.get(n)===v)return;const p=n.parentElement;
  if(!p||I18N_SKIP[p.nodeName]||p.closest('.notr')){i18nT.set(n,v);return}
  const core=v.replace(/\uFE0E/g,'').replace(/\s+/g,' ').trim();let nv=v;
  if(core&&/[A-Za-zÀ-ÿ]/.test(core)){const t=i18nTr(core,0);if(t!=null&&t!==core)nv=v.match(/^\s*/)[0]+t.replace(/↗(?!\uFE0E)/g,'↗\uFE0E')+v.match(/\s*$/)[0]}
  i18nT.set(n,nv);if(nv!==v)n.nodeValue=nv}
function i18nAttr(el,a){const v=el.getAttribute(a);if(!v)return;const o=i18nA.get(el)||{};if(o[a]===v)return;
  const t=el.closest('.notr')?null:i18nTr(v.replace(/\s+/g,' ').trim(),0);const nv=t!=null?t:v;o[a]=nv;i18nA.set(el,o);if(nv!==v)el.setAttribute(a,nv)}
function i18nTree(r){if(I18N.lang==='fr'||!r)return;if(r.nodeType===3){i18nText(r);return}if(r.nodeType!==1||I18N_SKIP[r.nodeName])return;
  const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode()))i18nText(n);
  for(const a of I18N_AT){if(r.hasAttribute(a))i18nAttr(r,a);r.querySelectorAll('['+a+']').forEach(el=>i18nAttr(el,a))}}
const i18nObs=new MutationObserver(ms=>{if(I18N.lang==='fr')return;for(const m of ms){if(m.type==='childList')m.addedNodes.forEach(i18nTree);else if(m.type==='characterData')i18nText(m.target);else i18nAttr(m.target,m.attributeName)}});
let l=null;try{l=localStorage.getItem('blackout.lang')}catch(e){}
  if(!l){const nv=navigator.languages&&navigator.languages.length?navigator.languages:[navigator.language||'fr'];
    for(const x of nv){const c=String(x).slice(0,2).toLowerCase();if(LANGS.some(z=>z[0]===c)){l=c;break}}
    if(!l)l='en'}
  if(!i18nHas(l))l='fr';
  /* le dictionnaire de la langue est chargé avant le jeu, puis tout l'écran est traduit au fil des changements */
  if(l!=='fr')document.write('<script src="i18n/'+l+'.js"><\/script>');
  const go=()=>{i18nLoad(l);if(l==='fr')return;i18nObs.observe(document.body,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:I18N_AT});i18nTree(document.body)};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
  window.BLKI18N={lang:()=>I18N.lang,tr:LX};
})();
