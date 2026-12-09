"""Artes do vídeo 2026-12-09 12:00 — história. Rode: python3 gerar_arte.py"""
import math, os, importlib.util
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location("bib", os.path.join(ROOT, "art_lib", "biblioteca.py"))
bib = importlib.util.module_from_spec(spec); spec.loader.exec_module(bib)
STROKE, face = bib.STROKE, bib.face
S6 = 'stroke="#2a1630" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'

EXTRA = """<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1450"/><stop offset="1" stop-color="#5a2a8a"/></linearGradient>
 <linearGradient id="dayc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd6ff"/><stop offset="1" stop-color="#d9f3ff"/></linearGradient>
 <linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd27a"/><stop offset="1" stop-color="#e39a3b"/></linearGradient>
 <linearGradient id="pyr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe09a"/><stop offset="1" stop-color="#d08a35"/></linearGradient>
 <radialGradient id="moon" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c9c6dc"/></radialGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff07a"/><stop offset="1" stop-color="#e0a51c"/></linearGradient>
 <linearGradient id="stone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efe3c8"/><stop offset="1" stop-color="#c9b48a"/></linearGradient>
 <linearGradient id="aztec" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9be08a"/><stop offset="1" stop-color="#3f9a5a"/></linearGradient>
 <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9774a"/><stop offset="1" stop-color="#7a4426"/></linearGradient>
 <linearGradient id="tub" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c98a4b"/><stop offset="1" stop-color="#8a5326"/></linearGradient>
 <linearGradient id="pee" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff36a"/><stop offset="1" stop-color="#e8c21c"/></linearGradient>
 <linearGradient id="emu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a7a6a"/><stop offset="1" stop-color="#4e4036"/></linearGradient>
 <linearGradient id="army" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fae5a"/><stop offset="1" stop-color="#557a2e"/></linearGradient>
 <linearGradient id="navy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f6fe0"/><stop offset="1" stop-color="#1c3a9a"/></linearGradient>
 <linearGradient id="beige" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4efe2"/><stop offset="1" stop-color="#cfc6b0"/></linearGradient>
 <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8743c"/><stop offset="1" stop-color="#7a4520"/></linearGradient>
 <linearGradient id="clock" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff6b6b"/><stop offset="1" stop-color="#d12e3e"/></linearGradient>
</defs>"""

def svg(body, w=900, h=900):
    return bib.svg(EXTRA + body, w, h)

def frame(inner, bg, rx=120):
    b = '<clipPath id="fr"><rect x="60" y="60" width="780" height="780" rx="%d"/></clipPath>' % rx
    b += f'<g clip-path="url(#fr)"><rect x="60" y="60" width="780" height="780" fill="{bg}"/>{inner}</g>'
    b += f'<rect x="60" y="60" width="780" height="780" rx="{rx}" fill="none" {STROKE}/>'
    return b

def stars(pts):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".85"/>' for x, y, r in pts)

def pyramid(cx, base_y, w, h, mood="shock", s=0.8):
    b = f'<path d="M{cx-w/2},{base_y} L{cx},{base_y-h} L{cx+w/2},{base_y} Z" fill="url(#pyr)" {STROKE}/>'
    b += f'<path d="M{cx},{base_y-h} L{cx+w/2},{base_y} L{cx+w*0.12},{base_y} Z" fill="#b8702a" opacity=".45"/>'
    for k in range(1, 5):
        y = base_y - h * k / 5
        half = w / 2 * (1 - k / 5)
        b += f'<line x1="{cx-half+8}" y1="{y}" x2="{cx+half-8}" y2="{y}" stroke="#a8682a" stroke-width="6" opacity=".6"/>'
    b += face(cx, base_y - h * 0.32, s, mood)
    return b

def pyramid_moon():
    i = stars([(150, 160, 5), (260, 260, 4), (700, 330, 5), (520, 140, 3), (380, 220, 4), (780, 470, 3)])
    i += f'<circle cx="650" cy="210" r="110" fill="url(#moon)" {STROKE}/>'
    for x, y, r in [(610, 180, 18), (690, 250, 24), (680, 160, 12)]:
        i += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b4b0c8"/>'
    i += f'<line x1="640" y1="100" x2="640" y2="20" {S6}/><path d="M640,22 L700,36 L640,52 Z" fill="#ff4b5c" {S6}/>'
    i += f'<rect x="60" y="700" width="780" height="160" fill="url(#sand)" {STROKE}/>'
    i += pyramid(380, 720, 560, 430, "shock", 0.8)
    return svg(frame(i, "url(#sky)"))

