# éléments animés de chaque thème. Tout bouge avec transform/opacity (léger pour le téléphone).
# structure : <i class="sN"><u></u></i> ; i = déplacement, i::before = dessin, u = boule (texture qui défile), i::after = devant
import math,random
from deco_art import svg,star,heart,bolt,burst,burst2,lolli,candy,leafL,leafD,palm,sunset,doodle,H,ball,cut2
R=[];add=R.append
add("""
/* ===== éléments animés ===== */
.deco i,.deco u{position:absolute;display:none}
.deco i::before,.deco i::after{position:absolute;inset:0;background-repeat:no-repeat;background-position:center;background-size:contain}
.deco u{border-radius:50%;overflow:hidden}
.deco u::before{content:"";position:absolute;top:0;bottom:0;left:0;width:400%;background-size:50% 100%;animation:akTex 16s linear infinite}
.deco u::after{content:"";position:absolute;inset:0;border-radius:50%}
@keyframes akTex{to{transform:translateX(-50%)}}
@keyframes akR{0%{transform:translateX(-200px)}70%,100%{transform:translateX(calc(100vw + 60px))}}
@keyframes akL{0%{transform:translateX(calc(100vw + 60px))}70%,100%{transform:translateX(-240px)}}
@keyframes akBob{from{transform:translateY(-6px) rotate(-3deg)}to{transform:translateY(7px) rotate(3deg)}}
@keyframes akSway{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
@keyframes akSwing{from{transform:rotate(-13deg)}to{transform:rotate(13deg)}}
@keyframes akSpin{to{transform:rotate(360deg)}}
@keyframes akCoin{from{transform:scaleX(1)}to{transform:scaleX(-1)}}
@keyframes akFlap{from{transform:scaleX(1)}to{transform:scaleX(.28)}}
@keyframes akWing{from{transform:scaleY(1)}to{transform:scaleY(.35)}}
@keyframes akPulse{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}
@keyframes akPop{0%{transform:scale(0) rotate(-20deg);opacity:0}5%{transform:scale(1.25) rotate(4deg);opacity:1}8%,28%{transform:scale(1) rotate(-6deg);opacity:1}33%,100%{transform:scale(0) rotate(10deg);opacity:0}}
@keyframes akWig{0%,60%,100%{transform:rotate(-7deg) scale(1)}66%{transform:rotate(9deg) scale(1.12)}72%{transform:rotate(-10deg) scale(1.08)}78%{transform:rotate(6deg) scale(1.04)}}
@keyframes akRise{0%{transform:translateY(110vh)}100%{transform:translateY(-25vh)}}
@keyframes akFall{0%{transform:translate(0,-14vh) rotate(0)}100%{transform:translate(34px,112vh) rotate(720deg)}}
@keyframes akNod{0%,40%,100%{transform:rotate(-10deg)}50%,60%{transform:rotate(8deg) translateY(8px)}80%{transform:rotate(-22deg)}}
@keyframes akTw{from{opacity:1}to{opacity:.25}}
@keyframes akBlink{0%,49%{opacity:1}50%,100%{opacity:0}}
@media(prefers-reduced-motion:reduce){.deco i,.deco i::before,.deco i::after,.deco u::before{animation:none!important}}
""")
def sp(k,n,w,h,pos,art=None,out='',inn='',base='',extra=''):
    s=f"{H(k)} .deco .s{n}"
    add(f"{s}{{display:block;width:{w}px;height:{h}px;{pos}{('animation:'+out+';') if out else ''}{base}}}")
    if art:add(f"{s}::before{{content:\"\";background-image:{art};{('animation:'+inn+';') if inn else ''}{extra}}}")
OFF="transform:translateX(-240px);"   # position de repos hors écran pour ce qui traverse
def head(k,px):add(f"{H(k)} .g-head p{{max-width:min(30ch,calc(100% - {px}px))}}")
def pix(rows,pal,s=6):
    w=max(map(len,rows));return svg(w*s,len(rows)*s,''.join(f"<rect x='{x*s}' y='{y*s}' width='{s+.3}' height='{s+.3}' fill='{pal[c]}'/>" for y,r in enumerate(rows) for x,c in enumerate(r) if c in pal)," shape-rendering='crispEdges'")
# ---------- ESPACE
def bands(cs,spots):
    y=0;b=''
    for c,h in cs:b+=f"<rect y='{y}' width='400' height='{h+.5}' fill='{c}'/>";y+=h
    return svg(400,200,b+''.join(f"<ellipse cx='{x}' cy='{yy}' rx='{rx}' ry='{ry}' fill='{c}'/>" for x,yy,rx,ry,c in spots)," preserveAspectRatio='none'")
