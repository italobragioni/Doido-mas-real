"""Artes do vídeo 2026-12-09 18:00 — comida. Rode: python3 gerar_arte.py"""
import math, os, importlib.util
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location("bib", os.path.join(ROOT, "art_lib", "biblioteca.py"))
bib = importlib.util.module_from_spec(spec); spec.loader.exec_module(bib)
STROKE, face = bib.STROKE, bib.face
S6 = 'stroke="#2a1630" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'

EXTRA = """<defs>
 <linearGradient id="banana" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff27a"/><stop offset="1" stop-color="#f2c21c"/></linearGradient>
 <linearGradient id="honey" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcf4a"/><stop offset="1" stop-color="#e08a10"/></linearGradient>
 <linearGradient id="clay" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e0915a"/><stop offset="1" stop-color="#a85a2a"/></linearGradient>
 <linearGradient id="pine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd84a"/><stop offset="1" stop-color="#e89a1c"/></linearGradient>
 <linearGradient id="leaf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8be05a"/><stop offset="1" stop-color="#2f9a3a"/></linearGradient>
 <linearGradient id="ketchup" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5a4a"/><stop offset="1" stop-color="#c41c26"/></linearGradient>
 <linearGradient id="purple" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b56be0"/><stop offset="1" stop-color="#6a2a9a"/></linearGradient>
 <linearGradient id="orange" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffab4a"/><stop offset="1" stop-color="#ea6a12"/></linearGradient>
 <linearGradient id="yellowc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe86a"/><stop offset="1" stop-color="#e6b81c"/></linearGradient>
 <linearGradient id="apple" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6b6b"/><stop offset="1" stop-color="#c41c3a"/></linearGradient>
 <linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6ad3ff"/><stop offset="1" stop-color="#1c6ad1"/></linearGradient>
 <linearGradient id="peanut" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2d29a"/><stop offset="1" stop-color="#c9955a"/></linearGradient>
 <linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a36"/><stop offset="1" stop-color="#5a3620"/></linearGradient>
 <linearGradient id="chili" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff4a3a"/><stop offset="1" stop-color="#b8101e"/></linearGradient>
 <linearGradient id="flame" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff4a1c"/><stop offset="1" stop-color="#ffd23f"/></linearGradient>
 <linearGradient id="glass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9f3ff"/><stop offset="1" stop-color="#9ad0ea"/></linearGradient>
 <linearGradient id="bean" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c0603a"/><stop offset="1" stop-color="#7a2a1a"/></linearGradient>
 <linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd27a"/><stop offset="1" stop-color="#e39a3b"/></linearGradient>
</defs>"""

def svg(body, w=900, h=900):
    return bib.svg(EXTRA + body, w, h)

def banana_body(mood="shock", s=1.0):
    b = f'<path d="M180,300 C150,560 330,780 620,740 C720,725 760,690 740,660 C520,690 340,560 320,300 C315,250 190,240 180,300 Z" fill="url(#banana)" {STROKE}/>'
    b += f'<path d="M190,300 L170,230 L235,215 L250,280" fill="#8a6a2a" {STROKE}/>'
    b += f'<path d="M740,660 L790,650 L780,690 Z" fill="#5a3a1a" {S6}/>'
    b += '<path d="M250,360 C260,520 360,640 520,690" fill="none" stroke="#fff" stroke-width="14" opacity=".5" stroke-linecap="round"/>'
    b += face(400, 560, 0.75*s, mood)
    return b

def radiation(cx, cy, r):
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffd23f" {STROKE}/>'
    for k in range(3):
        a0 = math.radians(-90 + k*120 - 30); a1 = math.radians(-90 + k*120 + 30)
        ri, ro = r*0.25, r*0.85
        b += (f'<path d="M{cx+ri*math.cos(a0):.1f},{cy+ri*math.sin(a0):.1f} L{cx+ro*math.cos(a0):.1f},{cy+ro*math.sin(a0):.1f} '
              f'A{ro},{ro} 0 0 1 {cx+ro*math.cos(a1):.1f},{cy+ro*math.sin(a1):.1f} L{cx+ri*math.cos(a1):.1f},{cy+ri*math.sin(a1):.1f} Z" fill="#2a1630"/>')
    b += f'<circle cx="{cx}" cy="{cy}" r="{r*0.16}" fill="#2a1630"/>'
    return b

