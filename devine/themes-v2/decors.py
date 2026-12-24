import math,random
from urllib.parse import quote
def uri(svg):return 'url("data:image/svg+xml,'+quote(svg,safe=" =:/'(),.;-")+'")'
def svg(w,h,body,extra=''):return uri(f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'{extra}>{body}</svg>")
def star(cx,cy,n,R,r,rot=-90):
    p=[]
    for i in range(n*2):
        a=math.radians(rot+i*180/n);q=R if i%2==0 else r
        p.append(f"{cx+q*math.cos(a):.1f},{cy+q*math.sin(a):.1f}")
    return ' '.join(p)
heart=lambda x,y,s:f"M{x} {y+s*.35}C{x} {y+s*.1} {x-s*.5} {y-s*.1} {x-s*.5} {y+s*.3}C{x-s*.5} {y+s*.62} {x-s*.15} {y+s*.8} {x} {y+s}C{x+s*.15} {y+s*.8} {x+s*.5} {y+s*.62} {x+s*.5} {y+s*.3}C{x+s*.5} {y-s*.1} {x} {y+s*.1} {x} {y+s*.35}Z"
bolt=lambda x,y,s:f"M{x+s*.55} {y}L{x} {y+s*.58}H{x+s*.4}L{x+s*.25} {y+s}L{x+s*.9} {y+s*.4}H{x+s*.48}Z"
# ---------- dessins
stick=svg(200,200,"<g fill='#fff' stroke='#1a1423' stroke-width='4' stroke-linejoin='round'>"
 f"<polygon points='{star(38,40,5,24,11)}' fill='#ff5c8a'/>"
 f"<path d='{heart(150,28,40)}' fill='#fff'/>"
 f"<path d='{bolt(80,86,52)}' fill='#3d7bff'/>"
 "<circle cx='34' cy='150' r='20' fill='#2fc77a'/><circle cx='27' cy='145' r='2.6' fill='#1a1423'/><circle cx='41' cy='145' r='2.6' fill='#1a1423'/><path d='M25 154q9 9 18 0' fill='none' stroke-width='3.4'/>"
 "<path d='M132 138c-6-14 14-20 20-8 10-8 24 4 16 14 10 6 2 22-10 18-6 10-22 6-20-6-12 0-16-14-6-18z' fill='#a66bff'/></g>")
burst=svg(260,260,f"<polygon points='{star(136,136,14,118,78)}' fill='#111'/><polygon points='{star(128,128,14,118,78)}' fill='#ffd60a' stroke='#111' stroke-width='6' stroke-linejoin='round'/><polygon points='{star(128,128,14,84,56)}' fill='#fff' stroke='#111' stroke-width='4' stroke-linejoin='round'/>")
burst2=svg(220,220,f"<polygon points='{star(112,112,12,100,64,-80)}' fill='#111'/><polygon points='{star(106,106,12,100,64,-80)}' fill='#e63946' stroke='#111' stroke-width='6' stroke-linejoin='round'/>")
sun80=svg(260,260,"<defs><linearGradient id='g' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ffe600'/><stop offset='.55' stop-color='#ff8a3d'/><stop offset='1' stop-color='#ff2e88'/></linearGradient><mask id='m'><rect width='260' height='260' fill='#fff'/><g fill='#000'><rect y='140' width='260' height='6'/><rect y='160' width='260' height='9'/><rect y='182' width='260' height='12'/><rect y='206' width='260' height='15'/><rect y='232' width='260' height='18'/></g></mask></defs><circle cx='130' cy='130' r='126' fill='url(#g)' mask='url(#m)'/>")
sunset=svg(460,460,"<defs><linearGradient id='g' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#ffe08a'/><stop offset='.6' stop-color='#ff8a5b'/><stop offset='1' stop-color='#ff5c8a'/></linearGradient><mask id='m'><rect width='460' height='460' fill='#fff'/><g fill='#000'><rect y='240' width='460' height='7'/><rect y='272' width='460' height='10'/><rect y='306' width='460' height='14'/><rect y='344' width='460' height='18'/><rect y='386' width='460' height='24'/></g></mask></defs><circle cx='230' cy='230' r='224' fill='url(#g)' mask='url(#m)'/>")
def palm(c,flip=False):
    t="transform='translate(230 0) scale(-1 1)'" if flip else ''
    fr=[(-78,-34),(-62,-70),(-20,-88),(28,-82),(66,-52),(84,-12)]
    leaves=''.join(f"<path d='M100 92Q{100+dx*.55:.0f} {92+dy*1.05:.0f} {100+dx} {92+dy+34}Q{100+dx*.5:.0f} {92+dy*.55:.0f} 100 92Z'/>" for dx,dy in fr)
    return svg(230,300,f"<g fill='{c}' {t}><path d='M94 94Q108 190 92 300H112Q124 190 106 94Z'/>{leaves}<circle cx='96' cy='100' r='7'/><circle cx='108' cy='102' r='6'/></g>")
wave=lambda c,o:svg(160,28,f"<path d='M0 14Q20 0 40 14T80 14T120 14T160 14V28H0Z' fill='{c}' fill-opacity='{o}'/>")
def noise(rgb,alpha,freq=.8,size=220):
    r,g,b=[c/255 for c in rgb]
    return svg(size,size,f"<filter id='n' x='0' y='0' width='100%' height='100%'><feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 {r:.2f} 0 0 0 0 {g:.2f} 0 0 0 0 {b:.2f} 0 0 0 {alpha} -{alpha*.42:.2f}'/></filter><rect width='{size}' height='{size}' filter='url(#n)'/>")
cut=svg(420,300,"<defs><filter id='s' x='-20%' y='-20%' width='140%' height='140%'><feDropShadow dx='4' dy='6' stdDeviation='3' flood-opacity='.35'/></filter></defs><g filter='url(#s)'>"
 "<circle cx='340' cy='70' r='66' fill='#e8b931'/>"
 f"<polygon points='{star(300,190,5,52,24)}' fill='#d94032'/>"
 "<path d='M210 40c30-26 70-10 66 22 30 6 28 44-4 44h-92c-34 0-34-42-2-44 0-14 16-26 32-22z' fill='#f7f1e3'/></g>")
cut2=svg(300,260,"<defs><filter id='s' x='-20%' y='-20%' width='140%' height='140%'><feDropShadow dx='4' dy='6' stdDeviation='3' flood-opacity='.35'/></filter></defs><g filter='url(#s)'>"
 "<path d='M20 230C10 140 60 70 150 50 140 150 100 210 20 230Z' fill='#3a9d5d'/><path d='M36 216Q90 150 136 70' stroke='#2c7a47' stroke-width='5' fill='none'/>"
 "<circle cx='190' cy='190' r='48' fill='#2b59c3'/></g>")
bulbs=[('#ff5a5f',22),('#ffd23f',62),('#5aa9e6',102),('#7ee08a',142)]
garland=svg(164,70,"<path d='M0 12Q41 44 82 22T164 12' stroke='#0a2a1f' stroke-width='4' fill='none'/>"+''.join(f"<rect x='{x-4}' y='{26 if i%2==0 else 28}' width='8' height='8' rx='2' fill='#1f3a2f'/><path d='M{x} {34 if i%2==0 else 36}c10 0 10 20 0 26c-10-6-10-26 0-26z' fill='{c}'/><ellipse cx='{x-2.5}' cy='{42 if i%2==0 else 44}' rx='2' ry='4' fill='#fff' fill-opacity='.7'/>" for i,(c,x) in enumerate(bulbs)))
glows=svg(164,70,"<defs>"+''.join(f"<radialGradient id='g{i}'><stop offset='0' stop-color='{c}' stop-opacity='.95'/><stop offset='1' stop-color='{c}' stop-opacity='0'/></radialGradient>" for i,(c,x) in enumerate(bulbs))+"</defs>"+''.join(f"<circle cx='{x}' cy='{46 if i%2==0 else 48}' r='22' fill='url(#g{i})'/>" for i,(c,x) in enumerate(bulbs)))
snowcap=svg(96,20,"<path d='M0 0H96V8C88 8 86 18 78 14S66 6 60 12s-10 8-16 2-10-6-16 0-12 6-16-2S4 8 0 8Z' fill='#fff'/>")
hill=svg(800,160,"<path d='M0 90C140 30 260 120 420 80S680 30 800 90V160H0Z' fill='#fff' fill-opacity='.92'/><path d='M0 120C180 80 300 150 470 112S700 90 800 118V160H0Z' fill='#e6f3ec'/>")
planet=svg(340,300,"<defs><radialGradient id='p' cx='.35' cy='.3' r='.8'><stop offset='0' stop-color='#c8b8ff'/><stop offset='.5' stop-color='#7a5cff'/><stop offset='1' stop-color='#2a1a6e'/></radialGradient><linearGradient id='r' x1='0' x2='1'><stop offset='0' stop-color='#5ce1ff' stop-opacity='.1'/><stop offset='.5' stop-color='#ffd84d'/><stop offset='1' stop-color='#ff5fa2' stop-opacity='.3'/></linearGradient></defs>"
 "<g transform='rotate(-18 170 150)'><path d='M20 150a150 34 0 0 1 300 0' fill='none' stroke='url(#r)' stroke-width='12'/><circle cx='170' cy='150' r='104' fill='url(#p)'/><ellipse cx='140' cy='120' rx='22' ry='12' fill='#fff' fill-opacity='.12'/><ellipse cx='210' cy='180' rx='30' ry='14' fill='#000' fill-opacity='.14'/><path d='M20 150a150 34 0 0 0 300 0' fill='none' stroke='url(#r)' stroke-width='12'/></g>")
lolli=svg(220,360,"<defs><linearGradient id='s' x1='0' x2='1'><stop offset='0' stop-color='#fff'/><stop offset='1' stop-color='#ffd6e8'/></linearGradient></defs><rect x='102' y='180' width='14' height='176' rx='7' fill='url(#s)' stroke='#f4a6c8' stroke-width='3'/><circle cx='110' cy='104' r='92' fill='#ff7eb6'/>"
 +''.join(f"<path d='M110 104m0 0A{r} {r} 0 0 1 {110+r*math.cos(math.radians(a)):.0f} {104+r*math.sin(math.radians(a)):.0f}' stroke='#fff' stroke-width='13' fill='none' stroke-linecap='round'/>" for r,a in [(20,200),(34,20),(48,200),(62,20),(76,200)])
 +"<circle cx='110' cy='104' r='92' fill='none' stroke='#fff' stroke-width='6'/><ellipse cx='78' cy='58' rx='26' ry='14' fill='#fff' fill-opacity='.55' transform='rotate(-30 78 58)'/>")
candy=svg(230,120,"<g stroke='#5a1840' stroke-width='0'><path d='M52 60L8 28v64z' fill='#7fc8ff'/><path d='M178 60L222 28v64z' fill='#7fc8ff'/><circle cx='115' cy='60' r='50' fill='#ffe066'/><path d='M90 22q14 38 0 76M115 12q16 48 0 96M140 22q14 38 0 76' stroke='#fff' stroke-width='9' fill='none'/><ellipse cx='96' cy='38' rx='16' ry='8' fill='#fff' fill-opacity='.6'/></g>")
sprinkles=svg(180,180,''.join(f"<rect x='{x}' y='{y}' width='22' height='8' rx='4' fill='{c}' transform='rotate({a} {x+11} {y+4})'/>" for x,y,c,a in [(12,20,'#ff7eb6',30),(80,8,'#7fc8ff',-40),(140,40,'#ffe066',10),(30,80,'#6fe0b8',-20),(100,70,'#c39bff',55),(150,110,'#ff7eb6',-65),(16,140,'#ffa55c',40),(78,130,'#7fc8ff',5),(120,160,'#6fe0b8',-30)]))
doodle=svg(300,420,"<g fill='none' stroke='#fff' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round' stroke-opacity='.55'>"
 f"<polygon points='{star(58,58,5,34,15)}'/><circle cx='226' cy='70' r='24'/>"+''.join(f"<path d='M{226+34*math.cos(math.radians(a)):.0f} {70+34*math.sin(math.radians(a)):.0f}L{226+48*math.cos(math.radians(a)):.0f} {70+48*math.sin(math.radians(a)):.0f}'/>" for a in range(0,360,45))
 +"<path d='M30 200c40-30 60 30 100 0s60 30 100 0'/><path d='M40 300h90M110 282l22 18-22 18'/><path d='M210 270c0-34 50-34 50 0 0 22-25 22-25 44M235 336v2'/><path d='M40 390l18-46 18 46M47 374h22M100 368h26M113 355v26'/></g>")
chalkline=svg(300,14,"<path d='M4 9C60 3 120 12 180 6S270 9 296 5' stroke='#fff' stroke-width='5' stroke-linecap='round' fill='none' stroke-opacity='.85'/><path d='M20 12C90 8 170 13 250 10' stroke='#fff' stroke-width='2' stroke-linecap='round' fill='none' stroke-opacity='.45'/>")
random.seed(4)
facets=''.join(f"<rect x='{x}' y='{y}' width='15' height='15' fill='#fff' fill-opacity='{random.choice([.08,.16,.28,.5,.85])}'/>" for y in range(46,214,17) for x in range(18,186,17))
ball=svg(204,230,f"<defs><radialGradient id='b' cx='.35' cy='.3' r='.8'><stop offset='0' stop-color='#ffe9c7'/><stop offset='.5' stop-color='#c98a4a'/><stop offset='1' stop-color='#5a2a14'/></radialGradient><clipPath id='c'><circle cx='102' cy='130' r='90'/></clipPath></defs><path d='M102 0V42' stroke='#ffe9c7' stroke-width='4'/><rect x='90' y='32' width='24' height='12' rx='3' fill='#ffe9c7'/><circle cx='102' cy='130' r='90' fill='url(#b)'/><g clip-path='url(#c)'>{facets}</g>")
spark=svg(200,200,''.join(f"<path d='M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z' fill='#fff' fill-opacity='{o}'/>" for x,y,r,o in [(30,40,9,.9),(120,20,5,.7),(170,90,11,.9),(70,120,6,.7),(20,170,5,.6),(140,170,8,.85)]))
floor=svg(160,160,"<rect width='160' height='160' fill='#2d1a12'/>"+''.join(f"<rect x='{x+3}' y='{y+3}' width='74' height='74' rx='6' fill='{c}'/>" for x,y,c in [(0,0,'#ffb627'),(80,0,'#e85d75'),(0,80,'#3fa7d6'),(80,80,'#8ac926')]))
def leaf(c,rib):
    cuts=''.join(f"<path d='M{x} {y}L{x2} {y2}' stroke='{rib}' stroke-width='5' stroke-linecap='round'/>" for x,y,x2,y2 in [(120,60,190,30),(130,96,212,82),(136,132,214,138),(120,60,60,40),(116,96,36,92),(116,132,40,146),(118,164,70,190)])
    return svg(250,260,f"<path d='M126 246C124 200 122 150 126 20C176 8 236 52 238 118C240 178 188 226 126 246ZM126 246C70 230 14 184 14 122C14 58 70 10 126 20Z' fill='{c}'/><path d='M126 252V30' stroke='{rib}' stroke-width='6' stroke-linecap='round'/>{cuts}")
leafD=leaf('#0a2818','#164a2d');leafL=leaf('#1f6b3e','#2f8a52');leafS=leaf('#000','#000')
brick=svg(80,48,"<rect width='80' height='48' fill='#1e1e22'/><g fill='#3a3a42'><rect x='1' y='1' width='77' height='22' rx='2'/><rect x='-39' y='25' width='77' height='22' rx='2'/><rect x='41' y='25' width='77' height='22' rx='2'/></g><g fill='#44444d'><rect x='3' y='2' width='70' height='4' rx='2'/><rect x='43' y='26' width='35' height='4' rx='2'/><rect x='0' y='26' width='34' height='4' rx='2'/></g>")
splat=lambda c:svg(260,300,f"<g fill='{c}'><path d='M130 20c40-20 88 10 90 50 34 16 32 70-6 82 4 40-48 62-78 40-30 26-86 8-84-34-38-8-42-64-6-82 0-44 48-72 84-56z'/><rect x='92' y='170' width='13' height='74' rx='6.5'/><circle cx='98.5' cy='246' r='10'/><rect x='128' y='180' width='11' height='104' rx='5.5'/><circle cx='133.5' cy='284' r='9'/><rect x='166' y='170' width='12' height='50' rx='6'/><circle cx='28' cy='60' r='8'/><circle cx='236' cy='30' r='6'/><circle cx='242' cy='190' r='9'/><circle cx='20' cy='214' r='6'/></g>")
tag=svg(420,240,"<g fill='none' stroke='#fff' stroke-opacity='.16' stroke-width='7' stroke-linecap='round'><path d='M20 170c30-120 70-120 60-20s50 40 70-60-10 120 40 90 30-110 60-90-20 110 40 90 60-60 100-70'/><path d='M40 206h320'/></g>")
# ---------- règles
R=[]
add=R.append
add("""
/* ===== décors ===== */
.deco{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
.deco b{position:absolute;inset:0;display:block}
.scr{position:relative;z-index:1}
#play::before,.flash::before{content:"";position:absolute;inset:0;pointer-events:none;background:var(--play,none)}
#play>*{position:relative;z-index:1}
.flash>div{position:relative}
#play,.flash{overflow:hidden}
body:has(#play.on) .deco{display:none}
.tart{position:absolute;inset:0;background:var(--thumb,none);pointer-events:none}
.th>*:not(.tart),.g-theme>*:not(.tart){position:relative;z-index:1}
.th .ck{position:absolute}
.cat[aria-pressed=false]{opacity:1;filter:saturate(.62) brightness(.84)}
@keyframes dkDrift{0%{transform:translate(-3%,-2%) scale(1)}100%{transform:translate(4%,3%) scale(1.12)}}
@keyframes dkSpin{to{transform:rotate(360deg)}}
@keyframes dkTw{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes dkFloat{0%,100%{transform:translateY(-7px) rotate(-1.2deg)}50%{transform:translateY(9px) rotate(1.4deg)}}
@keyframes dkFlicker{0%,91%,95%,100%{opacity:1}92%{opacity:.45}93%{opacity:.95}94%{opacity:.6}}
@keyframes dkFall{to{transform:translateY(160px)}}
@keyframes dkSway{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
@keyframes dkSwayR{0%,100%{transform:rotate(6deg)}50%{transform:rotate(-4deg)}}
@keyframes dkGrid{to{background-position:0 34px,50% 0}}
@keyframes dkWave{to{transform:translateX(-160px)}}
@keyframes dkShoot{0%,90%{transform:translate(0,0) rotate(-32deg);opacity:0}91%{opacity:1}97%,100%{transform:translate(-340px,212px) rotate(-32deg);opacity:0}}
@keyframes dkGlow{0%,100%{opacity:.35;transform:translateY(0)}50%{opacity:1;transform:translateY(-12px)}}
@media(prefers-reduced-motion:reduce){.deco b,.deco::after,#play::before,.g-head h1{animation:none!important}}
""")
H=lambda k:f":root[data-skin={k}]"
P=lambda k,*s:','.join(H(k)+' '+x for x in s)
CARDS=['.g-card:not(.g-play):not(.g-theme)','.tile','.team']
# NÉON
add(f"""[data-skin=neon]{{--thumb:radial-gradient(circle at 88% 12%,rgba(79,216,255,.5),transparent 46%),radial-gradient(circle at 8% 96%,rgba(255,79,154,.55),transparent 52%);
--play:radial-gradient(rgba(15,10,29,.13) 1.4px,transparent 1.9px) 0 0/18px 18px,radial-gradient(ellipse at 50% 45%,transparent 48%,rgba(15,10,29,.3))}}
{P('neon','.d1')}{{inset:-18%;background:radial-gradient(circle at 20% 24%,rgba(255,79,154,.45),transparent 36%),radial-gradient(circle at 84% 58%,rgba(79,216,255,.32),transparent 38%),radial-gradient(circle at 42% 98%,rgba(143,107,255,.42),transparent 40%);animation:dkDrift 15s ease-in-out infinite alternate}}
{P('neon','.d2')}{{background:radial-gradient(rgba(255,255,255,.08) 1px,transparent 1.6px) 0 0/22px 22px}}
{P('neon',*CARDS)}{{background:rgba(26,16,50,.8);border:1px solid rgba(255,255,255,.12);box-shadow:inset 0 1px 0 rgba(255,255,255,.12),0 10px 30px rgba(0,0,0,.35)}}
{P('neon','.g-play')}{{background:linear-gradient(135deg,#ff4f9a,#b55cff 60%,#4fd8ff);color:#fff;box-shadow:0 0 0 2px rgba(255,255,255,.35) inset,0 0 38px rgba(255,79,154,.55)}}
{P('neon','.g-play .g-go')}{{background:#fff;color:#b0308f}}
{P('neon','.big')}{{background:linear-gradient(135deg,#ff4f9a,#8f6bff);color:#fff;box-shadow:0 0 28px rgba(255,79,154,.55)}}
{P('neon','.g-head h1')}{{text-shadow:0 0 4px #fff,0 0 16px #ff4f9a,0 0 42px rgba(255,79,154,.8);animation:dkFlicker 7s linear infinite}}
{P('neon','h2')}{{text-shadow:0 0 14px rgba(79,216,255,.8),0 0 34px rgba(79,216,255,.4)}}
{P('neon','.g-big')}{{text-shadow:0 0 20px rgba(79,216,255,.7)}}
{P('neon','.g-theme')}{{border-color:#ff4f9a;box-shadow:0 0 22px rgba(255,79,154,.4)}}
{P('neon','.cat[aria-pressed=true]')}{{box-shadow:0 0 26px var(--c)}}""")
# STICKERS
add(f"""[data-skin=stickers]{{--thumb:linear-gradient(100deg,#ffd23f 48%,rgba(255,210,63,.1) 78%),{stick} 0 0/120px 120px;
--play:repeating-linear-gradient(-45deg,rgba(255,255,255,.17) 0 22px,transparent 22px 44px)}}
{P('stickers','.d1')}{{background:{stick} 0 0/200px 200px;opacity:.55}}
{P('stickers','.d2')}{{background:radial-gradient(ellipse at 50% 40%,rgba(255,210,63,.75),rgba(255,210,63,.25) 70%)}}
{P('stickers','.g-head h1')}{{display:inline-block;transform:rotate(-3deg);font-size:calc(clamp(38px,11vw,52px)*var(--dsz));-webkit-text-stroke:5px #1a1423;text-shadow:5px 5px 0 #1a1423}}
{P('stickers','.g-head p')}{{display:inline-block;background:#fff;color:#1a1423;border:2.5px solid #1a1423;border-radius:10px;padding:4px 10px;transform:rotate(1deg);font-weight:700}}
{P('stickers','.g-card:nth-child(2)')}{{transform:rotate(-1.6deg);background:#ffb3d1}}
{P('stickers','.g-card:nth-child(3)')}{{transform:rotate(1.4deg)}}
{P('stickers','.g-card:nth-child(4)')}{{transform:rotate(1.2deg);background:#c8f5dd}}
{P('stickers','.g-card:nth-child(5)')}{{transform:rotate(-1.3deg);background:#d9e6ff}}
{P('stickers','.g-play')}{{background:repeating-linear-gradient(-45deg,rgba(255,255,255,.12) 0 14px,transparent 14px 28px),#3d7bff;border-width:4px}}
{P('stickers','.g-card')}{{box-shadow:6px 6px 0 #1a1423}}""")
# PLATEAU TÉLÉ
bulb='radial-gradient(circle,#fffbe0 2px,#ffd65a 3.4px,rgba(255,201,60,.35) 5px,transparent 8.5px)'
frame=lambda o:f"{bulb} {o}px 3px/26px 18px repeat-x,{bulb} {o}px calc(100% - 3px)/26px 18px repeat-x,{bulb} 3px {o}px/18px 26px repeat-y,{bulb} calc(100% - 3px) {o}px/18px 26px repeat-y"
rays=lambda c,a,p:f"repeating-conic-gradient(from 0deg at {p},{c} 0 {a}deg,transparent {a}deg {2*a}deg)"
add(f"""[data-skin=plateau]{{--thumb:{bulb} 0 2px/22px 16px repeat-x,{bulb} 0 calc(100% - 2px)/22px 16px repeat-x,radial-gradient(ellipse at 50% -20%,rgba(255,255,255,.35),transparent 60%);
--play:{rays('rgba(255,255,255,.13)',9,'50% 50%')}}}
{P('plateau','.d1')}{{background:linear-gradient(180deg,rgba(255,255,255,.34),rgba(255,255,255,0) 78%);clip-path:polygon(4% -4%,14% -4%,78% 104%,34% 104%);transform-origin:9% 0;animation:dkSway 9s ease-in-out infinite}}
{P('plateau','.d2')}{{background:linear-gradient(180deg,rgba(255,230,150,.34),rgba(255,230,150,0) 78%);clip-path:polygon(86% -4%,96% -4%,66% 104%,22% 104%);transform-origin:91% 0;animation:dkSwayR 11s ease-in-out infinite}}
{P('plateau','.d3')}{{background:{frame(0)};animation:dkTw 1.1s steps(1) infinite}}
{P('plateau','.d4')}{{background:{frame(13)};animation:dkTw 1.1s steps(1) -.55s infinite}}
{P('plateau',*CARDS)}{{background:linear-gradient(180deg,#141d74,#0b1150);box-shadow:inset 0 0 0 2px rgba(255,201,60,.65),0 6px 0 rgba(0,0,0,.32)}}
{P('plateau','.g-theme')}{{border-color:#ffc93c}}
{P('plateau','.g-play')}{{background:linear-gradient(180deg,#ffe07a,#ffc93c 45%,#f59c12);box-shadow:inset 0 3px 0 rgba(255,255,255,.6),0 8px 0 #a34a0c,0 16px 30px rgba(0,0,0,.35)}}
{P('plateau','.big')}{{background:linear-gradient(180deg,#ffe07a,#ffc93c 45%,#f59c12)}}
{P('plateau','.g-head h1')}{{text-shadow:0 1px 0 #ffe9a8,0 3px 0 #d9760f,0 5px 0 #b3540f,0 7px 0 #7a2e00,0 12px 18px rgba(0,0,0,.45)}}
{P('plateau','.scr')}{{padding-left:28px;padding-right:28px;padding-top:max(env(safe-area-inset-top),28px);padding-bottom:max(env(safe-area-inset-bottom),28px)}}
{P('plateau','#word')}{{-webkit-text-stroke:10px #0b1150;paint-order:stroke fill;text-shadow:0 7px 0 #0b1150}}
{P('plateau','.cat')}{{box-shadow:inset 0 0 0 2px rgba(255,255,255,.35),0 5px 0 rgba(0,0,0,.28)}}
{P('plateau','#play::before')}{{inset:auto;left:50%;top:50%;width:118vmax;height:118vmax;margin:-59vmax 0 0 -59vmax;animation:dkSpin 70s linear infinite}}""")
# BD
add(f"""[data-skin=bd]{{--thumb:{burst} calc(100% + 30px) -34px/130px no-repeat;
--play:radial-gradient(rgba(17,17,17,.16) 1.8px,transparent 2.3px) 0 0/13px 13px,repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.22) 0 2deg,transparent 2deg 9deg)}}
{P('bd','.d1')}{{background:repeating-conic-gradient(from 0deg at 100% 0%,rgba(17,17,17,.07) 0 1.1deg,transparent 1.1deg 5deg)}}
{P('bd','.d2')}{{background:{burst} calc(100% + 58px) -62px/250px no-repeat,{burst2} -66px calc(100% + 60px)/210px no-repeat}}
{P('bd','.g-head h1')}{{display:inline-block;background:#ffd60a;border:4px solid #111;box-shadow:6px 6px 0 #111;padding:6px 16px 2px;transform:rotate(-2.5deg);text-shadow:3px 3px 0 #111}}
{P('bd','.g-head p')}{{display:inline-block;background:#fff;border:2.5px solid #111;padding:4px 10px;color:#111;font-weight:700;margin-top:12px}}
{P('bd','.g-card')}{{border:4px solid #111;box-shadow:6px 6px 0 #111}}
{P('bd','.g-play')}{{background:radial-gradient(rgba(17,17,17,.22) 2px,transparent 2.6px) 0 0/12px 12px,linear-gradient(135deg,#ff5a4a,#e63946)}}
{P('bd','.g-pt')}{{text-shadow:4px 4px 0 #111;-webkit-text-stroke:1.5px #111;paint-order:stroke fill}}
{P('bd','.g-cats')}{{background:#d8f6ff}}{P('bd','.g-rules')}{{background:#fff4b8}}{P('bd','.g-set')}{{background:#ffe0ea}}
{P('bd','.cat')}{{background-image:radial-gradient(rgba(17,17,17,.14) 1.6px,transparent 2.1px);background-size:11px 11px}}
{P('bd','#word')}{{position:relative}}
{P('bd','#word::before')}{{content:"";position:absolute;left:22%;bottom:-31px;border:17px solid transparent;border-top:32px solid #111;border-bottom:0;transform:skewX(-24deg)}}
{P('bd','#word::after')}{{content:"";position:absolute;left:calc(22% + 5px);bottom:-22px;border:12px solid transparent;border-top:24px solid #fff;border-bottom:0;transform:skewX(-24deg)}}""")
# PASTEL
blob='radial-gradient(circle at 16% 14%,#ffc4e1 0,transparent 42%),radial-gradient(circle at 88% 28%,#b9f0de 0,transparent 40%),radial-gradient(circle at 30% 78%,#c9d8ff 0,transparent 42%),radial-gradient(circle at 86% 92%,#ffe0c2 0,transparent 44%)'
add(f"""[data-skin=pastel]{{--thumb:{blob};
--play:radial-gradient(circle at 16% 18%,rgba(255,255,255,.5),transparent 34%),radial-gradient(circle at 86% 84%,rgba(255,255,255,.42),transparent 38%),radial-gradient(circle at 74% 20%,rgba(255,255,255,.22),transparent 26%)}}
{P('pastel','.d1')}{{inset:-16%;background:{blob};animation:dkDrift 18s ease-in-out infinite alternate}}
{P('pastel','.g-card:not(.g-play)','.tile','.team')}{{background:rgba(255,255,255,.68);border:1.5px solid rgba(255,255,255,.95);box-shadow:0 16px 34px -18px rgba(95,60,150,.55)}}
{P('pastel','.g-play','.big')}{{background:linear-gradient(130deg,#8a5cf0,#d071d8 55%,#ff9ec7);box-shadow:inset 0 2px 0 rgba(255,255,255,.45),0 18px 34px -16px rgba(150,80,200,.75)}}
{P('pastel','.g-play .g-go')}{{background:rgba(255,255,255,.95);color:#a04fc4}}
{P('pastel','h1','h2')}{{background:linear-gradient(95deg,#7446d6,#e0609f);-webkit-background-clip:text;background-clip:text;color:transparent}}
{P('pastel','.cat')}{{box-shadow:inset 0 2px 0 rgba(255,255,255,.7),0 14px 26px -18px rgba(95,60,150,.6)}}
{P('pastel','.cat[aria-pressed=false]')}{{filter:none;opacity:.72}}""")
# ARCADE
add(f"""[data-skin=arcade]{{--thumb:{sun80} 50% 30px/96px no-repeat,linear-gradient(180deg,transparent 66%,#ff2e88 66% 67.4%,transparent 67.4%),linear-gradient(180deg,transparent 66%,rgba(40,10,60,.95) 66%),linear-gradient(180deg,rgba(90,20,120,.2),rgba(150,20,120,.55) 64%,transparent 66%);
--play:repeating-linear-gradient(0deg,rgba(13,13,26,.13) 0 2px,transparent 2px 5px),radial-gradient(ellipse at 50% 50%,transparent 52%,rgba(13,13,26,.42))}}
{P('arcade','.d1')}{{background:{sun80} 50% 31%/250px no-repeat,linear-gradient(180deg,rgba(13,13,26,0) 12%,rgba(80,20,130,.6) 44%,rgba(255,46,136,.6) 54%,#0d0d1a 54.2%)}}
{P('arcade','.d2')}{{top:54%;bottom:auto;height:90%;left:-60%;right:-60%;background:linear-gradient(rgba(255,46,136,.85) 2px,transparent 2px) 0 0/100% 34px,linear-gradient(90deg,rgba(0,229,255,.55) 2px,transparent 2px) 50% 0/56px 100%;transform:perspective(240px) rotateX(56deg);transform-origin:50% 0;animation:dkGrid 1.4s linear infinite}}
{P('arcade','.d3')}{{background:repeating-linear-gradient(0deg,rgba(0,0,0,.28) 0 2px,transparent 2px 4px)}}
{P('arcade','.g-card:not(.g-play):not(.g-theme)','.tile','.team')}{{background:rgba(13,13,30,.86);border:3px solid #00e5ff;box-shadow:5px 5px 0 rgba(255,46,136,.85)}}
{P('arcade','.g-play')}{{border:3px solid #ffe600;background:linear-gradient(180deg,#ff5aa6,#ff2e88 50%,#d4126a);box-shadow:5px 5px 0 #ffe600,0 0 34px rgba(255,46,136,.6)}}
{P('arcade','.big')}{{border:3px solid #ffe600;box-shadow:5px 5px 0 #7a1147}}
{P('arcade','.g-head h1','h2')}{{text-shadow:3px 3px 0 #ff2e88,-2px 0 0 rgba(0,229,255,.75)}}
{P('arcade','.g-head p')}{{background:rgba(13,13,26,.8);display:inline-block;padding:4px 8px}}
{P('arcade','.cat')}{{border:3px solid rgba(255,255,255,.35);box-shadow:4px 4px 0 rgba(0,0,0,.6)}}""")
# GRAFFITI
add(f"""[data-skin=graffiti]{{--thumb:{splat('#2f6bff')} calc(100% + 26px) calc(100% + 26px)/116px no-repeat,{brick} 0 0/60px 36px;
--play:{splat('rgba(0,0,0,.13)')} calc(100% + 60px) -40px/300px no-repeat,{splat('rgba(255,255,255,.16)')} -70px calc(100% + 60px)/280px no-repeat,{noise((0,0,0),.55,.9)} 0 0/220px 220px}}
{P('graffiti','.d1')}{{background:radial-gradient(ellipse at 50% 30%,transparent 30%,rgba(0,0,0,.5)),{brick} 0 0/80px 48px}}
{P('graffiti','.d2')}{{background:{splat('#2f6bff')} calc(100% + 70px) -60px/230px no-repeat,{splat('#ff3fa4')} -78px 46%/210px no-repeat,{splat('#c6ff00')} calc(100% + 66px) calc(100% + 40px)/220px no-repeat;opacity:.85}}
{P('graffiti','.d3')}{{background:{tag} -30px 78%/380px no-repeat}}
{P('graffiti','.g-card:not(.g-play):not(.g-theme)','.tile','.team')}{{background:rgba(24,24,28,.88);border:2px solid rgba(255,255,255,.14);box-shadow:0 12px 24px rgba(0,0,0,.45)}}
{P('graffiti','.g-card:not(.g-play)')}{{overflow:visible}}
{P('graffiti','.g-card:not(.g-play)::before')}{{content:"";position:absolute;top:-9px;left:50%;width:74px;height:20px;margin-left:-37px;background:rgba(255,238,180,.5);box-shadow:0 1px 3px rgba(0,0,0,.4);transform:rotate(-3deg);z-index:2}}
{P('graffiti','.g-card:nth-child(2)','.g-card:nth-child(5)')}{{transform:rotate(-1.1deg)}}
{P('graffiti','.g-card:nth-child(3)','.g-card:nth-child(4)')}{{transform:rotate(1deg)}}
{P('graffiti','.g-play')}{{background:linear-gradient(120deg,#d8ff3a,#c6ff00 50%,#7dff6a);box-shadow:0 14px 30px rgba(0,0,0,.5)}}
{P('graffiti','.g-head h1')}{{font-size:calc(clamp(40px,12vw,56px)*var(--dsz));transform:rotate(-2deg);transform-origin:0 50%;text-shadow:0 0 2px #000,0 0 26px rgba(255,63,164,.85),3px 4px 0 rgba(0,0,0,.6)}}
{P('graffiti','.g-head p')}{{color:#fff;text-shadow:0 1px 4px #000;font-weight:600}}""")
# COUCHER DE SOLEIL
sky='linear-gradient(180deg,#ffe3b8 0%,#ffc79a 32%,#ff9f8c 62%,#f77ba2 84%,#b85aa8 100%)'
add(f"""[data-skin=ete]{{--thumb:{palm('#3d1a4a',True)} calc(100% + 12px) calc(100% + 8px)/80px no-repeat,{sunset} 78% calc(100% + 40px)/110px no-repeat,{sky};
--play:repeating-conic-gradient(from 0deg at 50% 118%,rgba(255,255,255,.17) 0 5deg,transparent 5deg 12deg)}}
{P('ete','.d1')}{{background:{sunset} 50% calc(100% + 150px)/520px no-repeat,{sky}}}
{P('ete','.d2')}{{background:{palm('#3d1a4a')} -44px calc(100% + 30px)/210px no-repeat,{palm('#5a2560',True)} calc(100% + 54px) calc(100% + 60px)/200px no-repeat}}
{P('ete','.d3')}{{inset:auto -160px 0 0;height:34px;background:{wave('#3d1a4a',.55)} 0 100%/160px 28px repeat-x;animation:dkWave 7s linear infinite}}
{P('ete','.g-card:not(.g-play):not(.g-theme)','.tile','.team')}{{background:rgba(255,248,238,.9);box-shadow:0 8px 0 rgba(61,26,74,.18),0 18px 30px -14px rgba(61,26,74,.5)}}
{P('ete','.g-play','.big')}{{background:linear-gradient(125deg,#ff8a3d,#e8552a 45%,#e0447f);box-shadow:0 7px 0 #7c2a52,0 20px 34px -12px rgba(124,42,82,.65)}}
{P('ete','#word')}{{-webkit-text-stroke:9px #3d1a4a;paint-order:stroke fill;text-shadow:0 7px 0 #3d1a4a}}
{P('ete','.g-head p')}{{color:#4a2356;font-weight:600}}
{P('ete','.cat[aria-pressed=false]')}{{filter:saturate(.75) brightness(.95);opacity:.88}}""")
# PAPIER
add(f"""[data-skin=papier]{{--thumb:{cut} calc(100% + 62px) calc(100% + 22px)/210px no-repeat,{noise((60,35,10),.9,.75)} 0 0/200px 200px;
--play:{noise((40,20,0),.75,.75)} 0 0/220px 220px,linear-gradient(90deg,transparent 49.6%,rgba(0,0,0,.10) 50%,rgba(255,255,255,.12) 50.5%,transparent 51%)}}
{P('papier','.d1')}{{background:{noise((60,35,10),1.1,.75)} 0 0/220px 220px;opacity:.7}}
{P('papier','.d2')}{{background:{cut} calc(100% + 74px) -46px/330px no-repeat,{cut2} -44px calc(100% + 36px)/240px no-repeat}}
{P('papier','.g-head h1')}{{display:inline-block;background:#f7f1e3;padding:6px 16px;transform:rotate(-2.2deg);box-shadow:4px 6px 0 rgba(0,0,0,.28)}}
{P('papier','.g-head p')}{{color:#2a1f14;font-weight:700}}
{P('papier','.g-card')}{{overflow:visible;box-shadow:4px 6px 0 rgba(0,0,0,.24),0 14px 22px -10px rgba(0,0,0,.4)}}
{P('papier','.g-play')}{{overflow:hidden;background:{noise((255,255,255),.55,.75)} 0 0/220px 220px,#2b59c3}}
{P('papier','.g-card:not(.g-play)::before')}{{content:"";position:absolute;top:-10px;left:50%;width:78px;height:22px;margin-left:-39px;background:rgba(244,222,160,.82);box-shadow:0 1px 3px rgba(0,0,0,.3);transform:rotate(-4deg);z-index:2}}
{P('papier','.g-card:nth-child(2)','.g-card:nth-child(5)')}{{transform:rotate(-1.4deg)}}
{P('papier','.g-card:nth-child(3)','.g-card:nth-child(4)')}{{transform:rotate(1.3deg)}}
{P('papier','.g-cats')}{{background:#ffe7ae}}{P('papier','.g-rules')}{{background:#dcefd6}}{P('papier','.g-set')}{{background:#f7d9d2}}""")
# NOËL
sn=lambda a:f"radial-gradient(circle,rgba(255,255,255,{a}) 2.6px,transparent 3.4px) 18px 30px/160px 160px,radial-gradient(circle,rgba(255,255,255,{a}) 1.7px,transparent 2.4px) 92px 108px/160px 160px,radial-gradient(circle,rgba(255,255,255,{a}) 2.1px,transparent 2.8px) 128px 52px/160px 160px,radial-gradient(circle,rgba(255,255,255,{a}) 1.4px,transparent 2px) 56px 138px/160px 160px"
add(f"""[data-skin=noel]{{--thumb:{garland} 0 -4px/110px 47px repeat-x,{glows} 0 -4px/110px 47px repeat-x,{hill} 50% 100%/260px 40px no-repeat;
--play:{sn('.6')}}}
{P('noel','.deco')}{{background:radial-gradient(ellipse at 50% 0%,#1f6a4c,#12402f 60%,#0b2c20)}}
{P('noel','.d1')}{{background:{garland} 0 -6px/164px 70px repeat-x,{hill} 50% 100%/800px 150px no-repeat}}
{P('noel','.d2')}{{background:{glows} 0 -6px/164px 70px repeat-x;animation:dkTw 1.9s ease-in-out infinite}}
{P('noel','.d3')}{{inset:-160px 0 0;background:{sn('.85')};animation:dkFall 9s linear infinite}}
{P('noel','.d4')}{{inset:-160px 0 0;background:{sn('.45')};background-size:110px 110px;animation:dkFall 17s linear infinite;opacity:.8}}
{P('noel','.home')}{{padding-top:44px}}
{P('noel',*CARDS)}{{background:linear-gradient(180deg,rgba(9,42,30,.97),rgba(6,30,21,.97));box-shadow:inset 0 0 0 1.5px rgba(242,193,78,.4),0 8px 0 rgba(0,0,0,.28)}}
{P('noel','.g-play','.big')}{{background:linear-gradient(180deg,#f04a5e,#d7263d 55%,#b3182d)}}
{P('noel','.g-play')}{{padding-top:26px;box-shadow:0 8px 0 #7d0e1d,0 18px 30px rgba(0,0,0,.4)}}
{P('noel','.g-card::after')}{{content:"";position:absolute;left:0;right:0;top:-1px;height:20px;background:{snowcap} 0 0/96px 20px repeat-x;z-index:2}}
{P('noel','.g-card:not(.g-play)')}{{padding-top:28px}}
{P('noel','.g-theme')}{{border-color:#f2c14e}}
{P('noel','#play::before')}{{inset:-160px 0 0;animation:dkFall 8s linear infinite}}""")
# ESPACE
st=lambda a,s:f"radial-gradient(circle,rgba(255,255,255,{a}) 1.6px,rgba(180,200,255,.35) 2.4px,transparent 4px) 22px 40px/{s}px {s}px,radial-gradient(circle,rgba(255,255,255,{a}) 1px,transparent 1.8px) {s*.6:.0f}px {s*.75:.0f}px/{s}px {s}px,radial-gradient(circle,rgba(255,240,200,{a}) 1.3px,transparent 2.2px) {s*.8:.0f}px {s*.2:.0f}px/{s}px {s}px"
neb='radial-gradient(ellipse at 82% 10%,rgba(122,92,255,.6),transparent 48%),radial-gradient(ellipse at 6% 62%,rgba(92,225,255,.26),transparent 44%),radial-gradient(ellipse at 60% 100%,rgba(255,95,162,.38),transparent 46%)'
add(f"""[data-skin=espace]{{--thumb:{planet} calc(100% + 34px) calc(100% + 34px)/140px no-repeat,{neb};
--play:{st('.75',150)},radial-gradient(ellipse at 50% 50%,transparent 50%,rgba(7,11,36,.38))}}
{P('espace','.d1')}{{inset:-12%;background:{neb};animation:dkDrift 22s ease-in-out infinite alternate}}
{P('espace','.d2')}{{background:{st('.95',170)};animation:dkTw 4s ease-in-out infinite}}
{P('espace','.d3')}{{background:{st('.8',230)};animation:dkTw 5.6s ease-in-out -2s infinite}}
{P('espace','.d4')}{{background:{planet} calc(100% + 84px) calc(100% + 74px)/330px no-repeat}}
{H('espace')} .deco::after{{content:"";position:absolute;top:12%;right:4%;width:130px;height:2.5px;border-radius:3px;background:linear-gradient(90deg,#fff,rgba(255,255,255,0));animation:dkShoot 9s ease-in infinite}}
{P('espace',*CARDS)}{{background:rgba(18,22,70,.78);border:1px solid rgba(150,170,255,.35);box-shadow:inset 0 0 26px rgba(122,92,255,.25),0 12px 28px rgba(0,0,0,.35)}}
{P('espace','.g-play','.big')}{{background:linear-gradient(130deg,#6a3dff,#7a5cff 40%,#2fa8ff);box-shadow:inset 0 0 0 1px rgba(255,255,255,.35),0 0 36px rgba(122,92,255,.65)}}
{P('espace','.g-play .g-go')}{{background:#fff;color:#5a35e0}}
{P('espace','.g-theme')}{{border-color:#5ce1ff;box-shadow:0 0 22px rgba(92,225,255,.35)}}
{P('espace','.g-head h1')}{{text-shadow:0 0 10px rgba(255,255,255,.5),0 0 34px rgba(122,92,255,1)}}""")
# BONBONS
add(f"""[data-skin=bonbons]{{--thumb:{lolli} calc(100% + 14px) 8px/78px no-repeat,{sprinkles} 0 0/120px 120px;
--play:repeating-linear-gradient(-45deg,rgba(255,255,255,.13) 0 20px,transparent 20px 40px),radial-gradient(ellipse at 50% -10%,rgba(255,255,255,.45),transparent 55%)}}
{P('bonbons','.d1')}{{background:{sprinkles} 0 0/190px 190px;opacity:.55}}
{P('bonbons','.d2')}{{background:{lolli} calc(100% + 34px) -34px/150px no-repeat,{candy} -56px 47%/150px no-repeat,{lolli} -52px calc(100% + 120px)/150px no-repeat;animation:dkFloat 6s ease-in-out infinite}}
{P('bonbons','.g-card:not(.g-play):not(.g-theme)','.tile','.team')}{{background:linear-gradient(180deg,#fff,#fff0f7);box-shadow:inset 0 3px 0 #fff,inset 0 -7px 0 rgba(244,166,200,.35),0 8px 0 #f19cc3,0 18px 26px -10px rgba(194,38,107,.4)}}
{P('bonbons','.g-play')}{{background:linear-gradient(180deg,#ff9ccb,#ff4f9a 50%,#ec3584);box-shadow:inset 0 -8px 0 rgba(160,20,90,.28),0 9px 0 #b81e63,0 20px 30px -10px rgba(194,38,107,.6)}}
{P('bonbons','.g-play::before','.big::before')}{{content:"";position:absolute;left:5%;right:5%;top:5%;height:30%;border-radius:999px;background:linear-gradient(180deg,rgba(255,255,255,.6),rgba(255,255,255,.05));pointer-events:none}}
{P('bonbons','.big')}{{position:relative;overflow:hidden;background:linear-gradient(180deg,#ff9ccb,#ff4f9a 50%,#ec3584)}}
{P('bonbons','.g-head h1')}{{-webkit-text-stroke:6px #fff;text-shadow:0 6px 0 #ff9cc6}}
{P('bonbons','.cat')}{{box-shadow:inset 0 4px 0 rgba(255,255,255,.55),inset 0 -7px 0 rgba(90,24,64,.12),0 7px 0 rgba(90,24,64,.16)}}
{P('bonbons','.cat[aria-pressed=false]')}{{filter:saturate(.8);opacity:.75}}""")
# TABLEAU NOIR
add(f"""[data-skin=craie]{{--thumb:{doodle} calc(100% + 78px) 30px/170px no-repeat,radial-gradient(ellipse at 30% 60%,rgba(255,255,255,.12),transparent 55%);
--play:{noise((255,255,255),.9,.6)} 0 0/240px 240px}}
{P('craie','.d1')}{{background:radial-gradient(ellipse at 22% 26%,rgba(255,255,255,.10),transparent 42%),radial-gradient(ellipse at 82% 70%,rgba(255,255,255,.08),transparent 46%),linear-gradient(104deg,transparent 40%,rgba(255,255,255,.05) 42% 52%,transparent 54%),{noise((255,255,255),.45,.6)} 0 0/240px 240px}}
{P('craie','.d2')}{{background:{doodle} calc(100% + 80px) 20px/280px no-repeat,{doodle} -130px calc(100% - 20px)/280px no-repeat;opacity:.7}}
{P('craie','.d3')}{{box-shadow:inset 0 0 0 10px #8a5f38,inset 0 0 0 12px #55381f,inset 0 0 0 13px rgba(255,255,255,.12),inset 0 0 70px rgba(0,0,0,.45)}}
{P('craie','.scr')}{{padding-left:26px;padding-right:26px;padding-top:max(env(safe-area-inset-top),26px);padding-bottom:max(env(safe-area-inset-bottom),26px)}}
{P('craie','.g-card:not(.g-play):not(.g-theme)','.tile','.team')}{{background:rgba(20,36,29,.72);border:2.5px dashed rgba(255,255,255,.6)}}
{P('craie','.g-head h1::after')}{{content:"";display:block;height:14px;margin-top:2px;background:{chalkline} 0 0/100% 14px no-repeat}}
{P('craie','.g-head h1')}{{display:inline-block}}
{P('craie','.g-play')}{{background:{noise((60,80,70),.5,.6)} 0 0/240px 240px,#f4f4ea}}
{P('craie','.g-theme')}{{border-color:#8a5f38}}
{P('craie','.g-pt','.g-big')}{{text-shadow:0 0 6px rgba(255,255,255,.25)}}""")
# DISCO
add(f"""[data-skin=disco]{{--thumb:{ball} calc(100% + 14px) -8px/92px no-repeat,{rays('rgba(255,182,39,.28)',9,'82% 40%')};
--play:{rays('rgba(255,255,255,.15)',8,'50% 50%')}}}
{P('disco','.d1')}{{inset:auto;left:50%;top:42%;width:126vmax;height:126vmax;margin:-63vmax 0 0 -63vmax;background:{rays('rgba(255,182,39,.17)',8,'50% 50%')},{rays('rgba(232,93,117,.12)',12,'50% 50%')};animation:dkSpin 60s linear infinite}}
{P('disco','.d2')}{{background:{ball} calc(100% - 6px) -14px/150px no-repeat}}
{P('disco','.d3')}{{background:{spark} 0 0/200px 200px;animation:dkTw 2.4s ease-in-out infinite}}
{P('disco','.d4')}{{top:auto;height:44%;bottom:-8%;left:-40%;right:-40%;background:{floor} 50% 0/120px 120px;transform:perspective(320px) rotateX(58deg);transform-origin:50% 100%;opacity:.42}}
{P('disco','.g-card:not(.g-play):not(.g-theme)','.tile','.team')}{{background:rgba(38,20,13,.86);border:2px solid rgba(255,182,39,.6);box-shadow:0 10px 26px rgba(0,0,0,.45)}}
{P('disco','.g-play','.big')}{{background:linear-gradient(125deg,#ffd25a,#ffb627 35%,#ff7a29 75%,#ff4f7d);box-shadow:0 8px 0 #a8340c,0 0 34px rgba(255,160,40,.45)}}
{P('disco','.g-head h1')}{{text-shadow:2px 2px 0 #e2711d,4px 4px 0 #cc3f0c,6px 6px 0 #7a1f3d,8px 8px 0 #3a0f1e}}
{P('disco','.g-head')}{{padding-right:120px}}
{P('disco','#play::before')}{{inset:auto;left:50%;top:50%;width:118vmax;height:118vmax;margin:-59vmax 0 0 -59vmax;animation:dkSpin 60s linear infinite}}""")
# JUNGLE
add(f"""[data-skin=jungle]{{--thumb:{leafL} calc(100% + 34px) -28px/120px no-repeat,{leafD} calc(100% + 60px) 30px/120px no-repeat,radial-gradient(ellipse at 50% -10%,#3f8f4a,#175a35 45%,#0b2f1d 95%);
--play:{leafS} calc(100% + 90px) -80px/300px no-repeat,{leafS} -100px calc(100% + 90px)/300px no-repeat,radial-gradient(ellipse at 50% -10%,rgba(255,255,255,.35),transparent 55%)}}
{P('jungle','.deco')}{{background:radial-gradient(ellipse at 50% -5%,#3f8f4a,#175a35 40%,#0b2f1d 80%)}}
{P('jungle','.d1')}{{background:linear-gradient(104deg,transparent 14%,rgba(240,255,180,.16) 18% 23%,transparent 27% 40%,rgba(240,255,180,.12) 44% 48%,transparent 52% 64%,rgba(240,255,180,.10) 67% 73%,transparent 77%);-webkit-mask-image:linear-gradient(#000,transparent 78%);mask-image:linear-gradient(#000,transparent 78%)}}
{P('jungle','.d2')}{{background:{leafL} calc(100% + 70px) -74px/250px no-repeat,{leafD} calc(100% + 104px) 40px/240px no-repeat,{leafL} -112px 40%/220px no-repeat,{leafD} -94px calc(100% + 80px)/260px no-repeat,{leafL} calc(100% + 100px) calc(100% + 90px)/250px no-repeat}}
{P('jungle','.d3')}{{background:{','.join(f'radial-gradient(circle,#fff7a8 1.6px,rgba(255,240,120,.55) 3px,transparent 9px) {x}% {y}%/22px 22px no-repeat' for x,y in [(12,22),(78,34),(30,58),(90,66),(8,82),(62,88)])};animation:dkGlow 4.2s ease-in-out infinite}}
{P('jungle','.d4')}{{background:{','.join(f'radial-gradient(circle,#fff7a8 1.4px,rgba(255,240,120,.5) 2.8px,transparent 8px) {x}% {y}%/20px 20px no-repeat' for x,y in [(44,14),(20,44),(70,54),(48,76),(86,92),(36,96)])};animation:dkGlow 5.4s ease-in-out -2.4s infinite}}
{P('jungle','.g-card:not(.g-play):not(.g-theme)','.tile','.team')}{{background:rgba(8,34,21,.86);border:1.5px solid rgba(160,230,90,.38);box-shadow:0 12px 26px rgba(0,0,0,.4)}}
{P('jungle','.g-play','.big')}{{background:linear-gradient(180deg,#ffe679,#ffd23f 50%,#f2b01e);box-shadow:inset 0 3px 0 rgba(255,255,255,.55),0 8px 0 #8a6a00,0 18px 28px rgba(0,0,0,.35)}}
{P('jungle','.g-head h1')}{{text-shadow:0 3px 0 #8a6a00,0 6px 0 #0a2818,0 10px 18px rgba(0,0,0,.5)}}
{P('jungle','.flash::before','#play::before')}{{opacity:.16}}""")
# ---------- panneau derrière le contenu des écrans autres que l'accueil et le jeu
SHEET={
'neon':('rgba(20,12,40,.82)','0 0 0 1px rgba(255,255,255,.12),0 0 40px rgba(255,79,154,.22)'),
'stickers':('#fffdf4','0 0 0 3px #1a1423,8px 8px 0 #1a1423'),
'plateau':('rgba(13,20,92,.93)','0 0 0 2px #ffc93c,0 10px 30px rgba(0,0,0,.4)'),
'bd':('#fff','0 0 0 4px #111,9px 9px 0 #111'),
'pastel':('rgba(255,255,255,.74)','0 0 0 1.5px rgba(255,255,255,.95),0 20px 40px -20px rgba(95,60,150,.5)'),
'arcade':('rgba(13,13,30,.94)','0 0 0 3px #00e5ff,6px 6px 0 3px rgba(255,46,136,.85)'),
'graffiti':('rgba(26,26,30,.93)','0 0 0 2px rgba(255,255,255,.14),0 16px 34px rgba(0,0,0,.5)'),
'ete':('rgba(255,247,236,.94)','0 8px 0 rgba(61,26,74,.2),0 22px 36px -16px rgba(61,26,74,.5)'),
'papier':('#f7f1e3','5px 7px 0 rgba(0,0,0,.24),0 18px 26px -10px rgba(0,0,0,.4)'),
'noel':('rgba(9,42,30,.95)','0 0 0 1.5px rgba(242,193,78,.55),0 10px 30px rgba(0,0,0,.35)'),
'espace':('rgba(12,16,54,.88)','0 0 0 1px rgba(150,170,255,.35),0 0 44px rgba(122,92,255,.3)'),
'bonbons':('rgba(255,255,255,.95)','0 0 0 4px #ff9ccb,0 10px 0 #f19cc3'),
'craie':('rgba(30,49,41,.92)','0 0 0 2px rgba(255,255,255,.16)'),
'disco':('rgba(38,20,13,.94)','0 0 0 2px rgba(255,182,39,.65),0 14px 34px rgba(0,0,0,.5)'),
'jungle':('rgba(8,34,21,.92)','0 0 0 1.5px rgba(160,230,90,.4),0 14px 32px rgba(0,0,0,.45)')}
S=".scr:not(#home):not(#play)"
add(f"""{S}{{padding-left:max(env(safe-area-inset-left),14px);padding-right:max(env(safe-area-inset-right),14px)}}
{S}>.wrap{{background:var(--sheet);box-shadow:var(--sheetsh);border-radius:var(--r);padding:14px 14px 18px}}
.cats{{grid-template-columns:repeat(auto-fill,minmax(136px,1fr))}}
.res .n i{{background:var(--pass);color:var(--fink)}}
.time.low{{background:#fff;border-radius:999px;padding:.12em .5em;color:#d3122f}}
.th .ck{{top:auto;bottom:10px}}
@media(max-width:385px){{{H('neon')} .cat b{{font-size:calc(15.5px*var(--fz,1))}}}}
.steps li:not(.g):not(.o)::before{{background:var(--ink);color:var(--bg)}}
.ptable div{{padding:12px 4px}}.ptable span{{white-space:nowrap;font-size:13px}}
{H('papier')} .tile,{H('papier')} .team{{background:#efe4c9}}
{H('plateau')} {S},{H('craie')} {S}{{padding-left:22px;padding-right:22px}}
{H('noel')} {S}{{padding-top:max(env(safe-area-inset-top),66px)}}""")
for k,(bg,sh) in SHEET.items():add(f"[data-skin={k}]{{--sheet:{bg};--sheetsh:{sh}}}")
css='\n'.join(R)
import anim;css+='\n'+anim.css
open('deco.css','w').write(css);print(len(css)//1024,'Ko')
