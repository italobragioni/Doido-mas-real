"""Artes do vídeo 2026-12-08 18:00 — oceano. Rode: python3 gerar_arte.py"""
import math, os, importlib.util
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location("bib", os.path.join(ROOT, "art_lib", "biblioteca.py"))
bib = importlib.util.module_from_spec(spec); spec.loader.exec_module(bib)
STROKE, face = bib.STROKE, bib.face
S6 = 'stroke="#2a1630" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'

EXTRA = """<defs>
 <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fd6ff"/><stop offset=".5" stop-color="#1f6fd6"/><stop offset="1" stop-color="#0b2a6b"/></linearGradient>
 <linearGradient id="deep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b4fa8"/><stop offset="1" stop-color="#07163d"/></linearGradient>
 <linearGradient id="rock" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b59a7a"/><stop offset="1" stop-color="#6e5440"/></linearGradient>
 <linearGradient id="mount" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7b3c9"/><stop offset="1" stop-color="#5b6680"/></linearGradient>
 <linearGradient id="cup" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d9e2f2"/></linearGradient>
 <linearGradient id="brine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9af2c8"/><stop offset="1" stop-color="#2aa58a"/></linearGradient>
 <linearGradient id="fall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cdf6ff"/><stop offset="1" stop-color="#4fb6ff"/></linearGradient>
 <linearGradient id="chim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b5a66"/><stop offset="1" stop-color="#2f2530"/></linearGradient>
 <linearGradient id="heat" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff3d2e"/><stop offset="1" stop-color="#ffb020"/></linearGradient>
 <linearGradient id="ice" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#a6dcff"/></linearGradient>
 <radialGradient id="cell" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#d8ff8a"/><stop offset="1" stop-color="#3fbf4a"/></radialGradient>
 <radialGradient id="mars" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffb07a"/><stop offset="1" stop-color="#c2461c"/></radialGradient>
 <radialGradient id="bub" cx=".35" cy=".3" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#8fdcff"/></radialGradient>
</defs>"""

def svg(body, w=900, h=900):
    return bib.svg(EXTRA + body, w, h)

def waves(y, x0=60, x1=840, amp=22, n=6, color="#bff1ff"):
    seg = (x1 - x0) / n
    d = f"M{x0},{y}"
    for i in range(n):
        d += f" Q{x0+seg*(i+0.5):.0f},{y-amp} {x0+seg*(i+1):.0f},{y}"
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="12" stroke-linecap="round"/>'

def frame(inner, rx=120):
    b = f'<clipPath id="fr"><rect x="60" y="60" width="780" height="780" rx="{rx}"/></clipPath>'
    b += f'<g clip-path="url(#fr)">{inner}</g>'
    b += f'<rect x="60" y="60" width="780" height="780" rx="{rx}" fill="none" {STROKE}/>'
    return b

def everest_sea(mood="shock"):
    i = '<rect x="60" y="60" width="780" height="780" fill="url(#sea)"/>'
    i += waves(170) + waves(230, amp=16, color="#8fe3ff")
    i += f'<path d="M120,840 L360,380 L420,440 L470,330 L780,840 Z" fill="url(#mount)" {STROKE}/>'
    i += f'<path d="M360,380 L420,440 L470,330 L520,420 L470,410 L420,470 L330,440 Z" fill="#ffffff" {S6}/>'
    i += face(450, 620, 0.85, mood)
    for (x, y, r) in [(200, 320, 22), (690, 380, 30), (640, 260, 16)]:
        i += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#bub)" {S6}/>'
    return svg(frame(i))

def trench():
    i = '<rect x="60" y="60" width="780" height="780" fill="url(#deep)"/>'
    i += waves(120)
    i += f'<path d="M60,330 L260,330 L350,840 L560,840 L640,330 L840,330 L840,840 L60,840 Z" fill="url(#rock)" {STROKE}/>'
    # Everest dentro, com água por cima
    i += f'<path d="M370,840 L440,560 L470,600 L500,540 L545,840 Z" fill="url(#mount)" {S6}/>'
    i += f'<path d="M440,560 L470,600 L500,540 L512,580 L470,620 L452,590 Z" fill="#fff" stroke="#2a1630" stroke-width="5"/>'
    # régua
    i += f'<rect x="140" y="120" width="70" height="720" fill="#ffd23f" {S6}/>'
    for k in range(12):
        y = 140 + k * 58
        i += f'<line x1="140" y1="{y}" x2="{180 if k%2 else 195}" y2="{y}" stroke="#2a1630" stroke-width="6"/>'
    i += '<path d="M470,140 L470,520" stroke="#fff" stroke-width="10" stroke-dasharray="22 16"/>'
    i += '<path d="M445,170 L470,130 L495,170 M445,490 L470,530 L495,490" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
    return svg(frame(i))

