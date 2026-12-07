// Génère les icônes de l'appli à partir de tools/icon.html :  node tools/make_icons.js
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{
  const out=path.join(__dirname,'..','app','icons');fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch();
  const shots=[['icon-512.png',512,false],['icon-192.png',192,false],['apple-touch-icon.png',180,false],['favicon-32.png',32,false],['maskable-512.png',512,true]];
  for(const [name,size,pad] of shots){
    const pg=await b.newPage({viewport:{width:512,height:512},deviceScaleFactor:size/512});
    await pg.goto('file://'+path.join(__dirname,'icon.html'));await pg.evaluate(()=>document.fonts.ready);
    if(pad)await pg.evaluate(()=>document.getElementById('ic').classList.add('pad'));
    await pg.waitForTimeout(300);await (await pg.$('#ic')).screenshot({path:path.join(out,name)});await pg.close();
  }
  await b.close();console.log('icônes prêtes');
})();