tex1=bands([('#8f73ff',26),('#7a5cff',30),('#a78fff',18),('#6a48ee',34),('#8f73ff',22),('#5a38d8',30),('#7a5cff',40)],[(90,90,46,13,'#c9bcff'),(90,90,26,7,'#ffd6f0'),(270,52,30,7,'#b9a8ff'),(320,140,40,9,'#4a2bc0'),(180,164,34,7,'#a78fff')])
tex2=bands([('#ff9d5c',200)],[(50,60,34,22,'#f07f3c'),(150,120,44,28,'#f07f3c'),(250,50,26,18,'#ffbe8a'),(330,130,38,26,'#e56f30'),(200,176,40,14,'#ffbe8a'),(96,160,20,14,'#e56f30')])
ringB=svg(300,200,"<defs><linearGradient id='r'><stop offset='0' stop-color='#5ce1ff' stop-opacity='.25'/><stop offset='.5' stop-color='#ffd84d'/><stop offset='1' stop-color='#ff5fa2' stop-opacity='.6'/></linearGradient></defs><path d='M12 100a138 30 0 0 1 276 0' fill='none' stroke='url(#r)' stroke-width='13'/>")
ringF=svg(300,200,"<defs><linearGradient id='r'><stop offset='0' stop-color='#5ce1ff' stop-opacity='.5'/><stop offset='.5' stop-color='#ffe48a'/><stop offset='1' stop-color='#ff5fa2' stop-opacity='.8'/></linearGradient></defs><path d='M12 100a138 30 0 0 0 276 0' fill='none' stroke='url(#r)' stroke-width='13'/>")
moon=svg(60,60,"<defs><radialGradient id='m' cx='.35' cy='.3' r='.8'><stop offset='0' stop-color='#fff'/><stop offset='.6' stop-color='#c9cfe8'/><stop offset='1' stop-color='#6d7399'/></radialGradient></defs><circle cx='30' cy='30' r='26' fill='url(#m)'/><g fill='#9aa1c4'><circle cx='22' cy='24' r='5'/><circle cx='38' cy='36' r='6'/><circle cx='36' cy='18' r='3'/></g>")
ufo=svg(180,110,"<defs><linearGradient id='u' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#dfe6ff'/><stop offset='1' stop-color='#7c86b8'/></linearGradient></defs><path d='M60 52a30 34 0 0 1 60 0z' fill='#5ce1ff' fill-opacity='.75'/><path d='M72 38a20 20 0 0 1 14-14' stroke='#fff' stroke-width='4' fill='none' stroke-linecap='round'/><circle cx='90' cy='44' r='10' fill='#3ee6b0'/><circle cx='86' cy='42' r='2.4' fill='#070b24'/><circle cx='94' cy='42' r='2.4' fill='#070b24'/><ellipse cx='90' cy='62' rx='80' ry='20' fill='url(#u)'/><ellipse cx='90' cy='72' rx='44' ry='11' fill='#4a5288'/><g fill='#ffd84d'><circle cx='30' cy='63' r='5'/><circle cx='60' cy='70' r='5'/><circle cx='90' cy='72' r='5'/><circle cx='120' cy='70' r='5'/><circle cx='150' cy='63' r='5'/></g>")
rocket=svg(90,150,"<path d='M45 4C68 26 72 62 66 96H24C18 62 22 26 45 4Z' fill='#f4f6ff'/><path d='M45 4C54 13 60 24 64 36H26C30 24 36 13 45 4Z' fill='#ff5fa2'/><circle cx='45' cy='56' r='11' fill='#5ce1ff' stroke='#7a5cff' stroke-width='5'/><path d='M24 72L6 104l20-6zM66 72l18 32-20-6z' fill='#ff5fa2'/><rect x='30' y='96' width='30' height='8' rx='3' fill='#7c86b8'/>")
flame=svg(90,150,"<path d='M31 104c0 22 8 30 14 44 6-14 14-22 14-44z' fill='#ff8a4c'/><path d='M37 104c0 14 4 20 8 28 4-8 8-14 8-28z' fill='#ffe48a'/>")
def planet(k,n,size,pos,tex,ring,dur,tdur,out):
    s=f"{H(k)} .deco .s{n}"
    add(f"{s}{{display:block;width:{size*2.1:.0f}px;height:{size*1.4:.0f}px;{pos}animation:{out} {dur}s ease-in-out infinite alternate}}")
    if ring:add(f"{s}::before{{content:\"\";background-image:{ringB}}}{s}::after{{content:\"\";background-image:{ringF}}}")
    add(f"{s} u{{display:block;width:{size}px;height:{size}px;left:50%;top:50%;margin:-{size/2:.0f}px 0 0 -{size/2:.0f}px}}{s} u::before{{background-image:{tex};animation-duration:{tdur}s}}{s} u::after{{background:radial-gradient(circle at 32% 28%,rgba(255,255,255,.45),transparent 34%),radial-gradient(circle at 34% 30%,transparent 48%,rgba(7,11,36,.78) 100%)}}")
add("@keyframes akPl{from{transform:translate(4px,-7px) rotate(-20deg)}to{transform:translate(-14px,12px) rotate(-12deg)}}@keyframes akPl2{from{transform:translate(-8px,14px)}to{transform:translate(20px,-16px)}}@keyframes akOx{from{transform:translateX(-86px)}to{transform:translateX(86px)}}@keyframes akOy{from{transform:translateY(-22px)}to{transform:translateY(22px)}}@keyframes akOz{0%,49.9%{z-index:3}50%,100%{z-index:0}}@keyframes akRk{0%{transform:translate(-120px,30vh) rotate(38deg)}55%,100%{transform:translate(calc(100vw + 120px),-88vh) rotate(38deg)}}")
planet('espace',1,96,"top:0;right:-34px;z-index:1;",tex1,True,8,14,'akPl')
planet('espace',2,150,"bottom:5%;left:-128px;z-index:1;",tex2,False,13,26,'akPl2')
sp('espace',3,24,24,"top:56px;right:56px;",moon,"akOx 4.5s ease-in-out infinite alternate,akOz 9s linear infinite","akOy 4.5s ease-in-out -2.25s infinite alternate")
sp('espace',4,92,56,"top:78%;left:0;z-index:2;",ufo,"akL 15s linear -4s infinite","akBob 1.3s ease-in-out infinite alternate",OFF)
sp('espace',5,46,77,"bottom:0;left:0;z-index:2;",rocket,"akRk 17s ease-in -6s infinite","",OFF)
add(f"{H('espace')} .deco .s5::after{{content:\"\";background-image:{flame};transform-origin:50% 68%;animation:akWing .14s linear infinite alternate}}{H('espace')} .deco .d4{{display:none}}")
head('espace',92)
add(':where(.th){--dcase:none;--dls:0;--dsz:1;--dw:400;--tstroke:0 transparent;--tsh:none;--pbd:0 solid transparent;--bgimg:none}')   # vignettes : ne pas hériter du thème en cours
# ciel : étoiles au hasard (pas de grille), plus serrées le long d'une bande façon voie lactée
def sky(seed,n,W=760,Ht=1080,big=0,k=1):
    r=random.Random(seed);G={};pts=[]
    while len(pts)<n:
        x,y=r.uniform(0,W),r.uniform(0,Ht);d=abs((y-Ht*.16)-(x*.95))/230   # distance à la bande
        if r.random()>.34+.66*math.exp(-d*d):continue
        if any((x-a)**2+(y-b)**2<49 for a,b in pts[-60:]):continue
        pts.append((x,y));w=r.choices([.9,1.3,1.8,2.6,3.6],[44,30,16,8,2])[0]
        c=r.choices(['#fff','#cfd9ff','#ffe9c4','#ffd0dc'],[56,24,14,6])[0];o=round(min(1,r.uniform(.3,1)*k),1)
        G.setdefault((w,c,o),[]).append(f'M{x:.0f} {y:.0f}h0')
    b="<g fill='none' stroke-linecap='round'>"+''.join(f"<path d='{''.join(v)}' stroke='{c}' stroke-width='{w}' stroke-opacity='{o}'/>" for (w,c,o),v in G.items())+"</g>"
    for _ in range(big):
        x,y,q=r.uniform(20,W-20),r.uniform(20,Ht-20),r.uniform(6,12);c=r.choice(['#fff','#cfe0ff','#ffe9c4'])
        b+=f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{q*.75:.1f}' fill='{c}' fill-opacity='.14'/><path d='M{x:.1f} {y-q:.1f}Q{x:.1f} {y:.1f} {x+q:.1f} {y:.1f}Q{x:.1f} {y:.1f} {x:.1f} {y+q:.1f}Q{x:.1f} {y:.1f} {x-q:.1f} {y:.1f}Q{x:.1f} {y:.1f} {x:.1f} {y-q:.1f}Z' fill='{c}'/>"
    return svg(W,Ht,b)
