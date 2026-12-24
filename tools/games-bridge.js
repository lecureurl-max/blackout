/* Pont entre BLACKOUT et ses autres jeux (Pyramide, Le Vagon, Poker), qui tournent à la même adresse :
   même pseudo, même couleur, même photo, et pour la Pyramide et le Poker la même collection (dos, tapis, jeux de cartes, fonds).
   Les données restent celles de BLACKOUT (blackout.profile.v1, blackout.wallet.v1) : BLACKOUT les sauvegarde en ligne. */
(()=>{
  const PK='blackout.profile.v1',WK='blackout.wallet.v1',SK='blackout.savedAt',DECK=54;
  const rd=k=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}};
  const wr=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
  const touch=()=>{try{localStorage.setItem(SK,String(Date.now()))}catch(e){}};
  const PH=/^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/;
  /* un seul avertissement alcool et un seul choix « avec ou sans alcool » pour toute l'appli */
  try{
    if(localStorage.getItem('blackout.warn')==='1'){if(localStorage.getItem('pyramide.warn')==null)localStorage.setItem('pyramide.warn','1');if(localStorage.getItem('vagon:warn')==null)localStorage.setItem('vagon:warn','1')}
    const u=localStorage.getItem('blackout.univ');if((u==='a'||u==='s')&&localStorage.getItem('pyramide.univ')==null)localStorage.setItem('pyramide.univ',JSON.stringify(u));
  }catch(e){}
  window.BLKUNIV=()=>{try{const u=localStorage.getItem('blackout.univ');return u==='a'||u==='s'?u:''}catch(e){return''}};
  window.BLKID={
    get(){const p=rd(PK);if(!p||typeof p.xp!=='number')return null;
      return{name:String(p.name||'').trim(),color:Math.abs(p.color|0)%6,photo:typeof p.photo==='string'&&PH.test(p.photo)?p.photo:''}},
    set(o){const p=rd(PK);if(!p||typeof p.xp!=='number')return;let ch=false;
      if(o.name!=null){const n=String(o.name).trim().slice(0,20);if(n&&n!==p.name){p.name=n;ch=true}}
      if(o.color!=null){const c=Math.abs(o.color|0)%6;if(c!==(p.color|0)){p.color=c;ch=true}}
      if(o.photo!=null&&o.photo!==(p.photo||'')&&(o.photo===''||PH.test(o.photo))){p.photo=o.photo;ch=true}
      if(ch){wr(PK,p);touch()}}
  };
  window.BLKCOL={
    get(){const w=rd(WK);if(!w||typeof w.coins!=='number')return null;const own=new Set(w.owned||[]);
      for(const [id,c] of Object.entries(w.cards||{}))if(Array.isArray(c)&&c.length>=DECK)own.add('face:'+id);
      return{owned:[...own],eq:{...(w.eq||{})}}},
    set(o){const w=rd(WK);if(!w||typeof w.coins!=='number')return;let ch=false;w.owned=Array.isArray(w.owned)?w.owned:[];w.cards=w.cards&&typeof w.cards==='object'?w.cards:{};w.eq=w.eq||{};
      for(const k of o.owned||[]){if(typeof k!=='string')continue;
        if(k.startsWith('face:')){const id=k.slice(5);if(id!=='std'&&!(Array.isArray(w.cards[id])&&w.cards[id].length>=DECK)){w.cards[id]=Array.from({length:DECK},(_,i)=>i);ch=true}}
        else if(!w.owned.includes(k)){w.owned.push(k);ch=true}}
      for(const [c,id] of Object.entries(o.eq||{}))if(typeof id==='string'&&w.eq[c]!==id){w.eq[c]=id;ch=true}
      if(ch){wr(WK,w);touch()}}
  };
})();
