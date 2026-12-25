"""Génère tapis.css : les 18 tapis animés. Chaque tapis = un fond (dessins en SVG), une couche animée (::before)
et une lumière qui court sur le bord (::after). Les animations sont lentes et le centre reste calme pour lire les cartes."""
import math, random, urllib.parse, os, json

R = random.Random(7)
HERE = os.path.dirname(os.path.abspath(__file__))


def svg(w, h, body, extra=''):
    s = f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' {extra}>{body}</svg>"
    return 'url("data:image/svg+xml,' + urllib.parse.quote(s, safe=" ='/:;,.-()") + '")'


def f(x):
    return f'{x:.1f}'


def noise(alpha):
    return svg(140, 140, "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/>"
               f"<feColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 {alpha} 0'/></filter><rect width='140' height='140' filter='url(#n)'/>")


def stars(w, h, n, rmin, rmax, color='#fff', op=(0.35, 1.0)):
    out = []
    for _ in range(n):
        out.append(f"<circle cx='{f(R.uniform(2, w-2))}' cy='{f(R.uniform(2, h-2))}' r='{f(R.uniform(rmin, rmax))}' fill='{color}' opacity='{f(R.uniform(*op))}'/>")
    return ''.join(out)


def spark(x, y, r, color='#fff', op=1):
    k = r * .16
    return (f"<path d='M{f(x)} {f(y-r)}Q{f(x+k)} {f(y-k)} {f(x+r)} {f(y)}Q{f(x+k)} {f(y+k)} {f(x)} {f(y+r)}"
            f"Q{f(x-k)} {f(y+k)} {f(x-r)} {f(y)}Q{f(x-k)} {f(y-k)} {f(x)} {f(y-r)}Z' fill='{color}' opacity='{op}'/>")


# ---------- dessins ----------
def art_casino():
    b = ("<g fill='none' stroke='#f0cf7a'>"
         "<path d='M-10 104Q200 214 410 104' stroke-width='2.2' opacity='.6'/>"
         "<path d='M-10 116Q200 226 410 116' stroke-width='1' opacity='.45'/>"
         "<path d='M-10 92Q200 202 410 92' stroke-width='.8' stroke-dasharray='1 7' stroke-linecap='round' opacity='.55'/></g>")
    for x, y, c in [(30, 40, '♠'), (370, 40, '♥'), (58, 92, '♦'), (342, 92, '♣')]:
        b += f"<text x='{x}' y='{y}' font-size='22' font-family='serif' text-anchor='middle' fill='#f0cf7a' opacity='.22'>{c}</text>"
    return svg(400, 200, b, "preserveAspectRatio='xMidYMax slice'")


def art_damask():
    p = ("M0 -26C6 -18 16 -16 16 -6C16 2 8 4 4 0C6 8 14 10 20 8C16 18 6 16 2 12C2 18 4 22 8 26C3 25 1 22 0 20"
         "C-1 22 -3 25 -8 26C-4 22 -2 18 -2 12C-6 16 -16 18 -20 8C-14 10 -6 8 -4 0C-8 4 -16 2 -16 -6C-16 -16 -6 -18 0 -26Z")
    b = ''.join(f"<path transform='translate({x} {y})' d='{p}' fill='#ff8fa3' opacity='.09'/>" for x, y in [(30, 30), (90, 90), (90, -30), (-30, 90)])
    b += ''.join(f"<circle cx='{x}' cy='{y}' r='2.2' fill='#ffc2cc' opacity='.16'/>" for x, y in [(90, 30), (30, 90)])
    return svg(120, 120, b)


def art_royal():
    fleur = ("<path d='M0 -16C7 -9 6 -2 2 3C6 -2 14 -6 15 1C16 8 8 9 6 5C7 9 4 11 2 9L4 16H-4L-2 9C-4 11 -7 9 -6 5"
             "C-8 9 -16 8 -15 1C-14 -6 -6 -2 -2 3C-6 -2 -7 -9 0 -16Z' fill='#f5cf6e' opacity='.17'/><rect x='-7' y='3.5' width='14' height='2.6' rx='1' fill='#f5cf6e' opacity='.22'/>")
    b = ''.join(f"<g transform='translate({x} {y})'>{fleur}</g>" for x, y in [(28, 28), (84, 84)])
    b += "<path d='M56 0L112 56L56 112L0 56Z' fill='none' stroke='#f5cf6e' stroke-width='.7' opacity='.13'/>"
    return svg(112, 112, b)


def art_stars_night():
    b = stars(400, 110, 70, .4, 1.3) + "".join(spark(x, y, r, '#dbe8ff', .9) for x, y, r in [(322, 30, 6), (262, 66, 4), (150, 18, 3.5)])
    b += ("<defs><mask id='m'><circle cx='56' cy='38' r='20' fill='#fff'/><circle cx='66' cy='31' r='18' fill='#000'/></mask>"
          "<radialGradient id='g'><stop offset='0' stop-color='#fff3c4' stop-opacity='.45'/><stop offset='1' stop-color='#fff3c4' stop-opacity='0'/></radialGradient></defs>"
          "<circle cx='52' cy='40' r='48' fill='url(#g)'/><circle cx='56' cy='38' r='20' fill='#ffeeb0' mask='url(#m)'/>")
    return svg(400, 200, b, "preserveAspectRatio='xMidYMin slice'")


def art_twinkle(color, n=22, w=400, h=200):
    return svg(w, h, ''.join(spark(R.uniform(8, w-8), R.uniform(8, h-8), R.uniform(2.5, 5.5), color, f(R.uniform(.55, 1))) for _ in range(n)), "preserveAspectRatio='xMidYMid slice'")


def art_leopard():
    T = 150
    shapes = []
    cells = []
    for i in range(3):
        for j in range(3):
            cells.append((i*50 + 25 + R.uniform(-9, 9) + (25 if j % 2 else 0), j*50 + 25 + R.uniform(-9, 9)))
    for cx, cy in cells:
        rx, ry = R.uniform(11, 16), R.uniform(9, 14)
        rot = R.uniform(0, 360)
        inner = f"<ellipse cx='0' cy='0' rx='{f(rx*.72)}' ry='{f(ry*.72)}' fill='#8c4f14' opacity='.85'/>"
        a = 0
        arcs = ''
        while a < 320:
            span = R.uniform(55, 100)
            a1, a2 = math.radians(a), math.radians(min(a + span, 345))
            x1, y1, x2, y2 = rx*math.cos(a1), ry*math.sin(a1), rx*math.cos(a2), ry*math.sin(a2)
            arcs += f"<path d='M{f(x1)} {f(y1)}A{f(rx)} {f(ry)} 0 0 1 {f(x2)} {f(y2)}' fill='none' stroke='#241004' stroke-width='{f(R.uniform(4.2, 7))}' stroke-linecap='round'/>"
            a += span + R.uniform(22, 40)
        shapes.append((cx, cy, f"<g transform='rotate({f(rot)})'>{inner}{arcs}</g>"))
    for _ in range(26):
        shapes.append((R.uniform(0, T), R.uniform(0, T), f"<ellipse rx='{f(R.uniform(1.6, 3.6))}' ry='{f(R.uniform(1.4, 3))}' fill='#2a1405' opacity='.75'/>"))
    b = ''
    for x, y, s in shapes:
        for dx in (-T, 0, T):
            for dy in (-T, 0, T):
                if -24 < x+dx < T+24 and -24 < y+dy < T+24:
                    b += f"<g transform='translate({f(x+dx)} {f(y+dy)})'>{s}</g>"
    return svg(T, T, b)