def crown(cx, cy, s=1.0):
    # nemes (cocar egípcio) estilizado com carinha
    b = f'<g transform="translate({cx},{cy}) scale({s})">'
    b += f'<path d="M-190,-40 C-190,-200 190,-200 190,-40 L230,220 L120,220 L110,60 L-110,60 L-120,220 L-230,220 Z" fill="url(#navy)" {STROKE}/>'
    for k in range(5):
        y = -10 + k * 45
        b += f'<path d="M-{200+k*6},{y} L-{120},{y}" stroke="#ffd23f" stroke-width="14" stroke-linecap="round"/>'
        b += f'<path d="M{200+k*6},{y} L{120},{y}" stroke="#ffd23f" stroke-width="14" stroke-linecap="round"/>'
    b += f'<ellipse cx="0" cy="30" rx="125" ry="150" fill="url(#skin)" {STROKE}/>'
    b += f'<path d="M-150,-70 C-90,-140 90,-140 150,-70" fill="none" stroke="url(#gold)" stroke-width="34"/>'
    b += f'<path d="M-150,-70 C-90,-140 90,-140 150,-70" fill="none" stroke="#2a1630" stroke-width="6" opacity=".6"/>'
    b += f'<path d="M0,-170 C-30,-140 -20,-110 0,-100 C20,-110 30,-140 0,-170 Z" fill="url(#gold)" {S6}/>'
    b += face(0, 20, 0.75, "happy")
    # delineado
    b += f'<path d="M-85,0 L-115,-12 M85,0 L115,-12" stroke="#2a1630" stroke-width="8" stroke-linecap="round"/>'
    b += '</g>'
    return b

def timeline():
    i = f'<rect x="60" y="560" width="780" height="300" fill="url(#sand)"/>'
    i += stars([(120, 140, 4), (300, 120, 3), (760, 150, 4), (560, 110, 3)])
    i += f'<line x1="110" y1="640" x2="790" y2="640" stroke="#fff" stroke-width="16" stroke-linecap="round"/>'
    i += f'<line x1="110" y1="640" x2="790" y2="640" stroke="#2a1630" stroke-width="5" stroke-dasharray="2 30" stroke-linecap="round"/>'
    # pirâmide (esq), Cleópatra (meio), Lua (dir)
    i += pyramid(190, 600, 200, 160, "bored", 0.35)
    i += f'<circle cx="720" cy="520" r="70" fill="url(#moon)" {STROKE}/><circle cx="700" cy="505" r="12" fill="#b4b0c8"/><circle cx="740" cy="545" r="16" fill="#b4b0c8"/>'
    i += crown(560, 330, 0.62)
    for x in (190, 560, 720):
        i += f'<circle cx="{x}" cy="640" r="20" fill="#ffd23f" {S6}/>'
    for x, t in ((190, "2560 a.C."), (560, "30 a.C."), (720, "1969")):
        i += f'<text x="{x}" y="730" font-family="Montserrat" font-weight="900" font-size="40" text-anchor="middle" fill="#2a1630">{t}</text>'
    return svg(frame(i, "url(#sky)"))

def stopwatch():
    b = f'<rect x="405" y="70" width="90" height="70" rx="14" fill="url(#gold)" {STROKE}/>'
    b += f'<rect x="680" y="170" width="70" height="50" rx="12" transform="rotate(40 715 195)" fill="url(#gold)" {STROKE}/>'
    b += f'<circle cx="450" cy="500" r="350" fill="url(#clock)" {STROKE}/>'
    b += f'<circle cx="450" cy="500" r="285" fill="#fff" {STROKE}/>'
    # fatia de 38 min
    a = math.radians(-90 + 38 * 6)
    b += f'<path d="M450,500 L450,225 A275,275 0 1 1 {450+275*math.cos(a):.1f},{500+275*math.sin(a):.1f} Z" fill="#ffd23f" opacity=".75"/>'
    for k in range(12):
        t = math.radians(k * 30)
        b += f'<line x1="{450+240*math.sin(t):.1f}" y1="{500-240*math.cos(t):.1f}" x2="{450+270*math.sin(t):.1f}" y2="{500-270*math.cos(t):.1f}" stroke="#2a1630" stroke-width="10" stroke-linecap="round"/>'
    b += f'<line x1="450" y1="500" x2="{450+200*math.cos(a):.1f}" y2="{500+200*math.sin(a):.1f}" stroke="#2a1630" stroke-width="16" stroke-linecap="round"/>'
    b += face(450, 340, 0.7, "shock")
    b += '<circle cx="450" cy="500" r="16" fill="#2a1630"/>'
    return svg(b)