def banana_rad():
    b = banana_body("shock")
    b += radiation(680, 380, 110)
    return svg(b)

def banana_happy():
    b = banana_body("happy")
    b += f'<g transform="translate(640,170)"><circle r="95" fill="#7ad7ff" {STROKE}/><text y="34" font-family="Montserrat" font-weight="900" font-size="100" text-anchor="middle" fill="#fff">K</text></g>'
    return svg(b)

def honey():
    b = f'<rect x="60" y="720" width="780" height="140" rx="30" fill="url(#sand)" {STROKE}/>'
    b += f'<path d="M260,250 L640,250 C700,330 740,450 720,600 C700,730 600,780 450,780 C300,780 200,730 180,600 C160,450 200,330 260,250 Z" fill="url(#clay)" {STROKE}/>'
    b += f'<rect x="240" y="180" width="420" height="90" rx="30" fill="#c06a32" {STROKE}/>'
    b += f'<path d="M300,250 C300,330 340,350 340,300 C340,360 380,380 390,300 C400,340 440,350 440,260" fill="url(#honey)" {S6}/>'
    for k in range(3):
        b += f'<path d="M{230+k*0},{430+k*70} L{670},{430+k*70}" stroke="#7a3a14" stroke-width="8" opacity=".35"/>'
    b += '<text x="450" y="455" font-family="Montserrat" font-weight="900" font-size="54" text-anchor="middle" fill="#ffe7a0">MEL</text>'
    b += face(450, 560, 0.85, "happy")
    b += f'<path d="M640,120 C640,60 700,40 720,90 C740,40 800,60 800,120 C800,170 720,210 720,210 C720,210 640,170 640,120 Z" fill="url(#honey)" {S6}/>'
    return svg(b)

def pineapple():
    b = ""
    for k, ang in enumerate([-50, -25, 0, 25, 50]):
        b += f'<g transform="translate(450,300) rotate({ang})"><path d="M0,0 C-40,-120 -20,-200 0,-260 C20,-200 40,-120 0,0 Z" fill="url(#leaf)" {STROKE}/></g>'
    b += f'<ellipse cx="450" cy="560" rx="240" ry="300" fill="url(#pine)" {STROKE}/>'
    b += '<clipPath id="pc"><ellipse cx="450" cy="560" rx="240" ry="300"/></clipPath><g clip-path="url(#pc)">'
    for k in range(-8, 9):
        b += f'<line x1="{450+k*70-300}" y1="200" x2="{450+k*70+300}" y2="920" stroke="#c97a10" stroke-width="8" opacity=".55"/>'
        b += f'<line x1="{450+k*70+300}" y1="200" x2="{450+k*70-300}" y2="920" stroke="#c97a10" stroke-width="8" opacity=".55"/>'
    b += '</g>'
    # boca com dentes comendo
    b += face(450, 520, 0.95, "bored")
    b += f'<path d="M330,640 Q450,760 570,640 Z" fill="#7a1f3d" {STROKE}/>'
    for k in range(5):
        x = 360 + k*45
        b += f'<path d="M{x},642 L{x+22},642 L{x+11},672 Z" fill="#fff" stroke="#2a1630" stroke-width="4"/>'
    b += '<path d="M340,470 L410,490 M560,470 L490,490" stroke="#2a1630" stroke-width="12" stroke-linecap="round"/>'
    return svg(b)

def tongue():
    b = f'<path d="M200,300 C200,160 700,160 700,300 L700,500 C700,780 200,780 200,500 Z" fill="#ff7a9a" {STROKE}/>'
    b += '<path d="M450,260 L450,620" stroke="#d1456a" stroke-width="12" stroke-linecap="round"/>'
    for (x, y) in [(300, 380), (600, 360), (330, 540), (570, 560), (450, 680)]:
        b += f'<path d="M{x-28},{y-28} L{x+28},{y+28} M{x+28},{y-28} L{x-28},{y+28}" stroke="#ffd23f" stroke-width="14" stroke-linecap="round"/>'
    b += face(450, 420, 0.7, "shock")
    return svg(b)