def art_dunes():
    b = ("<defs><radialGradient id='s'><stop offset='0' stop-color='#fff2c0'/><stop offset='.35' stop-color='#ffd36b'/><stop offset='1' stop-color='#ff9a3c' stop-opacity='0'/></radialGradient>"
         "<linearGradient id='a' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#d99a4e'/><stop offset='1' stop-color='#8c5a26'/></linearGradient>"
         "<linearGradient id='c' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#b8762f'/><stop offset='1' stop-color='#5e3612'/></linearGradient>"
         "<linearGradient id='d' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#7c481b'/><stop offset='1' stop-color='#371c08'/></linearGradient></defs>"
         "<circle cx='318' cy='84' r='52' fill='url(#s)'/>"
         "<path d='M0 128C60 96 110 104 170 126C230 148 290 92 400 108V200H0Z' fill='url(#a)' opacity='.95'/>"
         "<path d='M170 126C230 148 290 92 400 108C330 110 280 156 214 160C196 148 182 134 170 126Z' fill='#f0bd72' opacity='.45'/>"
         "<path d='M0 150C70 132 130 176 220 160C300 146 350 130 400 146V200H0Z' fill='url(#c)'/>"
         "<path d='M0 150C70 132 130 176 220 160C150 184 70 158 0 176Z' fill='#e0a35a' opacity='.38'/>"
         "<path d='M0 184C90 162 180 196 270 180C330 170 370 178 400 184V200H0Z' fill='url(#d)'/>")
    return svg(400, 200, b, "preserveAspectRatio='xMidYMax slice'")


def art_facets(cols):
    w, h, nx, ny = 400, 200, 9, 5
    pts = {}
    for i in range(nx+1):
        for j in range(ny+1):
            pts[i, j] = (w*i/nx + (0 if i in (0, nx) else R.uniform(-17, 17)), h*j/ny + (0 if j in (0, ny) else R.uniform(-14, 14)))
    b = ''
    for i in range(nx):
        for j in range(ny):
            a, bb, c, d = pts[i, j], pts[i+1, j], pts[i+1, j+1], pts[i, j+1]
            tris = [(a, bb, c), (a, c, d)] if (i+j) % 2 else [(a, bb, d), (bb, c, d)]
            for t in tris:
                p = ' '.join(f'{f(x)},{f(y)}' for x, y in t)
                b += f"<polygon points='{p}' fill='{R.choice(cols)}' stroke='#fff' stroke-opacity='.09' stroke-width='.8'/>"
    return svg(w, h, b, "preserveAspectRatio='xMidYMid slice'")


def art_chalk():
    b = ("<g fill='none' stroke='#eef3ff' stroke-linecap='round'>"
         "<path d='M-6 112Q200 214 406 112' stroke-width='1.6' stroke-dasharray='9 6 2 6' opacity='.34'/>"
         "<path d='M-6 124Q200 224 406 124' stroke-width='.8' opacity='.2'/></g>")
    for x, y, c, rot in [(36, 46, '♠', -16), (364, 46, '♥', 14), (70, 118, '♣', 8), (330, 118, '♦', -8)]:
        b += f"<text x='{x}' y='{y}' font-size='30' font-family='serif' text-anchor='middle' transform='rotate({rot} {x} {y})' fill='none' stroke='#eef3ff' stroke-width='.9' stroke-dasharray='5 2' opacity='.3'>{c}</text>"
    for _ in range(90):
        b += f"<circle cx='{f(R.uniform(0, 400))}' cy='{f(R.uniform(0, 200))}' r='{f(R.uniform(.3, 1))}' fill='#fff' opacity='{f(R.uniform(.05, .22))}'/>"
    return svg(400, 200, b, "preserveAspectRatio='xMidYMax slice'")


def art_carbon():
    b = ("<defs><linearGradient id='a' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3a3c45'/><stop offset='1' stop-color='#0e0f13'/></linearGradient>"
         "<linearGradient id='b' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#2a2c33'/><stop offset='1' stop-color='#08090c'/></linearGradient></defs>"
         "<rect width='16' height='16' fill='#0b0c10'/>"
         "<rect x='.6' y='.6' width='6.8' height='6.8' rx='1' fill='url(#a)'/><rect x='8.6' y='8.6' width='6.8' height='6.8' rx='1' fill='url(#a)'/>"
         "<rect x='8.6' y='.6' width='6.8' height='6.8' rx='1' fill='url(#b)'/><rect x='.6' y='8.6' width='6.8' height='6.8' rx='1' fill='url(#b)'/>")
    return svg(16, 16, b)


def veins(n, color, wmin, wmax, op):
    b = ''
    for _ in range(n):
        x, y = R.uniform(-30, 380), -10 if R.random() < .7 else R.uniform(0, 180)
        ang = R.uniform(.35, 1.2)
        d = f'M{f(x)} {f(y)}'
        pts = []
        for k in range(7):
            x += math.cos(ang)*R.uniform(20, 46)
            y += math.sin(ang)*R.uniform(16, 40)
            ang += R.uniform(-.55, .55)
            d += f'Q{f(x+R.uniform(-14, 14))} {f(y+R.uniform(-14, 14))} {f(x)} {f(y)}'
            pts.append((x, y, ang))
        b += f"<path d='{d}' fill='none' stroke='{color}' stroke-width='{f(R.uniform(wmin, wmax))}' stroke-linecap='round' opacity='{op}'/>"
        for x, y, a in R.sample(pts, 3):
            a2 = a + R.choice([-1, 1])*R.uniform(.6, 1.1)
            b += f"<path d='M{f(x)} {f(y)}q{f(math.cos(a2)*18)} {f(math.sin(a2)*8)} {f(math.cos(a2)*40)} {f(math.sin(a2)*34)}' fill='none' stroke='{color}' stroke-width='{f(wmin*.6)}' stroke-linecap='round' opacity='{op*.7:.2f}'/>"
    return b


def leaf(x, y, ang, ln, wd, col):
    return (f"<g transform='translate({f(x)} {f(y)}) rotate({f(ang)})'>"
            f"<path d='M0 0C{f(ln*.22)} {f(-wd)} {f(ln*.68)} {f(-wd*.86)} {f(ln)} 0C{f(ln*.68)} {f(wd*.86)} {f(ln*.22)} {f(wd)} 0 0Z' fill='{col}'/>"
            f"<path d='M2 0Q{f(ln*.5)} {f(-wd*.08)} {f(ln*.92)} 0' stroke='#a8e59a' stroke-opacity='.4' stroke-width='1' fill='none'/>"
            + ''.join(f"<path d='M{f(ln*t)} 0l{f(ln*.14)} {f(s*wd*.55)}' stroke='#a8e59a' stroke-opacity='.22' stroke-width='.8' fill='none'/>" for t in (.22, .4, .58) for s in (-1, 1))
            + "</g>")


def art_leaves():
    b = ''
    greens = ['#0f4a24', '#17602d', '#1f7436', '#2b8a40', '#123f22', '#38984a']
    for base, amin, amax, n in [((-12, -8), 5, 85, 9), ((412, -8), 95, 175, 9), ((-16, 208), -80, -6, 8), ((416, 208), -174, -100, 8)]:
        for k in range(n):
            ang = amin + (amax-amin)*k/(n-1) + R.uniform(-7, 7)
            ln = R.uniform(52, 100)
            b += leaf(base[0]+R.uniform(-6, 6), base[1]+R.uniform(-6, 6), ang, ln, ln*R.uniform(.19, .27), R.choice(greens))
    return svg(400, 200, b, "preserveAspectRatio='none'")


def wave(w, h, amp, base, col, op, foam=0):
    d = f'M0 {base}Q{w/4} {base-amp} {w/2} {base}T{w} {base}'
    b = f"<path d='{d}V{h}H0Z' fill='{col}' opacity='{op}'/>"
    if foam:
        b += f"<path d='{d}' fill='none' stroke='#e6fbff' stroke-width='1.6' opacity='{foam}'/>"
    return svg(w, h, b)