add(f"""[data-skin=espace]{{--bgimg:{sky(11,520,k=.95)};--play:{sky(5,150,1100,560,5)} 50% 50%/1100px 560px,radial-gradient(ellipse at 50% 50%,transparent 50%,rgba(7,11,36,.38))}}
[data-skin=espace] body,[data-skin=espace].th,[data-skin=espace] .g-theme{{background-size:760px 1080px;background-position:0 0}}
[data-skin=espace].th,[data-skin=espace] .g-theme{{background-position:-150px -210px}}
{H('espace')} .deco .d2{{background:{sky(23,130,big=8,k=1.3)} 0 0/760px 1080px;animation-duration:4.6s}}
{H('espace')} .deco .d3{{background:{sky(42,130,big=7,k=1.3)} 0 0/760px 1080px;animation-duration:6.8s}}""")
# ---------- NOËL
deer=lambda x:f"<g transform='translate({x} 0)'><path d='M20 62c0-14 34-14 44-4l10-16 12 2 2 10-10 4-6 18c-6 8-40 10-52-14z' fill='#8a5a34'/><path d='M28 74l-6 24M40 78l2 22M60 76l10 20M68 72l14 16' stroke='#6d4526' stroke-width='5' stroke-linecap='round'/><path d='M80 42c-4-12-14-12-16-22M82 42c2-12 10-12 12-22M72 28l-10-2M88 28l10-4' stroke='#5a3a1e' stroke-width='3.4' stroke-linecap='round' fill='none'/><circle cx='88' cy='50' r='4.4' fill='#ff3b3b'/><circle cx='80' cy='46' r='1.8' fill='#1a1010'/></g>"
sleigh=svg(420,140,"<path d='M150 70H330' stroke='#f2c14e' stroke-width='3'/>"+deer(176)+deer(276)+"<path d='M20 60c0 30 10 44 40 44h70c18 0 26-16 24-40h-30l-8 16H62c-10 0-14-20-14-30z' fill='#d7263d' stroke='#f2c14e' stroke-width='4'/><path d='M24 118h120c14 0 20-8 20-16M50 104v14M118 104v14' stroke='#f2c14e' stroke-width='5' fill='none' stroke-linecap='round'/><path d='M40 60c-8-34 26-44 36-18l4 22z' fill='#8a5a34'/><circle cx='100' cy='34' r='15' fill='#ffd9b8'/><path d='M84 36c0 26 34 26 34 0-6 6-28 6-34 0z' fill='#fff'/><path d='M84 28c4-24 30-24 34-4l12 8-8 2c-10-8-26-10-38-6z' fill='#d7263d'/><circle cx='130' cy='33' r='5' fill='#fff'/><path d='M80 78c0-28 42-28 42 0z' fill='#d7263d'/>")
bauble=lambda c,d:svg(80,190,f"<path d='M40 0V110' stroke='#f2c14e' stroke-width='3'/><rect x='32' y='106' width='16' height='12' rx='3' fill='#f2c14e'/><circle cx='40' cy='148' r='32' fill='{c}'/><path d='M10 140q30 18 60 0M9 156q31 18 62 0' stroke='{d}' stroke-width='5' fill='none'/><ellipse cx='28' cy='134' rx='8' ry='5' fill='#fff' fill-opacity='.7' transform='rotate(-35 28 134)'/>")
snowman=svg(170,220,"<circle cx='85' cy='160' r='56' fill='#fff'/><circle cx='85' cy='86' r='38' fill='#fff'/><path d='M48 112q37 22 74 0l2 14q-40 20-78 0z' fill='#d7263d'/><path d='M108 120l14 38 14-6-12-38z' fill='#d7263d'/><path d='M50 52h70M60 52V14h50v38z' stroke='#1a2a23' stroke-width='8' stroke-linejoin='round' fill='#1a2a23'/><path d='M60 42h50' stroke='#d7263d' stroke-width='8'/><circle cx='72' cy='78' r='5' fill='#1a2a23'/><circle cx='98' cy='78' r='5' fill='#1a2a23'/><path d='M84 88l34 8-34 6z' fill='#ff8a3d'/><path d='M30 150L4 118M6 132l-4-4M140 150l26-34M160 128l8-2' stroke='#6d4526' stroke-width='6' stroke-linecap='round'/><circle cx='85' cy='146' r='5' fill='#1a2a23'/><circle cx='85' cy='170' r='5' fill='#1a2a23'/>")
sp('noel',1,190,63,"top:64px;left:0;",sleigh,"akR 15s linear -3s infinite","akBob 1.5s ease-in-out infinite alternate",OFF)
sp('noel',2,120,155,"bottom:52px;right:18px;",snowman,"","akSway 2.4s ease-in-out infinite alternate",'',"transform-origin:50% 95%;")
sp('noel',3,46,109,"top:18px;right:20px;",bauble('#d7263d','#ffb3bb'),"","akSwing 2.2s ease-in-out infinite alternate",'',"transform-origin:50% 0;")
sp('noel',4,34,81,"top:18px;right:70px;",bauble('#f2c14e','#fff2c9'),"","akSwing 1.8s ease-in-out -.7s infinite alternate",'',"transform-origin:50% 0;")
sp('noel',5,150,50,"bottom:26%;left:0;",sleigh,"akR 21s linear -13s infinite","akBob 1.7s ease-in-out infinite alternate",OFF)
head('noel',96)
# ---------- COUCHER DE SOLEIL
gull=svg(120,60,"<path d='M4 34Q30 0 58 32 88 0 116 34 90 18 60 46 30 18 4 34Z' fill='#3d1a4a'/>")
boat=svg(150,130,"<path d='M76 6V88' stroke='#3d1a4a' stroke-width='5'/><path d='M82 12C120 40 128 66 128 82H82Z' fill='#fff1e0'/><path d='M70 24C44 46 34 66 32 82H70Z' fill='#e8552a'/><path d='M14 92H138L120 120H34Z' fill='#3d1a4a'/>")
cloud=lambda c,o=1:svg(200,90,f"<path d='M40 80C10 80 8 46 38 44 40 14 84 4 100 30 124 10 160 26 156 50 188 48 192 80 162 80Z' fill='{c}' fill-opacity='{o}'/>")
frond=svg(200,200,"<g fill='#3d1a4a'>"+''.join(f"<path d='M196 4Q{120-a*8} {30+a*26} {x} {y} Q{140-a*6} {60+a*24} 196 4Z'/>" for a,x,y in [(0,20,40),(1,14,100),(2,50,150),(3,104,184)])+"</g>")
add("@keyframes akSun{from{transform:translateY(26px)}to{transform:translateY(-46px)}}@keyframes akCl{from{transform:translateX(-30px)}to{transform:translateX(70px)}}")
add(f"{H('ete')} .deco .d1{{background:linear-gradient(180deg,#ffe3b8 0%,#ffc79a 32%,#ff9f8c 62%,#f77ba2 84%,#b85aa8 100%)}}{H('ete')} .deco .d2{{display:none}}")
sp('ete',1,500,500,"bottom:-190px;left:50%;margin-left:-250px;",sunset,"akSun 16s ease-in-out infinite alternate")
sp('ete',2,210,274,"bottom:-30px;left:-54px;",palm('#3d1a4a'),"","akSway 5s ease-in-out infinite alternate",'',"transform-origin:48% 100%;")
sp('ete',3,200,261,"bottom:-56px;right:-58px;",palm('#5a2560',True),"","akSway 6s ease-in-out -2s infinite alternate",'',"transform-origin:52% 100%;")
sp('ete',4,84,73,"bottom:16px;left:0;",boat,"akR 38s linear -12s infinite","akBob 2.2s ease-in-out infinite alternate",OFF)
sp('ete',5,44,22,"top:22px;left:0;",gull,"akR 14s linear -5s infinite","akWing .45s ease-in-out infinite alternate",OFF)
sp('ete',6,30,15,"top:54px;left:0;",gull,"akR 17s linear -7.5s infinite","akWing .38s ease-in-out infinite alternate",OFF)
sp('ete',7,150,150,"top:-26px;right:-34px;",frond,"","akSway 4.4s ease-in-out infinite alternate",'',"transform-origin:100% 0;")
sp('ete',8,38,19,"top:46%;left:0;",gull,"akL 19s linear -2s infinite","akWing .42s ease-in-out infinite alternate",OFF)
head('ete',84)
# ---------- JUNGLE
add("@keyframes akFly{0%{transform:translate(20px,120px)}25%{transform:translate(40vw,40px)}50%{transform:translate(78vw,110px)}75%{transform:translate(46vw,20px)}100%{transform:translate(20px,120px)}}@keyframes akTou{0%,30%,100%{transform:rotate(0)}36%,48%{transform:rotate(-12deg)}54%,70%{transform:rotate(9deg) translateY(3px)}}")
toucan=svg(180,180,"<path d='M10 156q80-14 164 2' stroke='#6d4526' stroke-width='13' stroke-linecap='round' fill='none'/><path d='M150 152l24-26-4 28z' fill='#2f8a52'/><path d='M66 60c40-16 74 14 74 54 0 28-16 40-38 40-32 0-50-24-46-58z' fill='#14181c'/><path d='M120 132l34 40-46-20z' fill='#14181c'/><path d='M66 66c16-10 32 2 34 20 2 20-14 32-30 26-14-6-16-36-4-46z' fill='#fff7d6'/><path d='M70 58C44 40 8 52 6 86c20-12 40-10 60-6z' fill='#ff9f1c'/><path d='M66 80C46 76 26 74 6 86c2 8 6 10 10 8 18-6 36-4 50-4z' fill='#e4572e'/><circle cx='80' cy='66' r='11' fill='#46b5d1'/><circle cx='80' cy='66' r='6' fill='#0a0a0a'/><circle cx='78' cy='64' r='2' fill='#fff'/><path d='M88 152v12M102 152v12' stroke='#ff9f1c' stroke-width='5' stroke-linecap='round'/>")
bfly=lambda a,b:svg(100,80,f"<g stroke='#14181c' stroke-width='2'><path d='M48 40C40 6 4 2 6 28c0 14 26 20 42 12zM52 40C60 6 96 2 94 28c0 14-26 20-42 12z' fill='{a}'/><path d='M48 42C30 44 14 52 20 68c8 12 26-4 28-26zM52 42c18 2 34 10 28 26-8 12-26-4-28-26z' fill='{b}'/></g><path d='M50 26V64' stroke='#14181c' stroke-width='6' stroke-linecap='round'/><path d='M49 28Q44 16 38 14M51 28q5-12 11-14' stroke='#14181c' stroke-width='2' fill='none'/>")
add(f"{H('jungle')} .deco .d2{{display:none}}")
for n,w,pos,art,o,d in [(1,240,"top:-84px;right:-84px;",leafL,'60% 100%',5),(2,230,"bottom:20%;right:-120px;",leafD,'100% 60%',6),(3,220,"top:36%;left:-116px;",leafL,'0 60%',5.6),(4,260,"bottom:-84px;left:-92px;",leafD,'30% 100%',6.4),(5,240,"bottom:-90px;right:-90px;",leafL,'60% 100%',5.2)]:
    sp('jungle',n,w,w,pos,art,"",f"akSway {d}s ease-in-out -{n}s infinite alternate",'',f"transform-origin:{o};")