def ketchup():
    b = f'<rect x="380" y="90" width="140" height="120" rx="20" fill="#fff" {STROKE}/>'
    b += f'<path d="M330,200 L570,200 C640,260 650,320 650,420 L650,760 C650,810 610,840 560,840 L340,840 C290,840 250,810 250,760 L250,420 C250,320 260,260 330,200 Z" fill="url(#ketchup)" {STROKE}/>'
    b += f'<rect x="270" y="430" width="360" height="200" rx="20" fill="#fff6e0" {STROKE}/>'
    b += '<rect x="420" y="470" width="60" height="120" fill="#2fb85a"/><rect x="390" y="500" width="120" height="60" fill="#2fb85a"/>'
    b += face(450, 720, 0.6, "happy")
    b += '<path d="M290,280 C290,250 310,230 330,225" stroke="#fff" stroke-width="12" fill="none" opacity=".5" stroke-linecap="round"/>'
    return svg(b)

def pills():
    b = ""
    for (x, y, a) in [(250, 300, -30), (620, 260, 20), (450, 560, -10), (230, 650, 35), (680, 640, -40)]:
        b += f'<g transform="translate({x},{y}) rotate({a})"><rect x="-120" y="-55" width="240" height="110" rx="55" fill="#fff" {STROKE}/><path d="M0,-55 L65,-55 A55,55 0 0 1 65,55 L0,55 Z" fill="url(#ketchup)" {STROKE}/></g>'
    b += face(450, 560, 0.4, "happy")
    return svg(b)

def carrot(cx, top, grad, mood, s=1.0, ang=0):
    b = f'<g transform="translate({cx},{top}) rotate({ang}) scale({s})">'
    for a in [-30, 0, 30]:
        b += f'<g transform="rotate({a})"><path d="M0,0 C-30,-90 -10,-150 0,-180 C10,-150 30,-90 0,0 Z" fill="url(#leaf)" {STROKE}/></g>'
    b += f'<path d="M-110,10 C-110,-20 110,-20 110,10 C100,200 40,420 0,520 C-40,420 -100,200 -110,10 Z" fill="url(#{grad})" {STROKE}/>'
    for y in [140, 260, 360]:
        b += f'<path d="M-60,{y} L-20,{y}" stroke="#2a1630" stroke-width="8" stroke-linecap="round" opacity=".45"/>'
    b += face(0, 100, 0.55, mood)
    b += '</g>'
    return b

def carrots():
    b = carrot(260, 260, "purple", "happy", 0.95, -12) + carrot(640, 260, "yellowc", "happy", 0.95, 12)
    return svg(b)

def carrot_orange():
    b = '<g>'
    # moinho/bandeira holandesa simples
    b += f'<rect x="120" y="120" width="240" height="160" rx="10" fill="#fff" {STROKE}/>'
    b += '<rect x="125" y="125" width="230" height="50" fill="#ae1c28"/><rect x="125" y="225" width="230" height="50" fill="#21468b"/>'
    b += f'<rect x="120" y="120" width="240" height="160" rx="10" fill="none" {STROKE}/>'
    b += f'<line x1="120" y1="120" x2="120" y2="840" {STROKE}/>'
    b += '</g>'
    b += carrot(560, 260, "orange", "shock", 1.1, 8)
    return svg(b)

def apple_float():
    b = f'<rect x="60" y="60" width="780" height="780" rx="120" fill="#e9f7ff" {STROKE}/>'
    b += '<clipPath id="wc"><rect x="60" y="60" width="780" height="780" rx="120"/></clipPath>'
    b += '<g clip-path="url(#wc)"><path d="M0,470 Q225,430 450,470 T900,470 L900,900 L0,900 Z" fill="url(#water)"/></g>'
    b += f'<path d="M450,290 C330,200 200,280 220,430 C240,600 360,660 450,620 C540,660 660,600 680,430 C700,280 570,200 450,290 Z" fill="url(#apple)" {STROKE}/>'
    b += f'<path d="M450,290 C450,240 470,200 500,180" fill="none" {STROKE}/>'
    b += f'<path d="M480,230 C540,170 620,190 630,220 C570,260 510,250 480,230 Z" fill="url(#leaf)" {S6}/>'
    b += '<path d="M290,340 C270,380 270,420 280,450" stroke="#fff" stroke-width="14" fill="none" opacity=".55" stroke-linecap="round"/>'
    b += face(450, 410, 0.7, "happy")
    b += '<g clip-path="url(#wc)"><path d="M0,470 Q225,430 450,470 T900,470" fill="none" stroke="#fff" stroke-width="12" opacity=".8"/></g>'
    b += f'<rect x="60" y="60" width="780" height="780" rx="120" fill="none" {STROKE}/>'
    for (x, y, r) in [(200, 650, 22), (700, 700, 16), (560, 760, 26)]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".7" stroke="#2a1630" stroke-width="5"/>'
    return svg(b)