def circuit_paths():
    T = 180
    paths, pads = [], []
    step = 20
    for k in range(13):
        x, y = R.randrange(1, 9)*step, R.randrange(1, 9)*step
        pts = [(x, y)]
        d = R.choice([(1, 0), (0, 1)])
        for s in range(R.randrange(2, 4)):
            ln = R.randrange(1, 3)*step
            x, y = x + d[0]*ln, y + d[1]*ln
            pts.append((x, y))
            diag = (d[0] or R.choice([-1, 1]), d[1] or R.choice([-1, 1]))
            x, y = x + diag[0]*step*.6, y + diag[1]*step*.6
            pts.append((x, y))
            d = (d[1], d[0]) if R.random() < .5 else d
        pts = [(min(T-6, max(6, a)), min(T-6, max(6, b))) for a, b in pts]
        paths.append('M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in pts))
        pads += [pts[0], pts[-1]]
    return T, paths, pads


def art_circuit():
    T, paths, pads = circuit_paths()

    def draw(col, sw, op, pad_fill):
        b = ''.join(f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{sw}' stroke-linejoin='round' opacity='{op}'/>" for d in paths)
        b += ''.join(f"<circle cx='{f(x)}' cy='{f(y)}' r='3.2' fill='{pad_fill}' stroke='{col}' stroke-width='1.6' opacity='{op}'/>" for x, y in pads)
        return svg(T, T, b)
    return draw('#2b6f96', 1.6, .55, '#0a1024'), draw('#fff', 2.4, 1, '#fff')


def art_planet():
    b = ("<defs><radialGradient id='p' cx='.35' cy='.3' r='.8'><stop offset='0' stop-color='#ffb27a'/><stop offset='.5' stop-color='#c4497e'/><stop offset='1' stop-color='#2a0f4f'/></radialGradient>"
         "<linearGradient id='r' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#8fd6ff' stop-opacity='0'/><stop offset='.5' stop-color='#cfeaff'/><stop offset='1' stop-color='#8fd6ff' stop-opacity='.15'/></linearGradient></defs>"
         "<g transform='translate(356 148) rotate(-18)'>"
         "<ellipse rx='66' ry='17' fill='none' stroke='url(#r)' stroke-width='5' opacity='.55'/>"
         "<circle r='34' fill='url(#p)'/>"
         "<path d='M-32 -8C-10 -2 14 -4 33 -12M-33 8C-8 16 18 12 31 2' stroke='#ffd9b0' stroke-width='3' fill='none' opacity='.28'/>"
         "<path d='M-66 0A66 17 0 0 0 66 0' fill='none' stroke='url(#r)' stroke-width='5'/></g>"
         "<circle cx='40' cy='34' r='9' fill='#9fb6ff' opacity='.55'/><circle cx='37' cy='31' r='9' fill='#141138' opacity='.55'/>")
    return svg(400, 200, b, "preserveAspectRatio='xMaxYMax slice'")


def art_disco_floor():
    b = ''
    for i in range(4):
        for j in range(4):
            b += f"<rect x='{i*24+1}' y='{j*24+1}' width='22' height='22' rx='3' fill='{R.choice(['#ff4f9a', '#4fd8ff', '#ffd166', '#a374ff', '#ffffff'])}' opacity='{f(R.uniform(.03, .11))}'/>"
    return svg(96, 96, b)


def cracks():
    T = 200
    lines = []
    for k in range(9):
        x, y = R.uniform(0, T), R.uniform(0, T)
        a = R.uniform(0, 6.28)
        pts = [(x, y)]
        for s in range(6):
            a += R.uniform(-.9, .9)
            x += math.cos(a)*R.uniform(10, 24)
            y += math.sin(a)*R.uniform(10, 24)
            pts.append((x, y))
        lines.append(pts)

    def draw(col, sw, op):
        b = ''
        for pts in lines:
            d = 'M' + 'L'.join(f'{f(a)} {f(c)}' for a, c in pts)
            for dx in (-T, 0, T):
                for dy in (-T, 0, T):
                    b += f"<path transform='translate({dx} {dy})' d='{d}' fill='none' stroke='{col}' stroke-width='{sw}' stroke-linejoin='round' stroke-linecap='round' opacity='{op}'/>"
        return svg(T, T, b)
    return draw('#a8340a', 2.4, .75), draw('#fff', 4.5, 1)


def embers(T, n):
    b = ''
    for _ in range(n):
        x, y, r = R.uniform(4, T-4), R.uniform(4, T-4), R.uniform(.8, 2.2)
        b += f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r*2.6)}' fill='#ff7a1a' opacity='.22'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='#ffd27a' opacity='{f(R.uniform(.6, 1))}'/>"
    return svg(T, T, b)


def glow_dots(T, n, core, halo):
    b = ''
    for _ in range(n):
        x, y, r = R.uniform(10, T-10), R.uniform(10, T-10), R.uniform(.9, 1.9)
        b += f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r*3.4)}' fill='{halo}' opacity='.2'/><circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='{core}' opacity='.95'/>"
    return svg(T, T, b)


# ---------- assemblage ----------
# Chaque tapis : le fond sur l'élément, puis des calques animés (<tf-fx>) qui ne bougent qu'avec
# transform / opacity : le téléphone les anime à part, ils ne se figent pas quand le jeu travaille.
IDS = ['casino', 'nuit', 'bordeaux', 'neon', 'leopard', 'galaxie', 'royal', 'sable', 'rubis', 'ardoise', 'carbone', 'marbre',
       'jungle', 'vagues', 'circuit', 'cosmos', 'discotf', 'fusion']
HOSTS = ':is(.dealer-zone,.table,.wt-felt,.ch-felt,.vfelt,.drap)'
css = []
kf = []


def theme(i, bg, trim, glow, shine):
    css.append(f'{HOSTS}.tf-{i}{{background:{bg}!important;--tshine:{shine}}}')
    css.append(f':is(.dealer-zone,.table,.wt-felt):not(.drap).tf-{i}{{border-bottom-color:{trim}!important;box-shadow:0 10px 30px -10px {glow},inset 0 0 40px -14px rgba(0,0,0,.7)!important}}')
    css.append(f':is(.ch-felt,.vfelt).tf-{i}{{border-top-color:{trim}!important}}')


def box(i, slot, rules):
    css.append(f':is(.tf-{i},.fd-{i})>tf-fx>tf-{slot}{{{rules}}}')


def move(i, slot, rules):
    css.append(f':is(.tf-{i},.fd-{i})>tf-fx>tf-{slot}>tf-m{{{rules}}}')


def anim(name, frames):
    kf.append(f'@keyframes {name}{{{frames}}}')


def mask(m):
    return f'-webkit-mask:{m};mask:{m};'


def sheen(i, slot, color, dur, width=55, angle=105, delay=0):
    move(i, slot, f'right:auto;width:{width}%;background:linear-gradient({angle}deg,transparent 18%,{color} 50%,transparent 82%);'
                  f'animation:tfx-sweep {dur}s ease-in-out {delay}s infinite backwards')


anim('tfx-sweep', f'0%{{transform:translateX(-110%)}}62%,100%{{transform:translateX({int(100/.55)+12}%)}}')
anim('tfx-spot', 'from{transform:translateX(-22%)}to{transform:translateX(64%)}')
anim('tfx-breathe', 'from{opacity:.2}to{opacity:1}')
anim('tfx-blink', 'from{opacity:.05}to{opacity:.95}')
anim('tfx-knilb', 'from{opacity:.9}to{opacity:.1}')

NOISE, NOISE_SOFT = noise('.11'), noise('.07')
shade = 'radial-gradient(75% 62% at 50% 56%,rgba(0,0,0,.30),transparent 75%)'

# 1. Vert casino : feutre, liseré doré imprimé qui s'allume au passage d'un projecteur
casino_art = art_casino()
theme('casino', f'{casino_art} center bottom/cover,{NOISE},radial-gradient(130% 120% at 50% 0%,#23876c 0%,#10543f 48%,#05251d 100%)',
      '#e8c36a', 'rgba(64,220,170,.75)', '#fff3c4')
css.append(f'.fz-velours{{--tshine:#fff3c4}}')
for h in (':is(.tf-casino,.fd-casino)', '.fz-velours'):
    css.append(f'{h}>tf-fx>tf-a>tf-m{{right:auto;width:60%;background:radial-gradient(closest-side,rgba(255,240,190,.30),transparent);animation:tfx-spot 7s ease-in-out infinite alternate}}')