def oxford():
    i = f'<rect x="60" y="720" width="780" height="140" fill="#6fc36a"/>'
    i += f'<rect x="200" y="380" width="500" height="360" fill="url(#stone)" {STROKE}/>'
    # torres góticas
    for x in (150, 690):
        i += f'<rect x="{x}" y="300" width="80" height="440" fill="url(#stone)" {STROKE}/>'
        i += f'<path d="M{x-10},300 L{x+40},150 L{x+90},300 Z" fill="#7a5ab8" {STROKE}/>'
    i += f'<path d="M190,380 L450,220 L710,380 Z" fill="#7a5ab8" {STROKE}/>'
    for x in (260, 580):
        i += f'<path d="M{x},560 L{x},480 Q{x+30},440 {x+60},480 L{x+60},560 Z" fill="#5fb6ff" {S6}/>'
    i += f'<path d="M400,740 L400,640 Q450,590 500,640 L500,740 Z" fill="url(#wood)" {S6}/>'
    i += face(450, 480, 0.7, "happy")
    # capelo
    i += f'<path d="M330,250 L450,205 L570,250 L450,295 Z" fill="#2a1630"/>'
    i += f'<path d="M560,252 L590,330" stroke="#ffd23f" stroke-width="8"/><circle cx="592" cy="338" r="12" fill="#ffd23f"/>'
    return svg(frame(i, "url(#dayc)"))

def aztec():
    i = f'<rect x="60" y="740" width="780" height="120" fill="#6fc36a"/>'
    for k in range(5):
        w = 640 - k * 110; y = 740 - (k + 1) * 80
        i += f'<rect x="{450-w/2}" y="{y}" width="{w}" height="80" fill="url(#aztec)" {STROKE}/>'
    i += f'<rect x="380" y="280" width="140" height="60" fill="#e0533b" {STROKE}/>'
    i += f'<rect x="420" y="340" width="60" height="400" fill="#c9b48a" {S6}/>'
    for k in range(8):
        i += f'<line x1="420" y1="{360+k*48}" x2="480" y2="{360+k*48}" stroke="#2a1630" stroke-width="6"/>'
    i += face(260, 600, 0.55, "shock")
    i += f'<circle cx="720" cy="190" r="70" fill="#ffd23f" {STROKE}/>'
    return svg(frame(i, "url(#dayc)"))

def mammoth():
    b = ""
    for x in (250, 360, 560, 670):
        b += f'<rect x="{x-45}" y="560" width="95" height="240" rx="30" fill="url(#fur)" {STROKE}/>'
    b += f'<ellipse cx="470" cy="470" rx="330" ry="230" fill="url(#fur)" {STROKE}/>'
    b += f'<path d="M180,380 C150,250 280,170 360,220" fill="none" stroke="#5a3018" stroke-width="18" stroke-linecap="round"/>'
    # cabeça
    b += f'<circle cx="230" cy="380" r="170" fill="url(#fur)" {STROKE}/>'
    b += f'<path d="M150,250 C190,190 260,190 290,230" fill="none" stroke="#5a3018" stroke-width="16" stroke-linecap="round"/>'
    # tromba
    b += f'<path d="M140,470 C80,560 90,700 170,760 C200,780 220,750 200,730 C150,680 160,590 220,520 Z" fill="url(#fur)" {STROKE}/>'
    # presas
    b += f'<path d="M250,500 C300,640 420,660 470,580 C430,610 330,600 290,480 Z" fill="url(#bone)" {STROKE}/>'
    b += f'<path d="M170,500 C150,630 50,660 30,600 C80,620 130,580 140,480 Z" fill="url(#bone)" {STROKE}/>'
    b += face(230, 360, 0.6, "happy")
    # tufos de pelo
    for x in range(330, 760, 70):
        b += f'<path d="M{x},640 l15,40 l15,-40" fill="none" stroke="#5a3018" stroke-width="10" stroke-linecap="round"/>'
    return svg(b)