def peanut():
    b = f'<rect x="60" y="520" width="780" height="320" rx="40" fill="url(#soil)" {STROKE}/>'
    b += f'<path d="M450,520 C450,420 420,300 450,200" fill="none" stroke="#2f9a3a" stroke-width="18" stroke-linecap="round"/>'
    for (x, y, a) in [(400, 260, -40), (500, 320, 40), (410, 400, -30)]:
        b += f'<g transform="translate({x},{y}) rotate({a})"><ellipse rx="70" ry="34" fill="url(#leaf)" {S6}/></g>'
    b += f'<path d="M450,520 C450,560 420,590 400,600" fill="none" stroke="#c9955a" stroke-width="10"/>'
    b += f'<path d="M260,640 C260,560 360,560 400,600 C430,630 470,630 500,600 C540,560 640,560 640,640 C640,720 540,720 500,690 C470,665 430,665 400,690 C360,720 260,720 260,640 Z" fill="url(#peanut)" {STROKE}/>'
    for (x, y) in [(310, 630), (340, 670), (560, 625), (590, 665)]:
        b += f'<circle cx="{x}" cy="{y}" r="7" fill="#a87a4a"/>'
    b += face(450, 630, 0.45, "happy")
    return svg(b)

def beans():
    b = ""
    for (x, y, a) in [(280, 380, -20), (620, 360, 25), (450, 580, 0)]:
        b += f'<g transform="translate({x},{y}) rotate({a})"><path d="M-150,-30 C-150,-120 150,-120 150,-30 C150,60 60,80 0,40 C-60,80 -150,60 -150,-30 Z" fill="url(#bean)" {STROKE}/><path d="M-90,-70 C-50,-90 0,-90 30,-80" stroke="#fff" stroke-width="10" opacity=".5" fill="none" stroke-linecap="round"/></g>'
    b += face(450, 570, 0.5, "happy")
    return svg(b)

def chili():
    b = ""
    for (x, h) in [(220, 160), (450, 220), (680, 160)]:
        b += f'<path d="M{x},{860} C{x-90},{860-h*0.6} {x-30},{860-h} {x},{860-h*1.4} C{x+40},{860-h} {x+90},{860-h*0.6} {x},{860} Z" fill="url(#flame)" {S6} opacity=".9"/>'
    b += f'<path d="M260,300 C200,420 260,620 470,720 C620,790 720,760 700,720 C560,680 420,560 400,330 C395,260 290,240 260,300 Z" fill="url(#chili)" {STROKE}/>'
    b += f'<path d="M260,300 C240,260 270,220 330,230 C350,200 330,160 300,140" fill="none" stroke="#2f9a3a" stroke-width="26" stroke-linecap="round"/>'
    b += f'<path d="M260,300 C240,260 270,220 330,230 C350,200 330,160 300,140" fill="none" stroke="#2a1630" stroke-width="6" stroke-linecap="round" opacity=".5"/>'
    b += '<path d="M300,360 C300,470 360,560 450,620" fill="none" stroke="#fff" stroke-width="14" opacity=".5" stroke-linecap="round"/>'
    b += face(430, 500, 0.7, "shock")
    return svg(b)