box('casino', 'b', mask(f'{casino_art} center bottom/cover'))
sheen('casino', 'b', '#fff8d6', 6.5, 45)

# 2. Bleu nuit : lune, étoiles qui scintillent, étoile filante
theme('nuit', f'{art_stars_night()} center top/cover,radial-gradient(130% 130% at 50% 0%,#1d3a86 0%,#0d1b4e 46%,#04081e 100%)',
      '#a9c6ff', 'rgba(110,160,255,.8)', '#e8f1ff')
move('nuit', 'a', f'background:{art_twinkle("#eaf2ff", 13)} center/cover;animation:tfx-blink 2.6s ease-in-out infinite alternate')
move('nuit', 'b', f'background:{art_twinkle("#bcd4ff", 13)} center/cover;animation:tfx-knilb 3.7s ease-in-out infinite alternate')
move('nuit', 'c', 'inset:0 auto auto 0;width:96px;height:2px;border-radius:2px;background:linear-gradient(90deg,transparent,#fff);opacity:0;animation:tfx-shoot 9s linear infinite')
anim('tfx-shoot', '0%{transform:translate(-110px,-14px) rotate(24deg);opacity:0}2%{opacity:1}11%{transform:translate(340px,186px) rotate(24deg);opacity:0}100%{transform:translate(340px,186px) rotate(24deg);opacity:0}')

# 3. Bordeaux : velours damassé, la soie s'allume au passage de la lumière
damask = art_damask()
theme('bordeaux', f'{shade},{damask} 0 0/84px 84px,{NOISE_SOFT},radial-gradient(130% 130% at 50% 0%,#98203f 0%,#5a0d22 50%,#22030c 100%)',
      '#e9bd63', 'rgba(230,60,100,.7)', '#ffe2a6')
box('bordeaux', 'a', mask(f'{damask} 0 0/84px 84px'))
sheen('bordeaux', 'a', '#ffd9e0', 7, 55)
sheen('bordeaux', 'b', 'rgba(255,170,185,.17)', 7, 55)

# 4. Violet néon : grille synthwave qui avance, halo qui pulse
theme('neon', 'radial-gradient(60% 46% at 50% 100%,rgba(255,60,170,.45),transparent 70%),radial-gradient(130% 120% at 50% 0%,#3a1378 0%,#1a0840 50%,#08021a 100%)',
      '#ff4fb8', 'rgba(255,60,180,.9)', '#fff')
box('neon', 'a', mask('linear-gradient(to top,#000 0%,rgba(0,0,0,.35) 32%,transparent 54%)') +
    'background:repeating-linear-gradient(90deg,rgba(90,220,255,.34) 0 1px,transparent 1px 34px)')
move('neon', 'a', 'top:-18px;background:repeating-linear-gradient(0deg,rgba(255,90,200,.6) 0 1px,transparent 1px 18px);animation:tfx-grid 1.8s linear infinite')
anim('tfx-grid', 'to{transform:translateY(18px)}')
move('neon', 'b', 'background:radial-gradient(70% 34% at 50% 104%,rgba(255,90,200,.55),transparent 70%),radial-gradient(50% 30% at 50% -6%,rgba(120,90,255,.6),transparent 70%);animation:tfx-breathe 3.2s ease-in-out infinite alternate')

# 5. Léopard : vraies rosaces, reflet doré
theme('leopard', f'radial-gradient(70% 66% at 50% 52%,rgba(30,14,2,.66),rgba(30,14,2,.2) 62%,transparent 82%),{art_leopard()} 0 0/112px 112px,{NOISE_SOFT},radial-gradient(130% 130% at 50% 0%,#e8ad52 0%,#b9782b 52%,#6b4015 100%)',
      '#ffd98a', 'rgba(255,180,70,.75)', '#fff6d8')
sheen('leopard', 'a', 'rgba(255,233,160,.34)', 6.5, 50)

# 6. Galaxie : nébuleuses qui dérivent, étoiles, étoile filante
theme('galaxie', f'{svg(220, 220, stars(220, 220, 85, .35, 1.1))} 0 0/220px 220px,linear-gradient(180deg,#0b0626,#120a35 55%,#06031a)',
      '#8be0ff', 'rgba(170,110,255,.85)', '#e9d8ff')
move('galaxie', 'a', 'inset:-14%;background:radial-gradient(closest-side,rgba(186,80,255,.55),transparent) 0 0/66% 110% no-repeat,radial-gradient(closest-side,rgba(255,80,170,.34),transparent) 72% 10%/50% 80% no-repeat;animation:tfx-neb 11s ease-in-out infinite alternate')
move('galaxie', 'b', 'inset:-14%;background:radial-gradient(closest-side,rgba(40,140,255,.5),transparent) 100% 100%/70% 105% no-repeat,radial-gradient(closest-side,rgba(60,230,220,.25),transparent) 18% 90%/44% 70% no-repeat;animation:tfx-ben 9s ease-in-out infinite alternate')
anim('tfx-neb', 'from{transform:translate(-5%,-4%) scale(1)}to{transform:translate(9%,7%) scale(1.18)}')
anim('tfx-ben', 'from{transform:translate(6%,4%) scale(1.14)}to{transform:translate(-8%,-6%) scale(1)}')
move('galaxie', 'c', 'inset:0 auto auto 0;width:110px;height:2px;border-radius:2px;background:linear-gradient(90deg,transparent,#cfe8ff 60%,#fff);opacity:0;animation:tfx-shoot 7s linear 1s infinite backwards')
css.append(f':is(.tf-galaxie,.fd-galaxie)>tf-fx>tf-c{{background:{art_twinkle("#fff", 9)} center/cover}}')

# 7. Bleu royal : fleurs de lys dorées qui s'illuminent
fleurs = art_royal()
theme('royal', f'{shade},{fleurs} 0 0/76px 76px,{NOISE_SOFT},radial-gradient(130% 130% at 50% 0%,#3a63e0 0%,#1b3796 48%,#081238 100%)',
      '#f3cd6c', 'rgba(90,130,255,.8)', '#fff0bd')
box('royal', 'a', mask(f'{fleurs} 0 0/76px 76px'))
sheen('royal', 'a', '#fff1b8', 6, 55)
move('royal', 'b', 'background:radial-gradient(60% 80% at 50% 0%,rgba(190,215,255,.38),transparent 72%);animation:tfx-breathe 4.5s ease-in-out infinite alternate')

# 8. Sable : coucher de soleil sur les dunes, vent de sable
theme('sable', f'radial-gradient(64% 58% at 46% 56%,rgba(40,14,4,.34),transparent 75%),{art_dunes()} center bottom/cover,linear-gradient(180deg,#3d1b3a 0%,#8a3a3a 42%,#d9803f 74%,#7a481c 100%)',
      '#ffd489', 'rgba(255,150,70,.75)', '#fff1cf')
move('sable', 'a', f'left:-160px;background:{glow_dots(160, 8, "#ffe9bd", "#ffd08a")} 0 0/160px 160px;opacity:.6;animation:tfx-wind1 7s linear infinite')
move('sable', 'b', f'left:-230px;background:{glow_dots(230, 7, "#fff3d6", "#ffc27a")} 0 0/230px 230px;opacity:.45;animation:tfx-wind2 15s linear infinite')
move('sable', 'c', 'background:radial-gradient(34% 46% at 79% 40%,rgba(255,214,120,.5),transparent 70%);animation:tfx-breathe 4s ease-in-out infinite alternate')
anim('tfx-wind1', 'to{transform:translateX(160px)}')
anim('tfx-wind2', 'to{transform:translateX(230px)}')

# 9. Rubis : facettes de pierre taillée, éclats
theme('rubis', f'radial-gradient(70% 64% at 50% 54%,rgba(30,0,10,.52),transparent 78%),linear-gradient(180deg,rgba(255,120,150,.16),rgba(0,0,0,.34)),{art_facets(["#8f0b2c", "#a90f36", "#c01541", "#6d0822", "#b31040", "#7c0a27", "#d62b55"])} center/cover',
      '#ff9ab5', 'rgba(255,45,100,.85)', '#ffe1e9')