def laundry():
    b = f'<ellipse cx="450" cy="470" rx="330" ry="70" fill="url(#pee)" {STROKE}/>'
    for k in range(3):
        b += f'<circle cx="{330+k*120}" cy="{430-k*10}" r="{26-k*4}" fill="#fff" opacity=".85" {S6}/>'
    # toga dentro
    b += f'<path d="M300,480 C320,380 420,360 460,440 C500,370 600,390 610,480 Z" fill="#fff" {STROKE}/>'
    b += f'<path d="M120,470 L170,820 L730,820 L780,470" fill="url(#tub)" {STROKE}/>'
    for y in (570, 700):
        b += f'<path d="M{130+ (y-470)*0.14},{y} L{770-(y-470)*0.14},{y}" stroke="#5a3018" stroke-width="16"/>'
    b += face(450, 650, 0.85, "shock")
    return svg(b)

def emu():
    b = ""
    # pernas
    b += f'<path d="M380,600 L340,820 L290,840 M340,820 L380,850" fill="none" stroke="#2a1630" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<path d="M500,600 L540,820 L490,845 M540,820 L590,845" fill="none" stroke="#2a1630" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<path d="M380,600 L340,820 M500,600 L540,820" fill="none" stroke="#c9a77a" stroke-width="16" stroke-linecap="round"/>'
    # corpo
    b += f'<path d="M200,480 C180,330 360,290 520,330 C700,370 760,520 680,620 C600,700 300,700 230,610 Z" fill="url(#emu)" {STROKE}/>'
    for x, y in [(330, 420), (450, 400), (560, 440), (380, 540), (520, 560), (640, 520)]:
        b += f'<path d="M{x},{y} q20,30 0,60" fill="none" stroke="#2f241c" stroke-width="9" stroke-linecap="round"/>'
    # pescoço + cabeça
    b += f'<path d="M560,360 C560,250 600,180 620,160 L690,170 C670,230 650,300 640,380 Z" fill="#6aa0d8" {STROKE}/>'
    b += f'<ellipse cx="660" cy="150" rx="90" ry="70" fill="#6aa0d8" {STROKE}/>'
    b += f'<path d="M740,150 L820,170 L740,185 Z" fill="#3a3030" {S6}/>'
    # capacete
    b += f'<path d="M570,120 C580,40 750,40 755,120 Z" fill="url(#army)" {STROKE}/>'
    b += f'<rect x="555" y="110" width="215" height="22" rx="10" fill="#557a2e" {S6}/>'
    b += face(655, 160, 0.42, "happy")
    return svg(b)

def napoleon():
    b = ""
    # régua
    b += f'<rect x="680" y="70" width="140" height="790" rx="16" fill="#ffd23f" {STROKE}/>'
    for k in range(15):
        y = 110 + k * 50; ln = 60 if k % 2 == 0 else 34
        b += f'<line x1="680" y1="{y}" x2="{680+ln}" y2="{y}" stroke="#2a1630" stroke-width="8" stroke-linecap="round"/>'
    # corpo
    b += f'<path d="M230,520 C230,440 510,440 510,520 L520,860 L220,860 Z" fill="url(#navy)" {STROKE}/>'
    b += f'<path d="M330,470 L370,560 L410,470" fill="#fff" {S6}/>'
    for y in (590, 660, 730):
        b += f'<circle cx="370" cy="{y}" r="12" fill="#ffd23f" {S6}/>'
    b += f'<rect x="220" y="460" width="70" height="40" rx="12" fill="url(#gold)" {S6}/><rect x="450" y="460" width="70" height="40" rx="12" fill="url(#gold)" {S6}/>'
    b += f'<circle cx="370" cy="320" r="135" fill="url(#skin)" {STROKE}/>'
    b += face(370, 330, 0.75, "bored")
    # bicorne
    b += f'<path d="M150,230 C230,90 510,90 590,230 C500,200 240,200 150,230 Z" fill="#2a1630" {STROKE}/>'
    b += f'<circle cx="370" cy="165" r="22" fill="#e83b4b" stroke="#fff" stroke-width="8"/>'
    # seta de altura
    b += '<path d="M680,190 L600,190" stroke="#ff4b5c" stroke-width="14" stroke-linecap="round"/>'
    b += '<path d="M620,170 L595,190 L620,210" fill="none" stroke="#ff4b5c" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(b)

