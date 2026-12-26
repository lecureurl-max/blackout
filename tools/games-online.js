/* En ligne, pour la Pyramide, Le Vagon et le Poker (BLACKOUT s'en sert aussi) :
   partie rapide, salons publics ou privés, invitations des amis. */
(()=>{
  const up=()=>{try{return window.parent!==window?window.parent:null}catch(e){return null}};
  const shell=()=>{try{const p=up();return p&&p.BLKSHELL||null}catch(e){return null}};
  /* dans l'appli, tous les jeux passent par les salons publics de BLACKOUT ;
     sur claude.ai, la page principale n'en a pas : ni partie rapide ni salon public */
  const root=()=>{try{const p=up();if(p&&p.BLKPUB)return p.BLKPUB;if(p&&p.claude)return null}catch(e){}return window.BLKPUB||null};
  const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const COL=['#ff4f9a','#4fd8ff','#8f6bff','#f2b84b','#5fd39a','#ff8a5c'];
  const seen={},sent={};
  const API={
    on:()=>!!root(),
    /* salons publics d'un jeu ; redraw() est appelé quand la liste change */
    list(g,redraw){const r=root();if(!r)return [];let P=seen[g];
      if(!P){P=seen[g]={list:[],sig:'[]'};try{r.game(g).watch(L=>{const s=JSON.stringify(L);if(s===P.sig)return;P.sig=s;P.list=L;redraw&&redraw()}).catch(()=>{})}catch(e){}}
      return P.list},
    open:(L,sober)=>(L||[]).filter(r=>r.n<r.max&&!!r.sb===!!sober).sort((a,b)=>b.n-a.n),
    /* l'hôte annonce son salon (info) ou le retire (null) */
    announce(g,info){const r=root();if(!r)return;const k=info?JSON.stringify(info):'';if(sent[g]===k)return;sent[g]=k;
      try{const c=r.game(g);(info?c.announce(info):c.stop()).catch(()=>{})}catch(e){}},
    /* o = { a:'data-action', v:'data-v', sober, busy } */
    quickHTML(L,o){const open=API.open(L,o.sober),tot=open.reduce((a,r)=>a+r.n,0);
      return `<section class="blk-on"><button class="blk-quick" ${o.a}="blkQuick" ${o.busy?'disabled':''}><span class="blk-bolt" aria-hidden="true">⚡</span><span class="blk-t"><b>Partie rapide</b><small>${open.length?'Rejoins une partie ouverte':'Ouvre une partie publique'}</small></span><span class="blk-live"><i></i><span>${tot} en ligne</span></span></button>
        <div class="blk-head"><span>Parties publiques</span><span>${open.length} ouverte${open.length>1?'s':''}</span></div>
        ${open.length?`<ul class="blk-list">${open.slice(0,8).map(r=>`<li><span class="blk-av" style="background:${COL[Math.abs(r.c|0)%6]}" aria-hidden="true">${esc((r.name[0]||'?').toUpperCase())}</span><span class="blk-who"><b class="notr">${esc(r.name)}</b><small>${r.n}/${r.max} joueurs</small></span><button class="blk-join" ${o.a}="blkJoin" ${o.v}="${esc(r.code)}" ${o.busy?'disabled':''}>Rejoindre</button></li>`).join('')}</ul>`
          :'<p class="blk-empty">Aucune partie ouverte pour l’instant.</p>'}</section>`},
    /* choix de l'hôte : salon privé ou public */
    segHTML(pub,o){return `<div class="blk-seg" role="radiogroup" aria-label="Type de salon">${[[0,'🔒','Salon privé','Avec le code ou une invitation'],[1,'🌍','Salon public','Visible par tout le monde']].map(([v,ic,t,d])=>`<button ${o.a}="blkPub" ${o.v}="${v}" role="radio" aria-checked="${!!pub===!!v}" class="${!!pub===!!v?'on':''}"><b><i aria-hidden="true">${ic}</i> <span>${t}</span></b><small>${d}</small></button>`).join('')}</div>`},
    canInvite(){try{const p=up();return !!(p&&p.BLKSHELL&&p.BLKSHELL.invite&&p.BLKSOC)}catch(e){return false}},
    inviteHTML(o){return API.canInvite()?`<button class="blk-inv" ${o.a}="blkInvite">👥 Inviter mes amis</button>`:''},
    /* info = { g, code, n, max } : la fenêtre « Inviter » est celle de BLACKOUT, par-dessus le jeu */
    invite(info){const s=shell();if(s&&s.invite)s.invite(info)},
    inviteClose(){const s=shell();if(s&&s.inviteClose)s.inviteClose()}
  };
  window.BLKON=API;
  const css=document.createElement('style');css.id='blk-online-css';
  css.textContent=`.blk-on{display:grid;gap:10px;width:100%;text-align:left}
.blk-quick{display:flex;align-items:center;gap:12px;width:100%;padding:14px 16px;border:0;border-radius:18px;background:linear-gradient(100deg,#e8397f,#7a55f0);color:#fff;font:inherit;text-align:left;cursor:pointer}
.blk-quick:disabled,.blk-join:disabled{opacity:.55}
.blk-bolt{font-size:24px;line-height:1}
.blk-t{display:grid;flex:1;min-width:0;gap:2px}.blk-t b{font-size:17px;font-weight:900}.blk-t small{font-size:12px;opacity:.92}
.blk-live{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:800;white-space:nowrap}.blk-live i{width:8px;height:8px;border-radius:50%;background:#5fd39a}
.blk-head{display:flex;justify-content:space-between;gap:8px;font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.06em;color:#b4aacb}
.blk-list{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.blk-list li{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:14px;background:rgba(255,255,255,.06);border:1px solid rgba(236,228,255,.12)}
.blk-av{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-weight:900;color:#1a1030}
.blk-who{display:grid;flex:1;min-width:0}.blk-who b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.blk-who small{color:#b4aacb;font-size:12px}
.blk-join{flex:none;border:0;border-radius:999px;padding:10px 14px;background:#f2b84b;color:#2a1d05;font:inherit;font-size:13px;font-weight:900;cursor:pointer}
.blk-empty{margin:0;padding:12px;border-radius:14px;border:1px dashed rgba(236,228,255,.2);color:#b4aacb;font-size:13px;text-align:center}
.blk-seg{display:grid;grid-template-columns:1fr 1fr;gap:8px;width:100%}
.blk-seg button{display:grid;gap:3px;align-content:center;justify-items:center;padding:10px 8px;border-radius:14px;border:1px solid rgba(236,228,255,.16);background:rgba(255,255,255,.05);color:#f3effa;font:inherit;cursor:pointer;text-align:center}
.blk-seg button.on{border-color:#f2b84b;background:rgba(242,184,75,.16);box-shadow:inset 0 0 0 1px #f2b84b}
.blk-seg b{font-size:14px;font-weight:900}.blk-seg b i{font-style:normal}.blk-seg small{font-size:11px;line-height:1.3;color:#b4aacb}
.blk-inv{width:100%;padding:13px;border:0;border-radius:14px;background:#4fd8ff;color:#05212b;font:inherit;font-weight:900;font-size:15px;cursor:pointer}`;
  (document.head||document.documentElement).appendChild(css);
})();