move('rubis', 'a', f'background:{art_twinkle("#fff", 8)} center/cover;animation:tfx-blink 1.9s ease-in-out infinite alternate')
move('rubis', 'b', f'background:{art_twinkle("#ffd0dc", 8)} center/cover;animation:tfx-knilb 2.7s ease-in-out infinite alternate')
sheen('rubis', 'c', 'rgba(255,205,220,.34)', 5, 45)

# 10. Ardoise : craie sur pierre, poussière de craie, lumière lente
theme('ardoise', f'{art_chalk()} center bottom/cover,{noise(".13")},radial-gradient(130% 130% at 50% 0%,#566276 0%,#2e3644 50%,#141820 100%)',
      '#c3cfe2', 'rgba(150,175,215,.6)', '#fff')
move('ardoise', 'a', 'right:auto;width:60%;background:radial-gradient(closest-side,rgba(220,232,255,.17),transparent);animation:tfx-spot 10s ease-in-out infinite alternate')
move('ardoise', 'b', f'top:-200px;background:{svg(200, 200, stars(200, 200, 16, .5, 1.3, op=(.25, .7)))} 0 0/200px 200px;animation:tfx-dust 18s linear infinite')
anim('tfx-dust', 'to{transform:translateY(200px)}')

# 11. Carbone : fibre tressée, grand reflet métallique cyan
theme('carbone', f'radial-gradient(120% 110% at 50% 0%,rgba(130,150,180,.20),transparent 55%),linear-gradient(180deg,transparent 40%,rgba(0,0,0,.45)),{art_carbon()} 0 0/11px 11px',
      '#4fe3ff', 'rgba(60,220,255,.8)', '#e2fbff')
sheen('carbone', 'a', 'rgba(150,232,255,.30)', 4.6, 55, 112)
move('carbone', 'b', 'background:radial-gradient(60% 40% at 50% 104%,rgba(60,220,255,.34),transparent 70%);animation:tfx-breathe 3.6s ease-in-out infinite alternate')

# 12. Marbre : veines grises et or qui s'illuminent
gold_v = svg(400, 200, veins(5, '#b8862b', 1.1, 2.4, .95), "preserveAspectRatio='xMidYMid slice'")
grey_v = svg(400, 200, veins(9, '#8d8699', .8, 3.2, .42), "preserveAspectRatio='xMidYMid slice'")
theme('marbre', f'{gold_v} center/cover,{grey_v} center/cover,radial-gradient(130% 130% at 50% 0%,#fdfbf8 0%,#e8e2e9 55%,#c3bbc9 100%)',
      '#d4a441', 'rgba(212,164,65,.7)', '#ffefb4')
box('marbre', 'a', mask(f'{gold_v} center/cover'))
move('marbre', 'a', 'right:auto;width:55%;background:linear-gradient(105deg,transparent 15%,#ffe27a 35%,#fff 50%,#ffd766 65%,transparent 85%);animation:tfx-sweep 4.8s ease-in-out infinite')
css.append('.dealer-zone.tf-marbre .label{color:#3a3346}')

# 13. Jungle : grandes feuilles, feuillage qui bouge au vent, lucioles
theme('jungle', f'{art_leaves()} center/100% 100%,radial-gradient(60% 70% at 50% 40%,#2c6a3c 0%,#12401f 52%,#04170b 100%)',
      '#a6ec6f', 'rgba(120,220,90,.65)', '#eaffc9')
move('jungle', 'a', f'top:-170px;bottom:-170px;left:-170px;background:{glow_dots(170, 6, "#f4ffb0", "#c9ff5e")} 0 0/170px 170px;animation:tfx-fly 19s linear infinite')
move('jungle', 'b', f'top:-250px;left:-250px;background:{glow_dots(250, 7, "#fff6a0", "#ffe45e")} 0 0/250px 250px;animation:tfx-fly2 31s linear infinite')
box('jungle', 'a', 'animation:tfx-breathe 2.3s ease-in-out infinite alternate')
anim('tfx-fly', 'to{transform:translate(170px,-170px)}')
anim('tfx-fly2', 'to{transform:translate(250px,250px)}')


def frond(x, y, angs, col):
    return ''.join(leaf(x, y, a, R.uniform(70, 96), R.uniform(15, 21), col) for a in angs)


fr_l = svg(130, 130, frond(-6, -6, (16, 44, 72), '#2f9443'))
fr_r = svg(130, 130, frond(136, -6, (108, 136, 164), '#27833b'))
css.append(f':is(.tf-jungle,.fd-jungle)>tf-fx>tf-c>tf-m{{inset:0 auto auto 0;width:96px;height:96px;background:{fr_l} 0 0/contain no-repeat;transform-origin:0 0;animation:tfx-sway 4.2s ease-in-out infinite alternate}}')
css.append(f':is(.tf-jungle,.fd-jungle)>tf-fx>tf-c::after{{content:"";position:absolute;top:0;right:0;width:96px;height:96px;background:{fr_r} 0 0/contain no-repeat;transform-origin:100% 0;animation:tfx-yaws 5.3s ease-in-out infinite alternate}}')
anim('tfx-sway', 'from{transform:rotate(-5deg)}to{transform:rotate(6deg)}')
anim('tfx-yaws', 'from{transform:rotate(5deg)}to{transform:rotate(-6deg)}')

# 14. Vagues : trois houles qui défilent
w1, w2, w3 = wave(180, 70, 22, 30, '#1391b4', .55, .35), wave(240, 56, 18, 26, '#0a6c97', .8, .3), wave(150, 40, 12, 18, '#054a74', .95, .55)
theme('vagues', 'radial-gradient(40% 60% at 80% 8%,rgba(190,245,255,.34),transparent 70%),linear-gradient(180deg,#08597c 0%,#0a6f92 40%,#064668 72%,#032743 100%)',
      '#7fe8ff', 'rgba(70,200,255,.8)', '#e8fdff')
for slot, w, img, hh, bottom, dur, frm in (('a', 180, w1, 70, 12, 6.5, 'to{transform:translateX(180px)}'),
                                           ('b', 240, w2, 56, 6, 11, 'to{transform:translateX(240px)}'),
                                           ('c', 150, w3, 40, 0, 4.6, 'to{transform:translateX(0)}')):
    start = f'transform:translateX({w}px);' if slot == 'c' else ''
    move('vagues', slot, f'top:auto;left:-{w}px;bottom:{bottom}px;height:{hh}px;{start}background:{img} 0 100%/{w}px {hh}px repeat-x;animation:tfx-sea{slot} {dur}s linear infinite')
    anim(f'tfx-sea{slot}', frm)
    box('vagues', slot, f'animation:tfx-bob{slot} {dur*.55:.1f}s ease-in-out infinite alternate')
anim('tfx-boba', 'to{transform:translateY(-5px)}')
anim('tfx-bobb', 'to{transform:translateY(4px)}')
anim('tfx-bobc', 'to{transform:translateY(-3px)}')

# 15. Circuit néon : la lumière parcourt les pistes
base_c, mask_c = art_circuit()
theme('circuit', f'radial-gradient(70% 66% at 50% 56%,rgba(5,7,20,.78),rgba(5,7,20,.3) 66%,transparent 85%),{base_c} 0 0/150px 150px,radial-gradient(130% 130% at 50% 0%,#132050 0%,#090d24 55%,#04050f 100%)',
      '#4fd8ff', 'rgba(60,200,255,.8)', '#fff')
for slot in ('a', 'b'):
    box('circuit', slot, mask(f'{mask_c} 0 0/150px 150px'))
move('circuit', 'a', 'top:-150px;left:-300px;background:radial-gradient(closest-side,#7ff3ff,rgba(79,216,255,.7) 45%,transparent) 0 0/150px 150px;animation:tfx-pa 5s linear infinite')
move('circuit', 'b', 'right:-210px;top:-210px;background:radial-gradient(closest-side,#ff9ac9,rgba(255,79,154,.65) 45%,transparent) 0 0/210px 210px;animation:tfx-pb 6.5s linear infinite')
anim('tfx-pa', 'to{transform:translate(300px,150px)}')
anim('tfx-pb', 'to{transform:translate(-210px,210px)}')