sp('jungle',6,88,88,"top:26px;right:4px;z-index:2;",toucan,"","akTou 6s ease-in-out infinite",'',"transform-origin:55% 88%;")
sp('jungle',7,38,30,"top:0;left:0;z-index:2;",bfly('#46b5d1','#7fd6ec'),"akFly 17s ease-in-out infinite","akFlap .16s linear infinite alternate")
sp('jungle',8,34,27,"top:58%;left:0;z-index:2;",bfly('#ff9f1c','#ffd23f'),"akFly 21s ease-in-out -8s infinite","akFlap .18s linear infinite alternate")
head('jungle',96)
# ---------- DISCO
random.seed(9)
facT=svg(408,204,"<rect width='408' height='204' fill='#8a4f28'/>"+''.join(f"<rect x='{x+1}' y='{y+1}' width='15' height='15' fill='{random.choice(['#fff','#ffe9c7','#ffd25a','#e2a35e','#c07a3e','#a8602e','#ff9ab0','#9adcf5'])}' fill-opacity='{random.choice([.35,.6,.85,1])}'/>" for y in range(0,204,17) for x in range(0,408,17))," preserveAspectRatio='none'")
note=lambda c:svg(70,90,f"<path d='M24 70V18l36-10v50' stroke='{c}' stroke-width='8' fill='none' stroke-linejoin='round'/><ellipse cx='15' cy='71' rx='13' ry='10' fill='{c}'/><ellipse cx='50' cy='60' rx='13' ry='10' fill='{c}'/>")
floor2=svg(160,160,''.join(f"<rect x='{x+3}' y='{y+3}' width='74' height='74' rx='6' fill='{c}'/>" for x,y,c in [(0,0,'#e85d75'),(80,0,'#8ac926'),(0,80,'#ffb627'),(80,80,'#3fa7d6')]))
s=f"{H('disco')} .deco"
add("@keyframes akLt{0%{transform:translate(0,0)}25%{transform:translate(46vw,18vh)}50%{transform:translate(70vw,52vh)}75%{transform:translate(20vw,66vh)}100%{transform:translate(0,0)}}")
add(f"""{s} .d2{{display:none}}{s} .d4{{opacity:.55}}{s} .d4::after{{content:"";position:absolute;inset:0;background:{floor2} 50% 0/120px 120px;animation:akBlink 1.1s linear infinite}}
{s} .s1{{display:block;width:112px;height:150px;top:-6px;right:10px;z-index:2}}{s} .s1::before{{content:"";background:linear-gradient(#ffe9c7,#ffe9c7) 50% 0/3px 40px no-repeat}}
{s} .s1 u{{display:block;width:108px;height:108px;left:2px;top:38px}}{s} .s1 u::before{{background-image:{facT};animation-duration:9s}}{s} .s1 u::after{{background:radial-gradient(circle at 34% 28%,rgba(255,255,255,.75),transparent 26%),radial-gradient(circle at 38% 34%,transparent 46%,rgba(45,16,8,.8) 100%)}}""")
for n,c,d,dl in [(2,'255,79,125',15,0),(3,'63,167,214',19,-7),(4,'255,210,90',17,-12)]:
    add(f"{s} .s{n}{{display:block;width:130px;height:130px;top:0;left:0;border-radius:50%;background:radial-gradient(circle,rgba({c},.55),rgba({c},.18) 45%,transparent 68%);animation:akLt {d}s ease-in-out {dl}s infinite}}")