def fax():
    b = f'<path d="M250,120 L650,120 L650,420 L250,420 Z" fill="#fff" {STROKE}/>'
    for y in (180, 230, 280, 330):
        b += f'<line x1="300" y1="{y}" x2="{600 if y != 330 else 480}" y2="{y}" stroke="#9aa0c0" stroke-width="12" stroke-linecap="round"/>'
    b += f'<rect x="110" y="380" width="680" height="400" rx="50" fill="url(#beige)" {STROKE}/>'
    b += f'<rect x="220" y="370" width="460" height="40" rx="14" fill="#5a5f78" {S6}/>'
    b += f'<rect x="560" y="470" width="180" height="90" rx="14" fill="#7fe6a0" {S6}/>'
    for r in range(3):
        for c in range(3):
            b += f'<rect x="{565+c*60}" y="{590+r*50}" width="46" height="36" rx="8" fill="#9aa0c0" {S6}/>'
    b += face(320, 560, 0.8, "happy")
    b += '<text x="650" y="530" font-family="Montserrat" font-weight="900" font-size="44" text-anchor="middle" fill="#1e5a32">1843</text>'
    return svg(b)

def phone():
    b = f'<rect x="300" y="200" width="300" height="560" rx="30" fill="url(#wood)" {STROKE}/>'
    b += f'<circle cx="450" cy="330" r="80" fill="#2a1630"/><circle cx="450" cy="330" r="55" fill="#5a5f78"/>'
    for k in range(8):
        a = math.radians(k * 45)
        b += f'<circle cx="{450+40*math.cos(a):.1f}" cy="{330+40*math.sin(a):.1f}" r="6" fill="#2a1630"/>'
    b += f'<path d="M600,420 L700,420 L700,330" fill="none" stroke="#2a1630" stroke-width="16"/>'
    b += f'<rect x="660" y="200" width="80" height="150" rx="30" fill="#2a1630"/>'
    b += f'<path d="M450,760 C450,830 300,840 230,800" fill="none" stroke="#2a1630" stroke-width="10"/>'
    b += face(450, 560, 0.7, "shock")
    b += '<text x="450" y="720" font-family="Montserrat" font-weight="900" font-size="44" text-anchor="middle" fill="#ffd23f">1876</text>'
    return svg(b)

# sprites
def star():
    pts = " ".join(f"{60+(50 if i%2==0 else 22)*math.cos(math.radians(-90+36*i)):.1f},{60+(50 if i%2==0 else 22)*math.sin(math.radians(-90+36*i)):.1f}" for i in range(10))
    return svg(f'<polygon points="{pts}" fill="#ffd23f" {S6}/>', 120, 120)

def coin():
    return svg(f'<circle cx="60" cy="60" r="50" fill="url(#gold)" {S6}/><text x="60" y="76" font-family="Montserrat" font-weight="900" font-size="44" text-anchor="middle" fill="#a86a10">$</text>', 120, 120)

def bubble():
    return svg('<circle cx="60" cy="60" r="48" fill="#fff" fill-opacity=".7" stroke="#2a1630" stroke-width="6"/><circle cx="44" cy="44" r="10" fill="#fff"/>', 120, 120)

def bullet():
    return svg(f'<path d="M30,30 L80,30 C105,30 110,60 80,90 L30,90 Z" fill="url(#gold)" {S6} transform="rotate(-20 60 60)"/>', 120, 120)

def paper():
    return svg(f'<rect x="25" y="15" width="70" height="90" rx="6" fill="#fff" {S6}/><line x1="38" y1="40" x2="82" y2="40" stroke="#9aa0c0" stroke-width="6"/><line x1="38" y1="60" x2="82" y2="60" stroke="#9aa0c0" stroke-width="6"/><line x1="38" y1="80" x2="66" y2="80" stroke="#9aa0c0" stroke-width="6"/>', 120, 120)

def snow():
    s = '<g stroke="#ffffff" stroke-width="9" stroke-linecap="round">' + "".join(
        f'<line x1="60" y1="60" x2="{60+44*math.cos(math.radians(a)):.1f}" y2="{60+44*math.sin(math.radians(a)):.1f}"/>' for a in range(0, 360, 60)) + '</g>'
    return svg('<circle cx="60" cy="60" r="12" fill="#bfe8ff"/>' + s, 120, 120)

ART = {"pyramid_moon": pyramid_moon(), "timeline": timeline(), "stopwatch": stopwatch(), "oxford": oxford(),
       "aztec": aztec(), "mammoth": mammoth(), "laundry": laundry(), "emu": emu(), "napoleon": napoleon(),
       "fax": fax(), "phone": phone(), "star": star(), "coin": coin(), "bubble": bubble(), "bullet": bullet(),
       "paper": paper(), "snow": snow()}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art")
    os.makedirs(out, exist_ok=True)
    for n, s in ART.items():
        open(os.path.join(out, n + ".svg"), "w").write(s)
    print("ok", len(ART))
