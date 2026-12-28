/* BLACKOUT appli : branche le mode en ligne, le classement et la sauvegarde sur Supabase.
   Le jeu parle à window.claude.use('room'|'db'|'user') comme dans claude.ai ; ce module fournit les mêmes fonctions. */
(()=>{
  if(window.claude&&window.claude.use)return;
  const URL='https://fephhywwfmlkvlbbsfhj.supabase.co',KEY='sb_publishable_Z5d829z0wCd1OKcWf4gENw_ps07kmWP';
  let sb=null,authP=null;
  const client=()=>{if(!sb&&window.supabase&&window.supabase.createClient)sb=window.supabase.createClient(URL,KEY,{auth:{persistSession:true,autoRefreshToken:true,storageKey:'blackout.sb.auth'},realtime:{params:{eventsPerSecond:40}}});return sb};
  /* chaque téléphone a un compte invité, créé sans inscription au premier lancement */
  const auth=()=>authP||(authP=(async()=>{const c=client();if(!c)throw {code:'not_granted'};
    const {data}=await c.auth.getSession();if(data&&data.session)return data.session.user;
    const r=await c.auth.signInAnonymously();if(r.error)throw {code:'upstream_error',message:r.error.message};return r.data.user})().catch(e=>{authP=null;throw e}));
  const fail=e=>{throw {code:'upstream_error',message:e&&e.message}};

  const user={id:async()=>(await auth()).id,isOwner:async()=>false};

  const SCORE_F=['name','lvl','color','drank','given','photo','points','wk','wgiven','wpoints','pwk','pwgiven','pwpoints'];
  const WEEK_F=['points','wk','wgiven','wpoints','pwk','pwgiven','pwpoints'];let NO_WEEK=false;const noWeekCol=e=>/points|wk|wgiven|wpoints|pwk|pwgiven|pwpoints/i.test(String(e&&e.message||''));
  const PH_RE=/^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/;let NO_PHOTO=false;
  const noPhotoCol=e=>/photo/i.test(String(e&&e.message||''));let NO_CARD=false;const noCardCol=e=>/card/i.test(String(e&&e.message||''));
  const db={
    doc(path){
      const p=String(path).split('/');
      if(p[0]==='scores')return{
        async set(o){const u=await auth();const row={uid:u.id,updated_at:new Date().toISOString()};for(const k of SCORE_F)if(o[k]!=null)row[k]=o[k];
          if(!(typeof row.photo==='string'&&row.photo.length<16000&&PH_RE.test(row.photo))||NO_PHOTO)row.photo=null;
          for(const k of WEEK_F){if(NO_WEEK)delete row[k];else row[k]=Math.round(+row[k]||0)}
          row.name=String(row.name||'Joueur').slice(0,20);row.lvl=Math.max(1,Math.min(200,row.lvl|0));row.color=Math.abs(row.color|0)%6;row.drank=Math.max(0,row.drank|0);row.given=Math.max(0,row.given|0);
          let {error}=await client().from('scores').upsert(row);if(error&&noPhotoCol(error)){NO_PHOTO=true;delete row.photo;({error}=await client().from('scores').upsert(row))}
          if(error&&noWeekCol(error)){NO_WEEK=true;for(const k of WEEK_F)delete row[k];({error}=await client().from('scores').upsert(row))}if(error)fail(error);RANKS.refresh()},
        async get(){const {data,error}=await client().from('scores').select('*').eq('uid',p[1]).maybeSingle();if(error)fail(error);return{exists:!!data,data:()=>data}}};
      if(p[0]==='data'&&p[1]==='users'&&p[3]==='save')return{
        async set(o){const u=await auth();const {error}=await client().from('saves').upsert({uid:u.id,data:o,saved_at:Math.floor(+o.savedAt||Date.now()),updated_at:new Date().toISOString()});if(error)fail(error)},
        async get(){const u=await auth();const {data,error}=await client().from('saves').select('data').eq('uid',u.id).maybeSingle();if(error)fail(error);return{exists:!!data,data:()=>data&&data.data}}};
      return{async set(){},async get(){return{exists:false,data:()=>null}}};
    },
    collection(name){
      let order='drank',lim=100;
      const q={orderBy(f){order=f;return q},limit(n){lim=n;return q},
        onSnapshot(cb,err){return RANKS.watch(name,order,lim,cb,err)}};
      return q;
    }
  };
  /* classement : rechargé à l'ouverture, toutes les 20 s quand l'appli est visible, et après chaque score envoyé */
  const RANKS={subs:[],t:0,
    watch(name,order,lim,cb,err){const s={name,order,lim,cb,err,on:true};this.subs.push(s);this.load(s);if(!this.t)this.t=setInterval(()=>{if(!document.hidden)this.refresh()},20000);return()=>{s.on=false}},
    async load(s){try{await auth();if(s.order==='points'&&NO_WEEK){if(s.on)s.cb({docs:[],metadata:{fromCache:false}});return}
        const cols=()=>'uid,name,lvl,color,drank,given'+(NO_PHOTO?'':',photo')+(NO_WEEK?'':',points');let {data,error}=await client().from(s.name).select(cols()).order(s.order,{ascending:false}).limit(s.lim);
        for(let k=0;k<2&&error;k++){if(noPhotoCol(error))NO_PHOTO=true;else if(noWeekCol(error))NO_WEEK=true;else break;if(s.order==='points'&&NO_WEEK){if(s.on)s.cb({docs:[],metadata:{fromCache:false}});return}({data,error}=await client().from(s.name).select(cols()).order(s.order,{ascending:false}).limit(s.lim))}if(error)throw error;
        if(s.on)s.cb({docs:(data||[]).map(r=>({id:r.uid,data:()=>r})),metadata:{fromCache:false}})}catch(e){if(s.on&&s.err)s.err(e)}},
    refresh(){for(const s of this.subs)if(s.on)this.load(s)}};

  /* salons : canal temps réel Supabase. Tout passe par des messages « broadcast » ; la « présence » sert seulement à
     savoir qui est là, car Supabase coupe le canal au-delà de quelques mises à jour de présence par 30 secondes */
  const room={
    async join(name){
      try{await auth()}catch(e){}
      const c=client();if(!c)throw {code:'not_granted'};
      const peer=(crypto.randomUUID?crypto.randomUUID():Math.random().toString(36).slice(2)+Date.now().toString(36));
      const ch=c.channel('room:'+name,{config:{broadcast:{self:false,ack:false},presence:{key:peer}}});
      const H={},PH=[],LH=[],ST=new Map();let mine,live=true,subbed=false;const deliver=m=>(H[m.topic]||[]).slice().forEach(h=>{try{h(m)}catch(e){console.warn(e)}});
      const peersOf=list=>(list||[]).map(p=>({peer:p.peer})).filter(p=>p.peer&&p.peer!==peer);
      const here=()=>{try{return [...new Set(peersOf(Object.values(ch.presenceState()).flat()).map(p=>p.peer))]}catch(e){return[]}};
      /* chaque joueur publie un petit état (utilisé par la Pyramide) ; BLACKOUT ne lit que joined/left */
      const allPeers=()=>here().map(p=>({peer:p,presence:ST.get(p)}));
      const tell=(joined,left)=>{const ev={peers:allPeers(),joined,left,updated:[]};PH.slice().forEach(h=>{try{h(ev)}catch(e){console.warn(e)}})};
      const say=async()=>live&&mine!==undefined?ch.send({type:'broadcast',event:'s',payload:{p:peer,s:mine}}):'ok';
      ch.on('broadcast',{event:'m'},({payload})=>{if(!payload||payload.p===peer)return;deliver({topic:payload.t,data:payload.d,peer:payload.p,isMe:false,sameTab:false})});
      ch.on('broadcast',{event:'s'},({payload})=>{if(!payload||payload.p===peer)return;ST.set(payload.p,payload.s);tell([],[])});
      /* un nouveau venu : chacun lui renvoie son état */
      ch.on('presence',{event:'join'},({newPresences})=>{const j=peersOf(newPresences);if(j.length){say().catch(()=>{});tell(j,[])}});
      ch.on('presence',{event:'leave'},({leftPresences})=>{const still=here(),l=peersOf(leftPresences).filter(p=>!still.includes(p.peer));l.forEach(p=>ST.delete(p.peer));if(l.length)tell([],l)});
      ch.on('presence',{event:'sync'},()=>tell([],[]));
      await new Promise((res,rej)=>{const t=setTimeout(()=>rej({code:'upstream_error'}),12000);
        ch.subscribe(async st=>{if(st==='SUBSCRIBED'){subbed=true;clearTimeout(t);try{await ch.track({peer});await say()}catch(e){}res()}else if(st==='CHANNEL_ERROR'||st==='TIMED_OUT'||st==='CLOSED'){clearTimeout(t);if(!subbed)rej({code:'upstream_error'});else if(live)LH.slice().forEach(f=>{try{f({code:'upstream_error'})}catch(e){}})}})});
      /* rappel régulier de son état, au cas où un message se serait perdu */
      const beat=setInterval(()=>{say().catch(()=>{})},8000);
      return{name,
        async emit(topic,data){if(!live)return;const d=JSON.parse(JSON.stringify(data));const r=await ch.send({type:'broadcast',event:'m',payload:{t:topic,d,p:peer}});
          setTimeout(()=>deliver({topic,data:d,peer,isMe:true,sameTab:true}),0);if(r&&r!=='ok'&&r!=='timed out')throw {code:'upstream_error'}},
        on(t,h){(H[t]=H[t]||[]).push(h);return()=>{H[t]=(H[t]||[]).filter(x=>x!==h)}},
        onPeers(h,lost){PH.push(h);if(lost)LH.push(lost);return()=>{const i=PH.indexOf(h);if(i>=0)PH.splice(i,1);const k=LH.indexOf(lost);if(k>=0)LH.splice(k,1)}},
        peers(){return allPeers()},
        connected(){return live},onConnection(h){setTimeout(()=>h(true));return()=>{}},
        async presence(data){mine=JSON.parse(JSON.stringify(data));const r=await say();if(r&&r!=='ok')throw {code:'upstream_error'}},
        /* quitter le canal retire aussi la présence */
        async leave(){live=false;clearInterval(beat);try{await c.removeChannel(ch)}catch(e){}}};
    }
  };
  /* compte e-mail + mot de passe : le compte invité devient un vrai compte (même identifiant), ou on se connecte à un compte existant */
  const ACC={
    async info(){const u=await auth().catch(()=>null);return u?{email:u.email||null,anon:!!u.is_anonymous||!u.email}:null},
    async signUp(email,pw){const c=client();await auth();
      let r=await c.auth.updateUser({email,password:pw});
      if(r.error&&/password/i.test(r.error.message||'')){r=await c.auth.updateUser({email});if(!r.error)r=await c.auth.updateUser({password:pw})}
      if(r.error)throw r.error;let u=r.data.user;if(!u||u.email!==email.toLowerCase()&&u.email!==email)throw {message:'confirm'};
      /* nouveau jeton : le compte n'est plus marqué « invité » pour la sécurité du serveur */
      try{const rr=await c.auth.refreshSession();if(rr.data&&rr.data.user)u=rr.data.user}catch(e){}
      authP=Promise.resolve(u);return u},
    async signIn(email,pw){const c=client();const cur=await auth().catch(()=>null);
      /* on vérifie d'abord le mot de passe à part, pour ne rien changer sur ce téléphone en cas d'erreur */
      const t=window.supabase.createClient(URL,KEY,{auth:{persistSession:false,autoRefreshToken:false,storageKey:'blackout.sb.check'}});
      const chk=await t.auth.signInWithPassword({email,password:pw});if(chk.error)throw chk.error;
      /* l'ancien compte invité de ce téléphone disparaît du classement */
      if(cur&&(cur.is_anonymous||!cur.email)&&cur.id!==chk.data.user.id){try{await c.from('scores').delete().eq('uid',cur.id);await c.from('saves').delete().eq('uid',cur.id)}catch(e){}}
      try{await t.auth.signOut({scope:'local'})}catch(e){}
      const r=await c.auth.signInWithPassword({email,password:pw});if(r.error)throw r.error;
      authP=Promise.resolve(r.data.user);RANKS.refresh();return r.data.user},
    /* mot de passe oublié : Supabase envoie un code par e-mail, qu'on échange contre un nouveau mot de passe */
    async sendReset(email){const c=client();if(!c)throw {code:'not_granted'};const {error}=await c.auth.resetPasswordForEmail(email);if(error)throw error},
    async reset(email,code,pw){
      /* à part, pour ne rien changer sur ce téléphone si le code est faux */
      const t=window.supabase.createClient(URL,KEY,{auth:{persistSession:false,autoRefreshToken:false,storageKey:'blackout.sb.check'}});
      const v=await t.auth.verifyOtp({email,token:code,type:'recovery'});if(v.error)throw v.error;
      const u=await t.auth.updateUser({password:pw});if(u.error)throw u.error;
      try{await t.auth.signOut({scope:'local'})}catch(e){}
      return this.signIn(email,pw)},
    async signOut(){const c=client();try{await c.auth.signOut()}catch(e){}authP=null;const u=await auth();RANKS.refresh();return u}
  };
  /* Social : profils publics, amis, messages (tables players, friendships, messages, reports) */
  const genCode=()=>{const A='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';let c='';for(let i=0;i<8;i++){c+=A[Math.floor(Math.random()*A.length)];if(i===3)c+='-'}return c};
  const pair=(x,y)=>x<y?[x,y]:[y,x];
  const SOC={_me:null,_sub:null,_uid:null,
    async anon(){const u=await auth();return !!u.is_anonymous||!u.email},
    async me(prof){const u=await auth(),c=client();if(this._uid!==u.id){this._me=null;this._uid=u.id;this.unsubscribe()}
      const body={name:String(prof.name||'Joueur').slice(0,20),color:Math.abs(prof.color|0)%6,lvl:Math.max(1,Math.min(200,prof.lvl|0)),status:String(prof.status||'').slice(0,40),seen_at:new Date().toISOString()};
      if(!NO_CARD&&prof.card)body.card=prof.card;
      if(!NO_PHOTO)body.photo=typeof prof.photo==='string'&&prof.photo.length<16000&&PH_RE.test(prof.photo)?prof.photo:null;
      let {data,error}=await c.from('players').select('*').eq('uid',u.id).maybeSingle();if(error)throw error;
      const fix=async q=>{let r=await q();if(r.error&&noCardCol(r.error)){NO_CARD=true;delete body.card;r=await q()}if(r.error&&noPhotoCol(r.error)){NO_PHOTO=true;delete body.photo;r=await q()}return r};
      if(!data){for(let i=0;i<6&&!data;i++){const code=genCode();const r=await fix(()=>c.from('players').insert({uid:u.id,code,...body}).select().single());if(!r.error)data=r.data;else if(!/duplicate|unique/i.test(r.error.message||''))throw r.error}}
      else{const r=await fix(()=>c.from('players').update(body).eq('uid',u.id).select().single());if(!r.error)data=r.data}
      this._card=JSON.stringify(body.card||null);
      this._me=data;return data},
    async lists(){const u=await auth(),c=client();
      const fr=await c.from('friendships').select('*');if(fr.error)throw fr.error;
      const ids=[...new Set((fr.data||[]).flatMap(f=>[f.a,f.b]).filter(x=>x!==u.id))];const players={};
      if(ids.length){const cols=()=>'uid,name,color,lvl,code,status,seen_at'+(NO_PHOTO?'':',photo')+(NO_CARD?'':',card');let r=await c.from('players').select(cols()).in('uid',ids);
        for(let k=0;k<2&&r.error;k++){if(noCardCol(r.error))NO_CARD=true;else if(noPhotoCol(r.error))NO_PHOTO=true;else break;r=await c.from('players').select(cols()).in('uid',ids)}for(const p of r.data||[])players[p.uid]=p}
      const ms=await c.from('messages').select('id,sender,receiver,body,kind,created_at,read_at').order('created_at',{ascending:false}).limit(500);
      return {me:u.id,friendships:fr.data||[],players,messages:ms.data||[],now:Date.now()}},
    async addByCode(code){const u=await auth(),c=client();code=String(code||'').toUpperCase().replace(/[^A-Z0-9]/g,'');if(code.length!==8)throw {code:'format'};code=code.slice(0,4)+'-'+code.slice(4);
      const {data:p}=await c.from('players').select('uid,name').eq('code',code).maybeSingle();if(!p)throw {code:'notfound'};if(p.uid===u.id)throw {code:'self'};
      const [a,b]=pair(u.id,p.uid);const {data:ex}=await c.from('friendships').select('*').eq('a',a).eq('b',b).maybeSingle();
      if(ex){if(ex.status==='accepted')throw {code:'already',name:p.name};if(ex.status==='blocked')throw {code:'blocked'};
        if(ex.requester!==u.id){const r=await c.from('friendships').update({status:'accepted'}).eq('a',a).eq('b',b);if(r.error)throw r.error;return {accepted:true,name:p.name}}throw {code:'pending',name:p.name}}
      const r=await c.from('friendships').insert({a,b,requester:u.id,status:'pending'});if(r.error)throw r.error;return {sent:true,name:p.name}},
    async accept(uid){const u=await auth();const [a,b]=pair(u.id,uid);const r=await client().from('friendships').update({status:'accepted'}).eq('a',a).eq('b',b);if(r.error)throw r.error},
    async remove(uid){const u=await auth();const [a,b]=pair(u.id,uid);const r=await client().from('friendships').delete().eq('a',a).eq('b',b);if(r.error)throw r.error},
    async block(uid){const u=await auth(),c=client();const [a,b]=pair(u.id,uid);const {data:ex}=await c.from('friendships').select('a').eq('a',a).eq('b',b).maybeSingle();
      if(!ex){const r=await c.from('friendships').insert({a,b,requester:u.id,status:'pending'});if(r.error)throw r.error}
      const r=await c.from('friendships').update({status:'blocked',blocked_by:u.id}).eq('a',a).eq('b',b);if(r.error)throw r.error},
    async send(uid,body,kind){const r=await client().from('messages').insert({receiver:uid,body:String(body).slice(0,300),kind:kind||'text'});if(r.error)throw r.error},
    async markRead(uid){try{await client().rpc('mark_read',{p_other:uid})}catch(e){}},
    async report(uid,reason){const r=await client().from('reports').insert({reported:uid,reason:String(reason||'').slice(0,200)});if(r.error)throw r.error},
    async heartbeat(status,card,prof){if(!this._me)return;const u=await auth();const up={status:String(status||'').slice(0,40),seen_at:new Date().toISOString()};
      if(prof){up.name=String(prof.name||'Joueur').slice(0,20);up.lvl=Math.max(1,Math.min(200,prof.lvl|0));up.color=Math.abs(prof.color|0)%6}
      const cs=JSON.stringify(card||null);if(card&&!NO_CARD&&cs!==this._card)up.card=card;
      try{let r=await client().from('players').update(up).eq('uid',u.id);if(r.error&&noCardCol(r.error)){NO_CARD=true;delete up.card;r=await client().from('players').update(up).eq('uid',u.id)}if(!r.error&&up.card)this._card=cs}catch(e){}},
    async subscribe(cb){if(this._sub)return;const u=await auth(),c=client();
      this._sub=c.channel('soc:'+u.id).on('postgres_changes',{event:'INSERT',schema:'public',table:'messages',filter:'receiver=eq.'+u.id},p=>cb('msg',p.new))
        .on('postgres_changes',{event:'*',schema:'public',table:'friendships'},p=>cb('fr',p.new||p.old)).subscribe()},
    unsubscribe(){if(this._sub){try{client().removeChannel(this._sub)}catch(e){}this._sub=null}}
  };
  window.BLKSOC=SOC;
  /* parties publiques : un canal de présence par jeu, où les hôtes annoncent leur salon */
  const mkPub=topic=>({ch:null,ready:null,cbs:[],mine:null,at:0,timer:0,list:[],
    /* au plus une annonce toutes les 8 s (limite de Supabase sur la présence) : on envoie la dernière en date */
    push(){if(this.timer||!this.ch)return;this.timer=setTimeout(()=>{this.timer=0;this.at=Date.now();this.ch.track(this.mine||{w:1}).catch(()=>{})},Math.max(0,this.at+8000-Date.now()))},
    join(){if(this.ready)return this.ready;const c=client();const key=Math.random().toString(36).slice(2);
      this.ch=c.channel(topic,{config:{presence:{key}}});
      const emit=()=>{const st=this.ch.presenceState(),L=[];for(const k in st)for(const p of st[k])if(p&&/^[A-Z0-9]{4}$/.test(p.code||''))L.push({code:p.code,mode:p.mode,n:Math.max(1,Math.min(10,p.n|0)),sb:p.sb?1:0,max:Math.max(2,Math.min(10,p.max|0||6)),name:String(p.name||'Joueur').slice(0,14),c:p.c|0});
        const seen=new Set(),U=L.filter(r=>!seen.has(r.code)&&seen.add(r.code));this.list=U;this.cbs.forEach(f=>{try{f(U)}catch(e){}})};
      this.ch.on('presence',{event:'sync'},emit);
      this.ready=new Promise(res=>{this.ch.subscribe(st=>{if(st==='SUBSCRIBED'){res();/* il faut être présent soi-même pour recevoir la liste */this.push()}})});return this.ready},
    async watch(cb){this.cbs.push(cb);await this.join();cb(this.list)},
    async announce(info){this.mine=info;await this.join();this.push()},
    async stop(){this.mine=null;this.push()}
  });
  /* BLACKOUT garde son canal d'origine ; les autres jeux ont chacun le leur */
  const PUB=mkPub('public-lobbies'),PUBS={bo:PUB};
  PUB.game=g=>PUBS[g]||(PUBS[g]=mkPub('public-lobbies-'+String(g).replace(/[^a-z]/g,'')));
  window.BLKPUB=PUB;
  /* suppression du compte (obligatoire sur l'App Store) : efface le compte et ses données sur le serveur */
  window.BLKDEL=async()=>{const c=client();if(!c)throw {code:'not_granted'};await auth();
    const {error}=await c.rpc('delete_my_account');if(error)throw error;
    try{await c.auth.signOut({scope:'local'})}catch(e){}authP=null;try{localStorage.removeItem('blackout.sb.auth')}catch(e){}};
  /* classement de la semaine et récompenses du top 3 */
  window.BLKLB={
    async week(f,wk,lim){if(NO_WEEK)return [];await auth();const col='w'+f;const {data,error}=await client().from('scores').select('uid,name,lvl,color,photo,wk,'+col).eq('wk',wk).gt(col,0).order(col,{ascending:false}).limit(lim||100);
      if(error){if(noWeekCol(error)){NO_WEEK=true;return []}throw error}return (data||[]).map(r=>({...r,id:r.uid}))},
    async prevTop(f,L){if(NO_WEEK)return [];await auth();const {data,error}=await client().from('scores').select('uid,wk,w'+f+',pwk,pw'+f).or(`wk.eq.${L},pwk.eq.${L}`).limit(1000);if(error)throw error;
      return (data||[]).map(r=>({uid:r.uid,v:r.wk===L?(r['w'+f]|0):(r['pw'+f]|0)})).filter(r=>r.v>0).sort((a,b)=>b.v-a.v).slice(0,3)}
  };
  /* la partie « Mon compte » n'apparaît que si Supabase crée les comptes sans e-mail de confirmation */
  fetch(URL+'/auth/v1/settings',{headers:{apikey:KEY}}).then(r=>r.json()).then(d=>{if(d&&d.mailer_autoconfirm)window.BLKACC=ACC}).catch(()=>{});
  window.claude={use:async n=>{if(!client())return null;return n==='room'?room:n==='db'?db:n==='user'?user:null}};
})();