def cup(small=False):
    s = 0.45 if small else 1.0
    cx, by = 450, 800
    tw, bw, h = 300 * s, 200 * s, 520 * s
    b = f'<path d="M{cx-tw},{by-h} L{cx+tw},{by-h} L{cx+bw},{by} L{cx-bw},{by} Z" fill="url(#cup)" {STROKE}/>'
    b += f'<ellipse cx="{cx}" cy="{by-h}" rx="{tw}" ry="{40*s}" fill="#eef3fb" {STROKE}/>'
    b += f'<path d="M{cx-tw*0.7},{by-h*0.8} L{cx-bw*0.75},{by-h*0.1}" stroke="#fff" stroke-width="{16*s}" stroke-linecap="round"/>'
    b += face(cx, by - h * 0.5, 0.9 * s if not small else 0.55, "shock" if small else "happy")
    if small:
        for (x, y) in [(250, 520), (650, 520), (300, 380), (600, 380)]:
            b += f'<path d="M{x},{y} L{x+(1 if x<450 else -1)*60},{y+60}" stroke="#ff5c5c" stroke-width="16" stroke-linecap="round"/>'
    return svg(b)

def brine_lake():
    i = '<rect x="60" y="60" width="780" height="780" fill="url(#deep)"/>'
    i += f'<path d="M60,520 C200,470 330,540 450,520 C600,495 700,470 840,520 L840,840 L60,840 Z" fill="url(#rock)" {STROKE}/>'
    i += f'<ellipse cx="450" cy="640" rx="300" ry="110" fill="url(#brine)" {STROKE}/>'
    i += waves(640, 200, 700, amp=14, n=5, color="#e6fff4")
    i += face(450, 600, 0.6, "happy")
    # peixe tonto
    i += f'<g transform="translate(500,300)"><path d="M-120,0 C-60,-80 60,-80 110,0 C60,80 -60,80 -120,0 Z" fill="#ffb347" {S6}/>'
    i += f'<path d="M110,0 L180,-55 L180,55 Z" fill="#ff8a3a" {S6}/>'
    i += '<path d="M-75,-22 L-45,8 M-45,-22 L-75,8" stroke="#2a1630" stroke-width="8" stroke-linecap="round"/></g>'
    for (x, y) in [(330, 220), (360, 160)]:
        i += f'<circle cx="{x}" cy="{y}" r="16" fill="url(#bub)" {S6}/>'
    return svg(frame(i))

def waterfall():
    i = '<rect x="60" y="60" width="780" height="780" fill="url(#deep)"/>'
    i += f'<path d="M60,300 L470,300 C520,300 540,330 540,380 L540,840 L60,840 Z" fill="url(#rock)" {STROKE}/>'
    i += f'<path d="M60,200 L470,200 C620,200 700,320 720,840 L520,840 C520,420 500,300 420,300 L60,300 Z" fill="url(#fall)" opacity=".95" {STROKE}/>'
    for x in (560, 610, 660):
        i += f'<path d="M{x-40},{360+(x-560)} C{x},{520} {x+10},{650} {x+15},{820}" fill="none" stroke="#fff" stroke-width="12" opacity=".7" stroke-linecap="round"/>'
    i += face(300, 250, 0.55, "shock")
    for (x, y, r) in [(760, 760, 28), (720, 680, 18), (800, 640, 14)]:
        i += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#bub)" {S6}/>'
    return svg(frame(i))

def vent():
    i = '<rect x="60" y="60" width="780" height="780" fill="url(#deep)"/>'
    i += '<path d="M330,330 C240,250 300,150 230,80 L520,80 C470,170 560,250 470,330 Z" fill="#3a2f3a" opacity=".9"/>'
    for (x, y, r) in [(300, 220, 55), (420, 160, 70), (360, 110, 50), (470, 240, 45)]:
        i += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4a3d48" stroke="#2a1630" stroke-width="6"/>'
    i += f'<path d="M60,780 L840,780 L840,840 L60,840 Z" fill="url(#rock)" {STROKE}/>'
    i += f'<path d="M300,790 L340,330 L440,330 L490,790 Z" fill="url(#chim)" {STROKE}/>'
    i += '<path d="M340,330 L440,330" stroke="#ff7a2e" stroke-width="14"/>'
    i += face(395, 560, 0.55, "happy")
    # termômetro
    i += f'<rect x="640" y="250" width="80" height="420" rx="40" fill="#fff" {STROKE}/>'
    i += '<rect x="662" y="300" width="36" height="360" rx="18" fill="url(#heat)"/>'
    i += f'<circle cx="680" cy="690" r="70" fill="#ff3d2e" {STROKE}/>'
    return svg(frame(i))

