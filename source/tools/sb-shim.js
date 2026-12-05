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

  const SCORE_F=['name','lvl','color','drank','given'];
  const db={
    doc(path){
      const p=String(path).split('/');
      if(p[0]==='scores')return{
        async set(o){const u=await auth();const row={uid:u.id,updated_at:new Date().toISOString()};for(const k of SCORE_F)if(o[k]!=null)row[k]=o[k];
          row.name=String(row.name||'Joueur').slice(0,20);row.lvl=Math.max(1,Math.min(200,row.lvl|0));row.color=Math.abs(row.color|0)%6;row.drank=Math.max(0,row.drank|0);row.given=Math.max(0,row.given|0);
          const {error}=await client().from('scores').upsert(row);if(error)fail(error);RANKS.refresh()},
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
    async load(s){try{await auth();const {data,error}=await client().from(s.name).select('uid,name,lvl,color,drank,given').order(s.order,{ascending:false}).limit(s.lim);if(error)throw error;
        if(s.on)s.cb({docs:(data||[]).map(r=>({id:r.uid,data:()=>r})),metadata:{fromCache:false}})}catch(e){if(s.on&&s.err)s.err(e)}},
    refresh(){for(const s of this.subs)if(s.on)this.load(s)}};

  /* salons : canal temps réel Supabase, messages « broadcast » + présence pour savoir qui est là */
  const room={
    async join(name){
      try{await auth()}catch(e){}
      const c=client();if(!c)throw {code:'not_granted'};
      const peer=(crypto.randomUUID?crypto.randomUUID():Math.random().toString(36).slice(2)+Date.now().toString(36));
      const ch=c.channel('room:'+name,{config:{broadcast:{self:false,ack:false},presence:{key:peer}}});
      const H={},PH=[];const deliver=m=>(H[m.topic]||[]).slice().forEach(h=>{try{h(m)}catch(e){console.warn(e)}});
      const peersOf=list=>(list||[]).map(p=>({peer:p.peer})).filter(p=>p.peer&&p.peer!==peer);
      ch.on('broadcast',{event:'m'},({payload})=>{if(!payload||payload.p===peer)return;deliver({topic:payload.t,data:payload.d,peer:payload.p,isMe:false,sameTab:false})});
      ch.on('presence',{event:'join'},({newPresences})=>{const j=peersOf(newPresences);if(j.length)PH.forEach(h=>h({peers:[],joined:j,left:[],updated:[]}))});
      ch.on('presence',{event:'leave'},({leftPresences})=>{const l=peersOf(leftPresences);if(l.length)PH.forEach(h=>h({peers:[],joined:[],left:l,updated:[]}))});
      await new Promise((res,rej)=>{const t=setTimeout(()=>rej({code:'upstream_error'}),12000);
        ch.subscribe(async st=>{if(st==='SUBSCRIBED'){clearTimeout(t);try{await ch.track({peer})}catch(e){}res()}else if(st==='CHANNEL_ERROR'||st==='TIMED_OUT'){clearTimeout(t);rej({code:'upstream_error'})}})});
      let live=true;
      return{name,
        async emit(topic,data){if(!live)return;const d=JSON.parse(JSON.stringify(data));const r=await ch.send({type:'broadcast',event:'m',payload:{t:topic,d,p:peer}});
          setTimeout(()=>deliver({topic,data:d,peer,isMe:true,sameTab:true}),0);if(r&&r!=='ok'&&r!=='timed out')throw {code:'upstream_error'}},
        on(t,h){(H[t]=H[t]||[]).push(h);return()=>{H[t]=(H[t]||[]).filter(x=>x!==h)}},
        onPeers(h){PH.push(h);return()=>{const i=PH.indexOf(h);if(i>=0)PH.splice(i,1)}},
        peers(){return Object.values(ch.presenceState()).flat().map(p=>({peer:p.peer})).filter(p=>p.peer!==peer)},
        connected(){return live},onConnection(h){setTimeout(()=>h(true));return()=>{}},async presence(){},
        async leave(){live=false;try{await ch.untrack()}catch(e){}try{await c.removeChannel(ch)}catch(e){}}};
    }
  };
  /* compte e-mail + mot de passe : le compte invité devient un vrai compte (même identifiant), ou on se connecte à un compte existant */
  const ACC={
    async info(){const u=await auth().catch(()=>null);return u?{email:u.email||null,anon:!!u.is_anonymous||!u.email}:null},
    async signUp(email,pw){const c=client();await auth();
      let r=await c.auth.updateUser({email,password:pw});
      if(r.error&&/password/i.test(r.error.message||'')){r=await c.auth.updateUser({email});if(!r.error)r=await c.auth.updateUser({password:pw})}
      if(r.error)throw r.error;const u=r.data.user;if(!u||u.email!==email.toLowerCase()&&u.email!==email)throw {message:'confirm'};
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
    async signOut(){const c=client();try{await c.auth.signOut()}catch(e){}authP=null;const u=await auth();RANKS.refresh();return u}
  };
  /* la partie « Mon compte » n'apparaît que si Supabase crée les comptes sans e-mail de confirmation */
  fetch(URL+'/auth/v1/settings',{headers:{apikey:KEY}}).then(r=>r.json()).then(d=>{if(d&&d.mailer_autoconfirm)window.BLKACC=ACC}).catch(()=>{});
  window.claude={use:async n=>{if(!client())return null;return n==='room'?room:n==='db'?db:n==='user'?user:null}};
})();