for n,x,c,d,dl in [(5,6,'#ffd25a',9,-1),(6,48,'#ff7a9a',11,-5),(7,88,'#9adcf5',10,-8)]:
    sp('disco',n,30,38,f"top:0;left:{x}%;",note(c),f"akRise {d}s linear {dl}s infinite","akSwing 1s ease-in-out infinite alternate","")
add(f"{H('disco')} .g-head{{padding-right:0}}");head('disco',124)
# ---------- PLATEAU TÉLÉ
star3=svg(120,120,f"<polygon points='{star(60,64,5,54,24)}' fill='#a34a0c'/><polygon points='{star(60,58,5,54,24)}' fill='#ffc93c' stroke='#ffe99a' stroke-width='4' stroke-linejoin='round'/><polygon points='{star(60,58,5,30,13)}' fill='#ffe99a'/>")
sp('plateau',1,70,70,"top:34px;right:32px;z-index:2;",star3,"akBob 1.8s ease-in-out infinite alternate","akCoin 1.5s ease-in-out infinite alternate")
for n,x,c,d,dl,w,h in [(2,12,'#ff6fb5',8,-1,10,16),(3,30,'#ffc93c',10,-6,12,12),(4,48,'#22d39b',9,-3,9,18),(5,66,'#3fd0ff',11,-8,12,12),(6,80,'#ff5c6c',8.5,-5,10,16),(7,92,'#fff',10.5,-2,9,14),(8,4,'#9b7bff',12,-9,11,15)]:
    add(f"{H('plateau')} .deco .s{n}{{display:block;top:0;left:{x}%;width:{w}px;height:{h}px;border-radius:2px;background:{c};animation:akFall {d}s linear {dl}s infinite}}")
head('plateau',78)
# ---------- BD
add(f"{H('bd')} .deco .d2{{display:none}}")
sp('bd',1,250,250,"top:-62px;right:-58px;",burst,"","akPulse 1.6s ease-in-out infinite")
sp('bd',5,210,210,"bottom:-60px;left:-66px;",burst2,"","akPulse 1.9s ease-in-out infinite")
for n,t,pos,sz,c,d,dl in [(2,'BAM !',"top:38px;right:18px;",37,'#e63946',7.5,0),(3,'POW !',"top:38px;right:16px;",37,'#00b4d8',7.5,2.5),(4,'ZAP !',"top:38px;right:20px;",37,'#ff9f1c',7.5,5),(6,'BOUM !',"bottom:44px;left:10px;",38,'#ffd60a',5,1)]:
    add(f"{H('bd')} .deco .s{n}{{display:block;{pos}z-index:2;opacity:0;font:italic 400 {sz}px/1.1 'Bangers',sans-serif;color:{c};-webkit-text-stroke:5px #111;paint-order:stroke fill;white-space:nowrap;animation:akPop {d}s linear {dl}s infinite}}{H('bd')} .deco .s{n}::before{{content:\"{t}\";position:static}}")
add("@media(prefers-reduced-motion:reduce){"+H('bd')+" .deco .s2{opacity:1}}")
head('bd',104)
# ---------- STICKERS
smile=svg(120,120,"<circle cx='60' cy='60' r='54' fill='#fff'/><circle cx='60' cy='60' r='46' fill='#2fc77a' stroke='#1a1423' stroke-width='5'/><path d='M36 48l16 6M84 48l-16 6' stroke='#1a1423' stroke-width='6' stroke-linecap='round'/><path d='M34 66q26 34 52 0z' fill='#1a1423'/><path d='M46 78q14 12 28 0-14-6-28 0z' fill='#ff5c8a'/>")
sth=svg(110,120,f"<path d='{heart(55,14,92)}' fill='#ff5c8a' stroke='#fff' stroke-width='16' stroke-linejoin='round'/><path d='{heart(55,14,92)}' fill='#ff5c8a' stroke='#1a1423' stroke-width='5' stroke-linejoin='round'/><ellipse cx='32' cy='40' rx='9' ry='6' fill='#fff' transform='rotate(-35 32 40)'/>")
stb=svg(110,120,f"<path d='{bolt(14,10,96)}' fill='#3d7bff' stroke='#fff' stroke-width='16' stroke-linejoin='round'/><path d='{bolt(14,10,96)}' fill='#3d7bff' stroke='#1a1423' stroke-width='5' stroke-linejoin='round'/>")
sts=svg(120,120,f"<polygon points='{star(60,62,5,50,24)}' fill='#ff8a2b' stroke='#fff' stroke-width='16' stroke-linejoin='round'/><polygon points='{star(60,62,5,50,24)}' fill='#ff8a2b' stroke='#1a1423' stroke-width='5' stroke-linejoin='round'/>")
for n,w,pos,a,d,dl in [(1,76,"top:20px;right:14px;",smile,4,0),(2,64,"bottom:26px;left:14px;",sth,5,-1.4),(3,66,"bottom:120px;right:18px;",stb,4.6,-2.6),(4,70,"bottom:16px;right:32%;",sts,5.4,-3.3),(5,52,"bottom:190px;left:20%;",smile,4.4,-3)]:sp('stickers',n,w,w,pos,a,"",f"akWig {d}s ease-in-out {dl}s infinite")
add(f"{H('stickers')} .g-head p{{max-width:min(30ch,calc(100% - 60px))}}")
# ---------- PASTEL
face=svg(200,120,"<path d='M46 104C10 104 6 62 42 58 46 22 92 12 110 40 136 20 172 36 168 64 198 66 198 104 166 104Z' fill='#fff'/><circle cx='84' cy='70' r='5' fill='#6a4a8a'/><circle cx='126' cy='70' r='5' fill='#6a4a8a'/><path d='M96 80q9 9 18 0' stroke='#6a4a8a' stroke-width='4' fill='none' stroke-linecap='round'/><ellipse cx='70' cy='82' rx='9' ry='5' fill='#ffb3d1'/><ellipse cx='140' cy='82' rx='9' ry='5' fill='#ffb3d1'/>")
sp('pastel',1,112,67,"top:34px;right:8px;",face,"akCl2 7s ease-in-out infinite alternate","akBob 2.4s ease-in-out infinite alternate")
add("@keyframes akCl2{from{transform:translateX(8px)}to{transform:translateX(-12px)}}")
sp('pastel',2,150,68,"bottom:12%;left:0;",cloud('#fff',.8),"akR 44s linear -10s infinite","akBob 3s ease-in-out infinite alternate",OFF)
for n,x,w,d,dl in [(3,5,30,15,-2),(4,28,20,12,-7),(5,52,38,18,-11),(6,76,24,14,-4),(7,92,32,17,-13),(8,42,16,11,-9)]:
    add(f"{H('pastel')} .deco .s{n}{{display:block;top:0;left:{x}%;width:{w}px;height:{w}px;border-radius:50%;background:radial-gradient(circle at 32% 28%,#fff 0 9%,rgba(255,255,255,.25) 22%,rgba(255,196,225,.35) 62%,rgba(180,170,255,.6) 100%);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.8);animation:akRise {d}s linear {dl}s infinite}}")