def phyto():
    i = '<rect x="60" y="60" width="780" height="780" fill="url(#sea)"/>'
    i += waves(150)
    cells = [(300, 420, 150, "happy"), (600, 560, 120, "happy"), (330, 700, 90, "shock")]
    for (x, y, r, m) in cells:
        i += f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#cell)" {STROKE}/>'
        i += f'<circle cx="{x-r*0.4}" cy="{y-r*0.45}" r="{r*0.15}" fill="#fff" opacity=".6"/>'
        i += face(x, y - r * 0.05, r / 230, m)
    for (x, y) in [(650, 330), (720, 230), (560, 260)]:
        i += f'<circle cx="{x}" cy="{y}" r="34" fill="url(#bub)" {S6}/>'
    return svg(frame(i))

def iceberg():
    i = '<rect x="60" y="60" width="780" height="780" fill="url(#sea)"/>'
    i += '<rect x="60" y="60" width="780" height="250" fill="#bfe9ff"/>'
    i += f'<path d="M220,310 L300,140 L380,190 L440,90 L560,200 L640,150 L700,310 Z" fill="url(#ice)" {STROKE}/>'
    i += f'<path d="M180,310 L720,310 L640,640 L300,690 Z" fill="url(#ice)" opacity=".85" {STROKE}/>'
    i += '<path d="M440,90 L470,200 L420,280 L480,380 L430,500 L470,640" fill="none" stroke="#2a1630" stroke-width="12" stroke-linecap="round"/>'
    i += waves(310, amp=14, color="#ffffff")
    i += face(560, 470, 0.6, "shock")
    for r in (90, 150, 210):
        i += f'<path d="M{150},{560-r*0.0} m0,0" />'
    for k, r in enumerate((60, 110, 160)):
        i += f'<path d="M{170},{760-r} A{r},{r} 0 0 0 {170},{760+r}" fill="none" stroke="#fff" stroke-width="12" opacity="{0.9-k*0.25}" stroke-linecap="round" transform="rotate(180 170 760)"/>'
    return svg(frame(i))

def mars_map():
    b = '<clipPath id="mc"><circle cx="300" cy="330" r="220"/></clipPath>'
    b += f'<circle cx="300" cy="330" r="220" fill="url(#mars)" {STROKE}/><g clip-path="url(#mc)">'
    for k in range(-2, 3):
        b += f'<ellipse cx="300" cy="330" rx="{abs(k)*60+20 if k else 20}" ry="220" fill="none" stroke="#fff" stroke-width="5" opacity=".55"/>'
        b += f'<line x1="80" y1="{330+k*80}" x2="520" y2="{330+k*80}" stroke="#fff" stroke-width="5" opacity=".55"/>'
    b += '</g>' + f'<circle cx="300" cy="330" r="220" fill="none" {STROKE}/>'
    b += face(300, 330, 0.7, "happy")
    # mapa do mar rasgado
    b += f'<path d="M430,520 L840,500 L820,860 L460,880 Z" fill="url(#sea)" {STROKE}/>'
    b += '<text x="645" y="760" font-family="Montserrat" font-weight="900" font-size="220" text-anchor="middle" fill="#ffffff" stroke="#2a1630" stroke-width="8">?</text>'
    b += f'<path d="M520,560 L560,600 M760,560 L720,610" stroke="#bff1ff" stroke-width="10" stroke-linecap="round"/>'
    return svg(b)

def bubble():
    return svg(f'<circle cx="100" cy="100" r="80" fill="url(#bub)" {S6}/><circle cx="72" cy="70" r="18" fill="#fff"/>', 200, 200)

def fish():
    b = f'<path d="M30,110 C80,40 180,40 220,110 C180,180 80,180 30,110 Z" fill="#ffb347" {S6}/>'
    b += f'<path d="M215,110 L280,60 L280,160 Z" fill="#ff8a3a" {S6}/>'
    b += '<circle cx="80" cy="100" r="13" fill="#2a1630"/>'
    return svg(b, 300, 220)

def question():
    return svg('<text x="100" y="170" font-family="Montserrat" font-weight="900" font-size="190" text-anchor="middle" fill="#ffde3b" stroke="#2a1630" stroke-width="8">?</text>', 200, 200)

def note():
    b = f'<path d="M80,170 L80,40 L190,20 L190,150" fill="none" stroke="#2a1630" stroke-width="14" stroke-linejoin="round"/>'
    b += f'<ellipse cx="60" cy="170" rx="38" ry="28" fill="#ffffff" {S6}/><ellipse cx="170" cy="150" rx="38" ry="28" fill="#ffffff" {S6}/>'
    return svg(b, 240, 220)

ART = {
    "everest_sea": everest_sea(), "trench": trench(),
    "cup_big": cup(False), "cup_small": cup(True),
    "brine_lake": brine_lake(), "waterfall": waterfall(), "vent": vent(),
    "phyto": phyto(), "iceberg": iceberg(), "mars_map": mars_map(),
    "bubble": bubble(), "fish": fish(), "question": question(), "note": note(),
}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art")
    os.makedirs(out, exist_ok=True)
    for k, v in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(v)
    print(len(ART), "artes")