# 16. Cosmos : planète à anneaux, étoiles en profondeur
theme('cosmos', f'{art_planet()} right bottom/cover,radial-gradient(70% 80% at 18% 0%,rgba(110,60,210,.55),transparent 70%),linear-gradient(170deg,#141044,#06061c 60%,#02030d)',
      '#b99bff', 'rgba(150,110,255,.8)', '#f0e8ff')
move('cosmos', 'a', f'top:-120px;right:-120px;background:{svg(120, 120, stars(120, 120, 10, .4, .9))} 0 0/120px 120px;animation:tfx-sp1 14s linear infinite')
move('cosmos', 'b', f'top:-190px;right:-190px;background:{svg(190, 190, stars(190, 190, 7, .9, 1.8, "#cfe4ff"))} 0 0/190px 190px;animation:tfx-sp2 13s linear infinite')
move('cosmos', 'c', 'background:radial-gradient(34% 44% at 89% 74%,rgba(255,140,190,.34),transparent 70%);animation:tfx-breathe 5s ease-in-out infinite alternate')
anim('tfx-sp1', 'to{transform:translate(-120px,120px)}')
anim('tfx-sp2', 'to{transform:translate(-190px,190px)}')

# 17. Disco : dalles qui clignotent, projecteurs de couleur qui tournent
theme('discotf', f'{art_disco_floor()} 0 0/96px 96px,radial-gradient(130% 130% at 50% 0%,#3a1668 0%,#1b0a38 52%,#08031a 100%)',
      '#fff', 'rgba(255,79,180,.9)', '#fff')
for slot, col, pos, frm, dur in (('a', '255,60,150', 'left:0;top:-10%', '0%{transform:translate(-25%,0)}33%{transform:translate(90%,12%)}66%{transform:translate(35%,-8%)}100%{transform:translate(-25%,0)}', 6.4),
                                 ('b', '60,215,255', 'left:45%;top:-5%', '0%{transform:translate(35%,0)}33%{transform:translate(-55%,14%)}66%{transform:translate(-90%,-4%)}100%{transform:translate(35%,0)}', 7.6),
                                 ('c', '255,200,70', 'left:22%;top:10%', '0%{transform:translate(0,12%)}33%{transform:translate(65%,-14%)}66%{transform:translate(-65%,-2%)}100%{transform:translate(0,12%)}', 5.6)):
    move('discotf', slot, f'{pos};right:auto;bottom:auto;width:55%;height:105%;background:radial-gradient(closest-side,rgba({col},.52),transparent);animation:tfx-disco{slot} {dur}s ease-in-out infinite')
    anim(f'tfx-disco{slot}', frm)
css.append(f':is(.tf-discotf,.fd-discotf)>tf-fx>tf-a::before{{content:"";position:absolute;inset:0;background:{art_disco_floor()} 0 0/96px 96px;animation:tfx-knilb .9s steps(2,end) infinite alternate}}')

# 18. Fusion : lave qui bat dans les fissures, braises qui montent
base_f, mask_f = cracks()
theme('fusion', f'radial-gradient(70% 62% at 50% 52%,rgba(10,2,0,.55),transparent 80%),{base_f} 0 0/170px 170px,radial-gradient(90% 75% at 50% 118%,rgba(255,110,10,.85),transparent 70%),linear-gradient(165deg,#2a0c05,#0e0302 65%)',
      '#ff8a2a', 'rgba(255,100,20,.95)', '#ffe0a8')
for slot in ('a', 'b'):
    box('fusion', slot, mask(f'{mask_f} 0 0/170px 170px'))
move('fusion', 'a', 'top:0;bottom:-190px;left:-190px;background:radial-gradient(closest-side,#ffe28a,rgba(255,120,20,.85) 45%,transparent) 0 0/190px 190px;animation:tfx-la 8s linear infinite')
move('fusion', 'b', 'bottom:-260px;right:-260px;background:radial-gradient(closest-side,#ffb24a,rgba(255,60,0,.7) 50%,transparent) 0 0/260px 260px;animation:tfx-lb 12s linear infinite')
anim('tfx-la', 'to{transform:translate(190px,-190px)}')
anim('tfx-lb', 'to{transform:translate(-260px,-260px)}')
box('fusion', 'c', mask('linear-gradient(to top,#000,transparent 88%)'))
move('fusion', 'c', f'bottom:-170px;background:{embers(170, 13)} 0 0/170px 170px;animation:tfx-rise 5.5s linear infinite')
anim('tfx-rise', 'to{transform:translateY(-170px)}')

# ---------- fonds d'appli assortis ----------
def voile(a=.34, centre=.2):
    return f'radial-gradient(80% 60% at 50% 46%,rgba(4,3,10,{centre}),transparent 80%),linear-gradient(rgba(6,4,14,{a}),rgba(6,4,14,{a}))'


def portrait(body, ratio='xMidYMid slice'):
    return svg(400, 860, body, f"preserveAspectRatio='{ratio}'")


def scint(color, n=30):
    return portrait(''.join(spark(R.uniform(10, 390), R.uniform(10, 850), R.uniform(2.5, 6), color, f(R.uniform(.5, 1))) for _ in range(n)))


FONDS = {}
# vert casino : grandes lignes dorées de table, enseignes
b = "<g fill='none' stroke='#f0cf7a'>"
for y, o in ((150, .28), (640, .5)):
    b += (f"<path d='M-20 {y}Q200 {y+130} 420 {y}' stroke-width='2.4' opacity='{o}'/><path d='M-20 {y+14}Q200 {y+144} 420 {y+14}' stroke-width='1' opacity='{o*.75:.2f}'/>"
          f"<path d='M-20 {y-13}Q200 {y+117} 420 {y-13}' stroke-width='.9' stroke-dasharray='1 8' stroke-linecap='round' opacity='{o}'/>")
b += "</g>"
for x, y, c, r, sz in ((48, 92, '♠', -14, 40), (352, 250, '♥', 12, 34), (40, 430, '♦', 10, 30), (356, 540, '♣', -12, 38), (200, 812, '♠', 0, 46)):
    b += f"<text x='{x}' y='{y}' font-size='{sz}' font-family='serif' text-anchor='middle' transform='rotate({r} {x} {y})' fill='#f0cf7a' opacity='.16'>{c}</text>"
casino_p = portrait(b)
FONDS['casino'] = f'{voile(.22)},{casino_p} center/cover,{NOISE_SOFT},radial-gradient(90% 62% at 50% 34%,#1c6e57 0%,#0c3f30 55%,#041a13 100%)'
css.append(f'.fd-casino>tf-fx>tf-b{{{mask(casino_p + " center/cover")}}}')
# bleu nuit : lune et ciel étoilé
lune = svg(160, 160, "<defs><mask id='m'><circle cx='80' cy='80' r='30' fill='#fff'/><circle cx='95' cy='70' r='27' fill='#000'/></mask>"
           "<radialGradient id='g'><stop offset='0' stop-color='#fff3c4' stop-opacity='.4'/><stop offset='1' stop-color='#fff3c4' stop-opacity='0'/></radialGradient></defs>"
           "<circle cx='76' cy='82' r='74' fill='url(#g)'/><circle cx='80' cy='80' r='30' fill='#ffeeb0' mask='url(#m)'/>")