head('pastel',116)
# ---------- ARCADE
crit=pix(["......r.....","......y.....","..yyyyyyyyy.","..ycccccccy.","..ycbccbccy.","..ycccccccy.","..yyyyyyyyy.","y...ppppp..y","yyyyppwppyyy","....ppppp...","....y...y...","...yy...yy.."],{'y':'#ffe600','c':'#00e5ff','b':'#0d0d1a','p':'#ff2e88','w':'#ffffff','r':'#ff3355'})
ship=pix(["....y.......","...yyy......","cccccccccw..","ccccccccccww","cccccccccw..","...yyy......","....y......."],{'c':'#00e5ff','w':'#ffffff','y':'#ff2e88'})
coin=pix([".yyyy.","yywwyy","ywyyyy","ywyyyy","yyyyyy",".yyyy."],{'y':'#ffe600','w':'#fff7b0'})
sp('arcade',1,64,54,"top:52px;right:16px;",crit,"akStep 3s steps(5,end) infinite alternate","akCrit .5s steps(1) infinite")
add("@keyframes akStep{from{transform:translateX(10px)}to{transform:translateX(-22px)}}@keyframes akCrit{50%{transform:scaleX(-1) translateY(-5px)}}")
sp('arcade',2,78,45,"top:15%;left:0;",ship,"akR 11s linear -2s infinite","akBob .9s steps(3) infinite alternate",OFF)
sp('arcade',3,78,45,"bottom:16%;left:0;",ship,"akR 15s linear -9s infinite","akBob .9s steps(3) infinite alternate",OFF)
for n,pos,d in [(4,"bottom:7%;left:12%;",0),(5,"bottom:7%;left:46%;",-.3),(6,"bottom:7%;left:80%;",-.6)]:sp('arcade',n,30,30,pos,coin,"","akCoin .9s steps(5) infinite alternate".replace('infinite',f'{d}s infinite'))
a=H('arcade')+' .deco .d2'
add(f"{a}{{background:none;overflow:hidden;animation:none}}{a}::before{{content:\"\";position:absolute;inset:-34px 0 0;background:linear-gradient(rgba(255,46,136,.85) 2px,transparent 2px) 0 0/100% 34px,linear-gradient(90deg,rgba(0,229,255,.55) 2px,transparent 2px) 50% 0/56px 100%;animation:akGd 1.4s linear infinite}}@keyframes akGd{{to{{transform:translateY(34px)}}}}")
head('arcade',86)
# ---------- GRAFFITI
can=svg(110,190,"<rect x='26' y='62' width='58' height='118' rx='10' fill='#f4f4f4'/><rect x='26' y='88' width='58' height='60' fill='#ff3fa4'/><path d='M34 132l10-30 8 20 8-20 12 30' stroke='#fff' stroke-width='6' fill='none' stroke-linejoin='round' stroke-linecap='round'/><path d='M30 62c2-18 48-18 50 0z' fill='#c4c4c8'/><rect x='44' y='28' width='22' height='22' rx='4' fill='#232327'/><rect x='38' y='34' width='8' height='7' fill='#ff3fa4'/><rect x='32' y='66' width='8' height='108' rx='4' fill='#fff' fill-opacity='.6'/>")
puff=svg(140,120,"<g fill='#ff3fa4'><circle cx='90' cy='60' r='22' fill-opacity='.5'/><circle cx='56' cy='46' r='26' fill-opacity='.4'/><circle cx='52' cy='80' r='24' fill-opacity='.4'/><circle cx='24' cy='62' r='22' fill-opacity='.28'/></g>")
add("@keyframes akShk{0%,55%,100%{transform:rotate(-14deg)}58%,64%,70%,76%{transform:rotate(-24deg) translateY(-7px)}61%,67%,73%{transform:rotate(-6deg) translateY(6px)}}@keyframes akPuf{0%,4%{transform:scale(.2);opacity:0}12%{opacity:1}42%{transform:scale(1.15);opacity:.85}54%,100%{transform:scale(1.4);opacity:0}}@keyframes akDrip{0%{transform:scaleY(.04);opacity:1}70%{transform:scaleY(1);opacity:1}88%{transform:scaleY(1);opacity:1}100%{transform:scaleY(1);opacity:0}}")
sp('graffiti',1,54,93,"top:44px;right:8px;z-index:2;",can,"","akShk 5s ease-in-out infinite",'',"transform-origin:50% 90%;")
sp('graffiti',2,84,72,"top:30px;right:52px;z-index:2;",puff,"","akPuf 5s ease-out infinite",'',"transform-origin:100% 50%;")
for n,pos,h,c,d,dl in [(3,"top:150px;right:34px;",150,'#2f6bff',9,0),(4,"top:52%;left:16px;",170,'#ff3fa4',11,-4),(5,"top:54%;left:62px;",110,'#ff3fa4',8,-2),(6,"bottom:-10px;right:46px;",96,'#c6ff00',10,-6),(7,"top:120px;right:92px;",70,'#2f6bff',7,-3)]:
    add(f"{H('graffiti')} .deco .s{n}{{display:block;{pos}width:11px;height:{h}px;border-radius:6px;background:{c};transform-origin:50% 0;animation:akDrip {d}s ease-in {dl}s infinite}}")