def thermo():
    b = f'<rect x="380" y="120" width="140" height="520" rx="70" fill="#fff" {STROKE}/>'
    b += '<rect x="420" y="260" width="60" height="420" rx="30" fill="url(#chili)"/>'
    b += f'<circle cx="450" cy="700" r="120" fill="url(#chili)" {STROKE}/>'
    for k in range(6):
        y = 200 + k*70
        b += f'<line x1="520" y1="{y}" x2="570" y2="{y}" stroke="#2a1630" stroke-width="8" stroke-linecap="round"/>'
    b += face(450, 700, 0.5, "shock")
    for (x, y) in [(250, 250), (680, 330), (230, 480)]:
        b += f'<path d="M{x},{y+60} C{x-30},{y+20} {x+20},{y} {x},{y-60}" fill="none" stroke="#ff7a3a" stroke-width="14" stroke-linecap="round"/>'
    return svg(b)

def plate():
    b = f'<ellipse cx="450" cy="560" rx="380" ry="260" fill="#fff" {STROKE}/>'
    b += f'<ellipse cx="450" cy="560" rx="270" ry="175" fill="#eef3f8" stroke="#2a1630" stroke-width="7"/>'
    b += '<g transform="translate(70,-60) scale(.85)">' + banana_body("shock", 1.0) + '</g>'
    b += radiation(720, 210, 100)
    return svg(b)

# sprites
def atom():
    s = '<g fill="none" stroke="#2a1630" stroke-width="6">'
    for a in (0, 60, 120):
        s += f'<ellipse cx="60" cy="60" rx="48" ry="18" transform="rotate({a} 60 60)"/>'
    s += '</g><circle cx="60" cy="60" r="12" fill="#9dff6a" stroke="#2a1630" stroke-width="5"/>'
    return svg(s, 120, 120)

def drop():
    return svg(f'<path d="M60,12 C60,12 22,60 22,80 C22,102 40,112 60,112 C80,112 98,102 98,80 C98,60 60,12 60,12 Z" fill="url(#honey)" {S6}/><circle cx="46" cy="78" r="8" fill="#fff" opacity=".7"/>', 120, 120)

def bubble():
    return svg('<circle cx="60" cy="60" r="48" fill="#fff" fill-opacity=".7" stroke="#2a1630" stroke-width="6"/><circle cx="44" cy="44" r="10" fill="#fff"/>', 120, 120)

def fire():
    return svg(f'<path d="M60,10 C80,40 100,55 100,80 C100,104 82,115 60,115 C38,115 20,104 20,80 C20,62 34,52 40,36 C46,50 52,54 56,48 C60,36 56,22 60,10 Z" fill="url(#flame)" {S6}/>', 120, 120)

def pill():
    return svg(f'<g transform="rotate(-30 60 60)"><rect x="15" y="38" width="90" height="44" rx="22" fill="#fff" {S6}/><path d="M60,38 L83,38 A22,22 0 0 1 83,82 L60,82 Z" fill="url(#ketchup)" {S6}/></g>', 120, 120)

def mini_carrot():
    return svg(f'<path d="M35,30 L85,30 C80,70 66,100 60,112 C54,100 40,70 35,30 Z" fill="url(#orange)" {S6}/><path d="M60,30 L50,6 M60,30 L70,6 M60,30 L60,4" stroke="#2f9a3a" stroke-width="8" stroke-linecap="round"/>', 120, 120)

def sparkle():
    return svg(f'<path d="M60,8 L72,48 L112,60 L72,72 L60,112 L48,72 L8,60 L48,48 Z" fill="#fff36a" {S6}/>', 120, 120)

ART = {"banana_rad": banana_rad(), "banana_happy": banana_happy(), "honey": honey(), "pineapple": pineapple(),
       "tongue": tongue(), "ketchup": ketchup(), "pills": pills(), "carrots": carrots(), "carrot_orange": carrot_orange(),
       "apple_float": apple_float(), "peanut": peanut(), "beans": beans(), "chili": chili(), "thermo": thermo(),
       "plate": plate(), "atom": atom(), "drop": drop(), "bubble": bubble(), "fire": fire(), "pill": pill(),
       "mini_carrot": mini_carrot(), "sparkle": sparkle()}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art")
    os.makedirs(out, exist_ok=True)
    for n, s in ART.items():
        open(os.path.join(out, n + ".svg"), "w").write(s)
    print("ok", len(ART))