FONDS['nuit'] = f'{lune} right 6% top 9%/130px 130px no-repeat,{svg(220, 220, stars(220, 220, 46, .35, 1.2))} 0 0/220px 220px,radial-gradient(120% 70% at 50% 0%,#17306f 0%,#0a153e 50%,#03061a 100%)'
css.append(f'.fd-nuit>tf-fx>tf-a>tf-m{{background:{scint("#eaf2ff")} center/cover}}.fd-nuit>tf-fx>tf-b>tf-m{{background:{scint("#bcd4ff")} center/cover}}')
FONDS['bordeaux'] = f'{voile(.3)},{damask} 0 0/110px 110px,{NOISE_SOFT},radial-gradient(100% 70% at 50% 20%,#7d1a34 0%,#48091b 55%,#1a0209 100%)'
css.append(f'.fd-bordeaux>tf-fx>tf-a{{{mask(damask + " 0 0/110px 110px")}}}')
FONDS['neon'] = 'radial-gradient(70% 26% at 50% 100%,rgba(255,60,170,.42),transparent 70%),radial-gradient(90% 34% at 50% 0%,rgba(110,70,255,.45),transparent 72%),linear-gradient(#12062e 0%,#0a0322 55%,#1a0638 100%)'
FONDS['leopard'] = f'{voile(.62, .42)},{art_leopard()} 0 0/130px 130px,{NOISE_SOFT},linear-gradient(160deg,#d59a45,#8c561d 55%,#4a2a0c)'
FONDS['royal'] = f'{voile(.3)},{fleurs} 0 0/96px 96px,{NOISE_SOFT},radial-gradient(100% 70% at 50% 14%,#2c4fc0 0%,#132872 52%,#050c2a 100%)'
css.append(f'.fd-royal>tf-fx>tf-a{{{mask(fleurs + " 0 0/96px 96px")}}}')
# sable : coucher de soleil, dunes en bas
b = ("<defs><radialGradient id='s'><stop offset='0' stop-color='#fff0bd'/><stop offset='.32' stop-color='#ffc85e'/><stop offset='1' stop-color='#ff8a3c' stop-opacity='0'/></radialGradient>"
     "<linearGradient id='a' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#b4732f'/><stop offset='1' stop-color='#5f3712'/></linearGradient>"
     "<linearGradient id='c' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#88501e'/><stop offset='1' stop-color='#3c2009'/></linearGradient>"
     "<linearGradient id='d' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#55300f'/><stop offset='1' stop-color='#1d0e03'/></linearGradient></defs>"
     "<circle cx='292' cy='612' r='110' fill='url(#s)'/>"
     "<path d='M0 668C60 622 120 634 184 668C246 700 300 624 400 640V860H0Z' fill='url(#a)'/>"
     "<path d='M184 668C246 700 300 624 400 640C330 646 288 704 226 710C210 694 196 680 184 668Z' fill='#e6a860' opacity='.35'/>"
     "<path d='M0 722C74 692 138 752 232 730C310 712 356 696 400 716V860H0Z' fill='url(#c)'/>"
     "<path d='M0 790C92 758 180 812 276 790C336 778 372 784 400 794V860H0Z' fill='url(#d)'/>")
FONDS['sable'] = f'{voile(.26)},{portrait(b, "xMidYMax slice")} center bottom/cover,linear-gradient(180deg,#170a20 0%,#3b1530 34%,#7a2f30 60%,#b3602c 78%,#5a3412 100%)'
css.append('.fd-sable>tf-fx>tf-c>tf-m{background:radial-gradient(40% 16% at 72% 72%,rgba(255,200,110,.42),transparent 70%)}')
facettes = art_facets(["#4d0618", "#5c0920", "#6e0b27", "#3c0412", "#650a23", "#430515", "#7b0e2d"])
FONDS['rubis'] = f'{voile(.22)},linear-gradient(180deg,rgba(255,120,150,.10),rgba(0,0,0,.4)),{facettes} 0 0/100% 34%'
css.append(f'.fd-rubis>tf-fx>tf-a>tf-m{{background:{scint("#fff", 14)} center/cover}}.fd-rubis>tf-fx>tf-b>tf-m{{background:{scint("#ffd0dc", 14)} center/cover}}')
b = "<g fill='none' stroke='#eef3ff' stroke-linecap='round'><path d='M-10 150Q200 270 410 150' stroke-width='1.6' stroke-dasharray='9 6 2 6' opacity='.2'/><path d='M-10 660Q200 780 410 660' stroke-width='1.6' stroke-dasharray='9 6 2 6' opacity='.26'/></g>"
for x, y, c, r, sz in ((56, 96, '♠', -16, 60), (344, 236, '♥', 14, 50), (44, 470, '♣', 8, 54), (350, 560, '♦', -8, 58), (206, 806, '♠', 6, 44)):
    b += f"<text x='{x}' y='{y}' font-size='{sz}' font-family='serif' text-anchor='middle' transform='rotate({r} {x} {y})' fill='none' stroke='#eef3ff' stroke-width='1.1' stroke-dasharray='7 3' opacity='.19'>{c}</text>"
FONDS['ardoise'] = f'{portrait(b)} center/cover,{noise(".10")},radial-gradient(100% 70% at 50% 16%,#3f495b 0%,#222935 55%,#0d1016 100%)'
FONDS['carbone'] = f'radial-gradient(90% 46% at 50% 0%,rgba(130,160,190,.2),transparent 70%),linear-gradient(180deg,rgba(0,0,0,.2),rgba(0,0,0,.55)),{art_carbon()} 0 0/13px 13px'
# marbre noir veiné d'or
or_p = portrait(''.join(f"<g transform='translate({x} {y})'>{veins(2, '#c69a3a', .9, 2.2, .9)}</g>" for x, y in ((0, 0), (-40, 300), (30, 580))))
gris_p = portrait(''.join(f"<g transform='translate({x} {y})'>{veins(4, '#8d87a0', .7, 2.6, .34)}</g>" for x, y in ((0, 40), (-30, 340), (10, 620))))
FONDS['marbre'] = f'{voile(.24)},{or_p} center/cover,{gris_p} center/cover,radial-gradient(100% 70% at 50% 24%,#2b2835 0%,#15131c 60%,#08070c 100%)'
css.append(f'.fd-marbre>tf-fx>tf-a{{{mask(or_p + " center/cover")}}}')
# jungle : feuillage aux quatre coins
b = ''
greens = ['#0c3d1e', '#135127', '#1a632d', '#237736', '#0f361c', '#2c8740']
for base, amin, amax, n in (((-16, -10), 4, 88, 10), ((416, -10), 92, 176, 10), ((-20, 872), -86, -4, 11), ((420, 872), -176, -94, 11)):
    for k in range(n):
        ang = amin + (amax-amin)*k/(n-1) + R.uniform(-7, 7)
        ln = R.uniform(80, 168)
        b += leaf(base[0]+R.uniform(-8, 8), base[1]+R.uniform(-8, 8), ang, ln, ln*R.uniform(.18, .25), R.choice(greens))
FONDS['jungle'] = f'{voile(.18, .1)},{portrait(b, "none")} center/100% 100%,radial-gradient(90% 60% at 50% 44%,#1b4d29 0%,#0b2a15 55%,#03110a 100%)'
FONDS['vagues'] = 'radial-gradient(60% 30% at 78% 4%,rgba(170,235,255,.24),transparent 70%),linear-gradient(180deg,#05405c 0%,#043350 45%,#032742 75%,#021728 100%)'
# trois houles hautes, remplies jusqu'en bas (aucune bande entre elles)
for slot, w, hh, amp, col, op, foam in (('a', 180, 250, 22, '#1391b4', .42, .3), ('b', 240, 180, 18, '#0a6c97', .6, .26), ('c', 150, 115, 12, '#054a74', .9, .45)):
    img = wave(w, hh, amp, 24, col, op, foam)
    css.append(f'.bgx-tf.fd-vagues:not(.sm)>tf-fx>tf-{slot}>tf-m{{bottom:-12px;height:{hh}px;background:{img} 0 0/{w}px {hh}px repeat-x}}')