head('graffiti',74)
# ---------- PAPIER
sh="<defs><filter id='s' x='-30%' y='-30%' width='160%' height='160%'><feDropShadow dx='3' dy='5' stdDeviation='2.5' flood-opacity='.35'/></filter></defs>"
psun=svg(200,200,sh+f"<g filter='url(#s)'><polygon points='{star(100,100,14,86,62)}' fill='#e8b931'/><circle cx='100' cy='100' r='46' fill='#f7d65a'/></g>")
pcl=svg(200,110,sh+"<path filter='url(#s)' d='M44 92C12 92 12 56 42 54 46 20 88 14 104 38 128 20 160 34 156 58 186 58 188 92 160 92Z' fill='#f7f1e3'/>")
plane=svg(170,110,sh+"<g filter='url(#s)'><path d='M8 56L158 12 96 92 72 66z' fill='#f7f1e3'/><path d='M158 12L72 66l4 32 14-24z' fill='#d9cfb8'/><path d='M158 12L72 66 8 56z' fill='#fffaf0'/></g>")
pstar=svg(120,120,sh+f"<polygon filter='url(#s)' points='{star(60,62,5,50,24)}' fill='#d94032'/>")
add("@keyframes akPln{0%{transform:translate(-190px,70px) rotate(4deg)}22%{transform:translate(34vw,96px) rotate(10deg)}30%{transform:translate(52vw,44px) rotate(-60deg)}36%{transform:translate(44vw,2px) rotate(-180deg)}42%{transform:translate(34vw,46px) rotate(-300deg)}50%{transform:translate(50vw,84px) rotate(-356deg)}72%,100%{transform:translate(calc(100vw + 80px),-30px) rotate(-372deg)}}")
add(f"{H('papier')} .deco .d2{{background:{cut2} -44px calc(100% + 36px)/240px no-repeat}}")
sp('papier',1,104,104,"top:-14px;right:-16px;",psun,"","akSpin 40s linear infinite")
sp('papier',2,118,65,"top:52px;right:-8px;z-index:2;",pcl,"akCl2 6s ease-in-out infinite alternate","")
sp('papier',3,86,86,"bottom:30px;right:22px;",pstar,"","akWig 5s ease-in-out infinite")
sp('papier',4,84,54,"top:0;left:0;z-index:3;",plane,"akPln 14s linear -2s infinite","",OFF)
sp('papier',5,84,54,"bottom:26%;left:0;z-index:3;",plane,"akPln 18s linear -10s infinite","",OFF)
sp('papier',6,130,72,"bottom:9%;left:0;",pcl,"akR 46s linear -14s infinite","",OFF)
head('papier',92)
# ---------- BONBONS
donut=svg(120,120,"<circle cx='60' cy='60' r='52' fill='#e8b07a'/><path d='M60 14c30 0 46 22 46 46 0 10-8 8-12 14s-2 14-14 14-14 10-24 8-12-8-22-10-20-12-20-26c0-24 18-46 46-46z' fill='#ff7eb6'/><circle cx='60' cy='60' r='17' fill='#ffe3ef'/>"+''.join(f"<rect x='{x}' y='{y}' width='11' height='5' rx='2.5' fill='{c}' transform='rotate({r} {x+5} {y+2})'/>" for x,y,c,r in [(34,36,'#fff',30),(58,24,'#7fc8ff',-20),(82,40,'#ffe066',60),(84,64,'#6fe0b8',10),(30,60,'#ffe066',80),(44,80,'#7fc8ff',-40),(68,84,'#fff',20)]))
gum=lambda c:svg(90,90,f"<path d='M12 78C4 40 24 10 45 10s41 30 33 68c-2 8-64 8-66 0z' fill='{c}'/><ellipse cx='32' cy='34' rx='7' ry='12' fill='#fff' fill-opacity='.65' transform='rotate(20 32 34)'/><circle cx='36' cy='54' r='3.6' fill='#5a1840'/><circle cx='56' cy='54' r='3.6' fill='#5a1840'/><path d='M40 62q6 6 12 0' stroke='#5a1840' stroke-width='3' fill='none' stroke-linecap='round'/>")
add("@keyframes akBnc{0%,100%{transform:translateY(0) scale(1.1,.9)}18%,82%{transform:translateY(-10px) scale(.96,1.05)}50%{transform:translateY(-30px) scale(1)}}")
add(f"{H('bonbons')} .deco .d2{{display:none}}")
sp('bonbons',1,112,183,"top:-26px;right:-12px;",lolli,"","akSway 2.6s ease-in-out infinite alternate",'',"transform-origin:50% 100%;")
sp('bonbons',2,110,57,"top:46%;left:-34px;",candy,"akBob 2.4s ease-in-out infinite alternate","akSpin 22s linear infinite")
sp('bonbons',3,130,212,"bottom:-70px;left:-34px;",lolli,"","akSway 3.1s ease-in-out -1s infinite alternate",'',"transform-origin:50% 100%;")
for n,x,c,d,dl in [(4,'38%','#7fc8ff',1.2,0),(5,'58%','#6fe0b8',1.35,-.5),(6,'78%','#c39bff',1.1,-.3)]:sp('bonbons',n,50,50,f"bottom:10px;left:{x};",gum(c),"",f"akBnc {d}s cubic-bezier(.35,.1,.6,.9) {dl}s infinite",'',"transform-origin:50% 100%;")
sp('bonbons',7,46,46,"top:0;left:22%;",donut,"akFall 19s linear -4s infinite")
sp('bonbons',8,38,38,"top:0;left:70%;",donut,"akFall 23s linear -14s infinite")
head('bonbons',88)
# ---------- TABLEAU NOIR : dessins qui se tracent puis s'effacent
g="<g fill='none' stroke='#fff' stroke-width='5' stroke-linecap='round' stroke-linejoin='round' stroke-opacity='.82'>"
dst=svg(120,120,g+f"<polygon points='{star(60,64,5,48,21)}'/></g>")
drk=svg(120,120,g+"<path d='M60 8c22 20 24 52 18 78H42C36 60 38 28 60 8zM42 66L24 92l18-4M78 66l18 26-18-4M50 88l-4 20M60 90v24M70 88l4 20'/><circle cx='60' cy='48' r='9'/></g>")
dsm=svg(120,120,g+"<circle cx='60' cy='60' r='48'/><path d='M42 46v8M78 46v8M36 70q24 28 48 0'/></g>")
dar=svg(150,90,g+"<path d='M8 60C40 10 90 10 128 44M128 44l-26-4M128 44l2-26'/></g>")
add("@keyframes akWo{0%,100%{transform:translateX(-101%)}14%,72%{transform:translateX(0)}84%{transform:translateX(101%)}84.01%{transform:translateX(-101%)}}@keyframes akWi{0%,100%{transform:translateX(101%)}14%,72%{transform:translateX(0)}84%{transform:translateX(-101%)}84.01%{transform:translateX(101%)}}@keyframes akWt{0%,100%{transform:translateX(101%)}14%,72%{transform:translateX(0)}84%{transform:translateX(-101%)}84.01%{transform:translateX(101%)}}")
add(f"{H('craie')} .deco .d2{{display:none}}")
def chalk(n,w,h,pos,art,d,dl,txt=''):
    q=f"{H('craie')} .deco .s{n}"
    add(f"{q}{{display:block;width:{w}px;height:{h}px;{pos}overflow:hidden}}{q} u{{display:block;inset:0;border-radius:0;animation:akWo {d}s ease-in-out {dl}s infinite}}{q} u::after{{display:none}}")
    if txt:add(f"{q} u::before{{content:\"{txt}\";width:100%;text-align:center;font:700 {h*.62:.0f}px/{h}px 'Kalam',cursive;color:rgba(255,255,255,.82);white-space:nowrap;animation:akWi {d}s ease-in-out {dl}s infinite}}")
    else:add(f"{q} u::before{{width:100%;background:{art} center/contain no-repeat;animation:akWi {d}s ease-in-out {dl}s infinite}}")
chalk(1,72,72,"top:30px;right:28px;",dst,10,0)
chalk(2,76,72,"top:30px;right:26px;",'',10,-5,'A+')
chalk(3,86,86,"bottom:44px;right:40px;",drk,13,-3)
chalk(4,150,50,"bottom:130px;left:34px;",'',12,-7,'2 + 2 = 4')
chalk(5,78,78,"bottom:36px;left:44px;",dsm,11,-1)
chalk(6,100,60,"bottom:150px;right:40px;",dar,14,-9)
add("@media(prefers-reduced-motion:reduce){"+H('craie')+" .deco u,"+H('craie')+" .deco u::before{animation:none!important}"+H('craie')+" .deco .s2{display:none}}")
head('craie',84)
# ---------- NÉON : enseignes lumineuses
def nsign(w,h,body,c):return svg(w,h,f"<defs><filter id='b' x='-60%' y='-60%' width='220%' height='220%'><feGaussianBlur stdDeviation='6'/></filter></defs><g fill='none' stroke='{c}' stroke-width='9' stroke-linecap='round' stroke-linejoin='round' filter='url(#b)' opacity='.95'>{body}</g><g fill='none' stroke='{c}' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'>{body}</g><g fill='none' stroke='#fff' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' opacity='.9'>{body}</g>")
nph=nsign(200,130,"<rect x='24' y='26' width='152' height='78' rx='16'/><path d='M88 54c0-16 25-16 25 0 0 11-13 11-13 22M100 89v.5'/>",'#ff4f9a')
nst=nsign(140,140,f"<polygon points='{star(70,74,5,46,20)}'/>",'#4fd8ff')
nbo=nsign(120,150,f"<path d='{bolt(26,22,104)}'/>",'#f2b84b')
nci=nsign(140,140,"<circle cx='70' cy='70' r='42'/><path d='M58 50v40l34-20z'/>",'#5fd39a')
nhe=nsign(140,140,f"<path d='{heart(70,26,84)}'/>",'#ff4f9a')
add("@keyframes akNeo{0%,44%,50%,100%{opacity:1}46%{opacity:.25}47%{opacity:.9}48.5%{opacity:.35}}")
sp('neon',1,116,75,"top:34px;right:10px;",nph,"akNeo 6s linear infinite","akNod 4.2s ease-in-out infinite")
sp('neon',2,84,84,"bottom:20px;left:14px;",nst,"akNeo 8s linear -3s infinite","akBob 3s ease-in-out infinite alternate")
sp('neon',3,72,90,"bottom:110px;right:18px;",nbo,"akNeo 5s linear -1s infinite","akBob 2.4s ease-in-out infinite alternate")
sp('neon',4,84,84,"bottom:14px;right:34%;",nci,"akNeo 9s linear -5s infinite","akBob 3.4s ease-in-out infinite alternate")
sp('neon',5,72,72,"bottom:150px;left:24%;",nhe,"akNeo 7s linear -2s infinite","akPulse 1.1s ease-in-out infinite")
# neige et étincelles au hasard, comme le ciel (le motif se raccorde en haut et en bas : la neige tombe sans saut)
def snow(seed,n,W,Ht,sizes,o):
    r=random.Random(seed);G={}
    for i in range(n):
        x=r.uniform(4,W-4);y=(i+r.random())*Ht/n;w=r.choice(sizes);op=round(r.uniform(.55,1)*o,1);y=min(max(y,w/2),Ht-w/2)
        G.setdefault((w,op),[]).append(f'M{x:.0f} {y:.0f}h0')
    return svg(W,Ht,"<g stroke='#fff' stroke-linecap='round'>"+''.join(f"<path d='{''.join(v)}' stroke-width='{w}' stroke-opacity='{q}'/>" for (w,q),v in G.items())+"</g>")
near=snow(3,62,470,640,[4,5,6,7.5],.95);far=snow(8,90,410,640,[2,2.6,3.4],.65)
add(f"""@keyframes akSn{{to{{transform:translateY(640px)}}}}
{H('noel')} .deco .d3{{inset:-640px 0 0;background:{near} 0 0/470px 640px;animation:akSn 30s linear infinite}}
{H('noel')} .deco .d4{{inset:-640px 0 0;background:{far} 0 0/410px 640px;animation:akSn 58s linear infinite}}
[data-skin=noel]{{--bgimg:{far};--play:{near} 0 0/470px 640px}}
[data-skin=noel] body,[data-skin=noel].th,[data-skin=noel] .g-theme{{background-size:410px 640px;background-position:0 0}}
{H('noel')} #play::before{{inset:-640px 0 0;animation:akSn 26s linear infinite}}""")
r=random.Random(17);sk=''
for _ in range(46):
    x,y,q=r.uniform(12,748),r.uniform(12,1068),r.choice([4,5,6,8,11,14]);sk+=f"<path d='M{x:.0f} {y-q:.0f}Q{x:.0f} {y:.0f} {x+q:.0f} {y:.0f}Q{x:.0f} {y:.0f} {x:.0f} {y+q:.0f}Q{x:.0f} {y:.0f} {x-q:.0f} {y:.0f}Q{x:.0f} {y:.0f} {x:.0f} {y-q:.0f}Z' fill-opacity='{r.uniform(.5,1):.1f}'/>"
add(f"{H('disco')} .deco .d3{{background:{svg(760,1080,'<g fill=\'#fff\'>'+sk+'</g>')} 0 0/760px 1080px}}")
css='\n'.join(R)