FONDS['circuit'] = f'{voile(.6, .45)},{base_c} 0 0/170px 170px,radial-gradient(100% 70% at 50% 20%,#0f1a42 0%,#080c20 58%,#03040c 100%)'
css.append(f'.fd-circuit>tf-fx>tf-a,.fd-circuit>tf-fx>tf-b{{{mask(mask_c + " 0 0/170px 170px")}}}')
planete = art_planet()
FONDS['cosmos'] = f'{planete} right bottom 24px/100% auto no-repeat,radial-gradient(80% 44% at 16% 4%,rgba(110,60,210,.5),transparent 70%),linear-gradient(170deg,#100c36,#05051a 60%,#020208)'
css.append('.fd-cosmos>tf-fx>tf-c>tf-m{background:radial-gradient(44% 20% at 88% 80%,rgba(255,140,190,.3),transparent 70%)}')
FONDS['discotf'] = f'{voile(.3)},{art_disco_floor()} 0 0/130px 130px,radial-gradient(100% 70% at 50% 16%,#31135a 0%,#160830 55%,#070214 100%)'
FONDS['fusion'] = f'{voile(.52, .42)},{base_f} 0 0/200px 200px,radial-gradient(100% 44% at 50% 104%,rgba(255,100,10,.6),transparent 72%),linear-gradient(170deg,#230a04,#0b0202 62%)'
css.append(f'.fd-fusion>tf-fx>tf-a,.fd-fusion>tf-fx>tf-b{{{mask(mask_f + " 0 0/200px 200px")}}}')
for i, bg in FONDS.items():
    css.append(f'.bgx-tf.fd-{i}{{background:{bg};--tshine:#fff}}')
css.append('.bgx-tf>tf-fx>tf-r{display:none}')
# sur un écran haut, les reflets qui passent gardent des bords fondus
reflets = ','.join(f'.fd-{i}>tf-fx>tf-{c}>tf-m' for i, c in (('rubis', 'c'), ('carbone', 'a'), ('leopard', 'a'), ('bordeaux', 'a'), ('bordeaux', 'b'), ('royal', 'a'), ('casino', 'b'), ('marbre', 'a')))
css.append(reflets + '{-webkit-mask:linear-gradient(90deg,transparent,#000 42%,#000 58%,transparent);mask:linear-gradient(90deg,transparent,#000 42%,#000 58%,transparent)}')
css.append('.fd-circuit>tf-fx>tf-a,.fd-circuit>tf-fx>tf-b,.fd-fusion>tf-fx>tf-a,.fd-fusion>tf-fx>tf-b{opacity:.6}')
css.append('.bgx-tf>tf-fx{opacity:.82}')
css.append('.bgx-tf.sm>tf-fx>tf-c>tf-m,.bgx-tf.sm>tf-fx>tf-c::after{width:48px;height:48px}')

# ---------- commun ----------
base = [
    ':where(.has-tfx){position:relative;isolation:isolate}',
    'tf-fx{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;margin:0!important;display:block;overflow:hidden;border-radius:inherit;pointer-events:none;z-index:-1!important;transform:translateZ(0)}',
    'tf-fx>*{position:absolute;inset:0;display:block;overflow:hidden}',
    'tf-m{position:absolute;inset:0;display:block}',
    # lumière qui court sur le bord : un anneau fixe, un reflet qui glisse dedans
    'tf-fx>tf-r{padding:0 2px 2px;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;border-radius:inherit}',
    # le texte posé sur le tapis reste lisible sur tous les fonds
    ':is(.dealer-zone,.drap)[class*="tf-"] .zone-head .label,:is(.dealer-zone,.drap)[class*="tf-"] .zone-head .note{color:#f6f2ff;text-shadow:0 1px 2px #000,0 0 8px rgba(0,0,0,.85)}',
    '.dealer-zone.tf-marbre .zone-head .label,.dealer-zone.tf-marbre .zone-head .note{color:#2f2a3a;text-shadow:0 0 6px #fff,0 0 2px #fff}',
    '.table[class*="tf-"] :is(.pk-head .label,.wg-cap,.wg-pile){text-shadow:0 1px 2px #000,0 0 8px rgba(0,0,0,.85)}',
    '.table.tf-marbre :is(.pk-head .label,.wg-cap,.wg-pile),.wt-felt.tf-marbre,.dealer-zone.tf-marbre .fz-head .label{color:#2f2a3a!important;text-shadow:0 0 6px #fff,0 0 2px #fff!important}',
    '.table.tf-marbre .wg-cap b{color:#7a5208}.tf-marbre .pk-lvl{background:#2b2439!important}',
    '.salle:has(.drap.tf-marbre) .annonce{color:#2f2a3a;text-shadow:0 0 6px #fff,0 0 2px #fff}.salle:has(.drap.tf-marbre) .trou{box-shadow:inset 0 0 0 1px rgba(47,42,58,.35)}',
    '.dealer-zone[class*="tf-"]:not(.tf-marbre) .fz-head .label{text-shadow:0 1px 2px #000,0 0 8px rgba(0,0,0,.85)}',
    'tf-r>tf-m{right:auto;width:50%;background:linear-gradient(90deg,transparent,var(--tshine,#fff),transparent);animation:tfx-rim 4.5s linear infinite}',
]
anim('tfx-rim', 'from{transform:translateX(-105%)}to{transform:translateX(210%)}')
tail = ['@media (prefers-reduced-motion:reduce){tf-fx,tf-fx *,tf-fx *::before,tf-fx *::after{animation:none!important}}']
CSS = '\n'.join(base + css + kf + tail)
# un même dessin n'est écrit qu'une fois (variable CSS), même s'il sert au fond et au masque
import re, collections
compte = collections.Counter(re.findall(r'url\("data:[^"]+"\)', CSS))
variables = []
for k, (u, n) in enumerate((u, n) for u, n in compte.items() if n > 1):
    CSS = CSS.replace(u, f'var(--u{k})')
    variables.append(f'--u{k}:{u}')
CSS = ':root{' + ';'.join(variables) + '}\n' + CSS

JS = """/* Tapis animés de BLACKOUT, partagés par les 4 jeux. Fichier généré. */
(function(){
if(window.TAPISFX)return;window.TAPISFX=1;
var st=document.createElement('style');st.id='tapis-css';st.textContent=__CSS__;
(document.head||document.documentElement).appendChild(st);
var HOSTS='.dealer-zone,.table,.wt-felt,.ch-felt,.vfelt,.drap,.fz-velours,.bgx-tf';
var TPL='<tf-a><tf-m></tf-m></tf-a><tf-b><tf-m></tf-m></tf-b><tf-c><tf-m></tf-m></tf-c><tf-r><tf-m></tf-m></tf-r>';
/* toutes les animations de tapis partent de la même horloge : un écran redessiné reprend exactement où il en était */
function sync(){try{document.getAnimations().forEach(function(a){if(a.animationName&&/^(tfx|cfx)-/.test(a.animationName)&&a.startTime!==0)a.startTime=0})}catch(e){}}
function deco(e){
  if(!/(^| )(tf-[a-z]+|fd-[a-z]+|fz-velours)( |$)/.test(e.getAttribute('class')||'')||e.style.visibility==='hidden')return 0;
  for(var c=e.lastElementChild;c;c=c.previousElementSibling)if(c.tagName==='TF-FX')return 0;
  var f=document.createElement('tf-fx');f.setAttribute('aria-hidden','true');f.innerHTML=TPL;e.classList.add('has-tfx');e.appendChild(f);return 1}
function scan(m){var n=0;document.querySelectorAll(HOSTS).forEach(function(e){n+=deco(e)});
  if(!n&&m&&m.some)n=m.some(function(r){return Array.prototype.some.call(r.addedNodes,function(x){return x.nodeType===1&&(x.classList.contains('card')||x.querySelector('.card'))})});
  if(n)sync()}
new MutationObserver(scan).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['class']});
document.addEventListener('animationstart',function(ev){if(/^(tfx|cfx)-/.test(ev.animationName))sync()},true);
scan();
})();
"""
open(os.path.join(HERE, '..', 'tapis-fx.js'), 'w', encoding='utf-8').write(JS.replace('__CSS__', json.dumps(CSS, ensure_ascii=False)))
print('tapis-fx.js', os.path.getsize(os.path.join(HERE, '..', 'tapis-fx.js'))//1024, 'Ko ·', len(IDS), 'tapis')
