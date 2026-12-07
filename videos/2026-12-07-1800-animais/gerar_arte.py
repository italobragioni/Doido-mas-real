"""Artes do vídeo 2026-12-07 18:00 — animais. Rode: python3 gerar_arte.py"""
import math, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "art_lib"))
import importlib.util
spec = importlib.util.spec_from_file_location("bib", os.path.join(ROOT, "art_lib", "biblioteca.py"))
# biblioteca.py escreve em /home/claude/v1/art ao importar; só usamos os helpers
bib = importlib.util.module_from_spec(spec); spec.loader.exec_module(bib)
STROKE, face = bib.STROKE, bib.face
S6 = 'stroke="#2a1630" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'

EXTRA = """<defs>
 <linearGradient id="brown" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c79a6a"/><stop offset="1" stop-color="#8a5f3c"/></linearGradient>
 <linearGradient id="poo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a0683b"/><stop offset="1" stop-color="#6b3f20"/></linearGradient>
 <linearGradient id="octo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a6b"/><stop offset="1" stop-color="#e8505b"/></linearGradient>
 <linearGradient id="wing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd23f"/><stop offset="1" stop-color="#ff7b2e"/></linearGradient>
 <linearGradient id="shark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb3cc"/><stop offset="1" stop-color="#4d7896"/></linearGradient>
 <linearGradient id="leaf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ee35a"/><stop offset="1" stop-color="#2fa84a"/></linearGradient>
 <linearGradient id="flam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb3cf"/><stop offset="1" stop-color="#ff5f9e"/></linearGradient>
 <linearGradient id="grey" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9d9e0"/><stop offset="1" stop-color="#9a9aa8"/></linearGradient>
 <linearGradient id="koala" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9bfcc"/><stop offset="1" stop-color="#7f8799"/></linearGradient>
 <linearGradient id="star" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb04a"/><stop offset="1" stop-color="#ff6a3d"/></linearGradient>
 <linearGradient id="mantis" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2ee6c5"/><stop offset=".5" stop-color="#4fa3ff"/><stop offset="1" stop-color="#ff5fa2"/></linearGradient>
 <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fe3ff"/><stop offset="1" stop-color="#2b8cff"/></linearGradient>
 <linearGradient id="bluebl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ad0ff"/><stop offset="1" stop-color="#2463ff"/></linearGradient>
</defs>"""

def svg(body, w=900, h=900):
    return bib.svg(EXTRA + body, w, h)

def cube(x, y, s, ang=0):
    # cubinho isométrico de cocô
    return (f'<g transform="translate({x},{y}) rotate({ang}) scale({s})">'
            f'<path d="M-50,-20 L0,-45 L50,-20 L0,5 Z" fill="#b97a48" {S6}/>'
            f'<path d="M-50,-20 L0,5 L0,60 L-50,35 Z" fill="#8a552c" {S6}/>'
            f'<path d="M50,-20 L0,5 L0,60 L50,35 Z" fill="#6b3f20" {S6}/>'
            f'<path d="M-30,-20 L0,-34" stroke="#fff" stroke-width="6" opacity=".5" stroke-linecap="round"/></g>')

def wombat(mood="happy"):
    b = ""
    b += f'<ellipse cx="420" cy="560" rx="330" ry="230" fill="url(#brown)" {STROKE}/>'
    for x in (220, 330, 520, 620):
        b += f'<rect x="{x-40}" y="700" width="80" height="110" rx="35" fill="#8a5f3c" {STROKE}/>'
    # cabeça
    b += f'<circle cx="300" cy="400" r="190" fill="url(#brown)" {STROKE}/>'
    b += f'<circle cx="170" cy="240" r="55" fill="#8a5f3c" {STROKE}/><circle cx="420" cy="230" r="55" fill="#8a5f3c" {STROKE}/>'
    b += f'<circle cx="170" cy="240" r="25" fill="#f2b9a6"/><circle cx="420" cy="230" r="25" fill="#f2b9a6"/>'
    b += f'<ellipse cx="300" cy="470" rx="70" ry="50" fill="#3a2a2a" {STROKE}/>'
    b += '<ellipse cx="280" cy="455" rx="20" ry="10" fill="#fff" opacity=".5"/>'
    b += face(300, 360, 0.75, mood)
    b += '<path d="M560,400 C640,360 720,420 740,500" fill="none" stroke="#fff" stroke-width="14" opacity=".35" stroke-linecap="round"/>'
    b += cube(790, 760, 0.9, 0) + cube(700, 800, 0.75, 8)
    return svg(b)

def poo_cube():
    return svg(cube(150, 140, 2.0), 300, 300)

def octopus():
    b = ""
    for i in range(8):
        x0 = 230 + i * 62
        cx = x0 + (i - 3.5) * 50
        b += f'<path d="M{x0},560 C{x0-30},680 {cx+60},720 {cx},840" fill="none" stroke="#2a1630" stroke-width="68" stroke-linecap="round"/>'
        b += f'<path d="M{x0},560 C{x0-30},680 {cx+60},720 {cx},840" fill="none" stroke="#f06a5f" stroke-width="50" stroke-linecap="round"/>'
    b += f'<path d="M450,90 C680,90 730,330 680,470 C650,560 560,600 450,600 C340,600 250,560 220,470 C170,330 220,90 450,90 Z" fill="url(#octo)" {STROKE}/>'
    for (x, y, r) in [(330, 200, 30), (560, 180, 22), (600, 300, 18), (300, 330, 16)]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffc2a8" opacity=".7"/>'
    b += face(450, 430, 0.9, "shock")
    return svg(b)

def heart(cx, cy, s, fill="url(#bluebl)"):
    return (f'<g transform="translate({cx},{cy}) scale({s})"><path d="M0,40 C-80,-10 -60,-80 0,-45 C60,-80 80,-10 0,40 Z" fill="{fill}" {S6}/>'
            '<ellipse cx="-25" cy="-40" rx="12" ry="8" fill="#fff" opacity=".7"/></g>')

def hearts3():
    b = heart(150, 150, 1.6) + heart(330, 130, 1.3) + heart(500, 150, 1.6)
    return svg(b, 650, 300)

def heart_small():
    return svg(heart(110, 110, 1.3), 220, 220)

def butterfly():
    b = ""
    # folha
    b += f'<path d="M80,760 C250,560 650,560 840,760 C650,900 250,900 80,760 Z" fill="url(#leaf)" {STROKE}/>'
    b += '<path d="M120,760 C350,740 600,740 800,760" stroke="#1f7a35" stroke-width="10" fill="none" stroke-linecap="round"/>'
    # asas
    b += f'<path d="M450,420 C300,150 90,180 150,380 C190,500 330,500 450,450 Z" fill="url(#wing)" {STROKE}/>'
    b += f'<path d="M450,420 C600,150 810,180 750,380 C710,500 570,500 450,450 Z" fill="url(#wing)" {STROKE}/>'
    b += f'<path d="M450,460 C330,520 230,600 300,650 C370,690 430,580 450,500 Z" fill="#ff9b3a" {STROKE}/>'
    b += f'<path d="M450,460 C570,520 670,600 600,650 C530,690 470,580 450,500 Z" fill="#ff9b3a" {STROKE}/>'
    for (x, y) in [(230, 320), (670, 320), (320, 590), (580, 590)]:
        b += f'<circle cx="{x}" cy="{y}" r="28" fill="#fff6c9" {S6}/>'
    # corpo
    b += f'<ellipse cx="450" cy="480" rx="45" ry="150" fill="#5a3b6e" {STROKE}/>'
    b += f'<circle cx="450" cy="320" r="70" fill="#5a3b6e" {STROKE}/>'
    b += '<path d="M425,260 C400,190 370,170 340,160 M475,260 C500,190 530,170 560,160" fill="none" stroke="#2a1630" stroke-width="9" stroke-linecap="round"/>'
    b += '<circle cx="340" cy="160" r="14" fill="#2a1630"/><circle cx="560" cy="160" r="14" fill="#2a1630"/>'
    b += face(450, 320, 0.45, "happy")
    # patas tocando a folha + "sabor"
    for x, x2 in [(420, 380), (480, 520), (430, 410), (470, 495)]:
        b += f'<path d="M{x},600 L{x2},700" stroke="#2a1630" stroke-width="10" stroke-linecap="round"/>'
    for x in (380, 520, 410, 495):
        b += f'<circle cx="{x}" cy="712" r="12" fill="#ffe35c" stroke="#2a1630" stroke-width="5"/>'
    return svg(b)

def tongue_sprite():
    b = ('<path d="M60,30 L60,170 C60,240 180,240 180,170 L180,30 Z" fill="#ff6b8a" stroke="#2a1630" stroke-width="9" stroke-linejoin="round"/>'
         '<path d="M120,60 L120,170" stroke="#c23a63" stroke-width="9" stroke-linecap="round"/>')
    return svg(b, 240, 240)

def shark():
    b = ""
    b += f'<path d="M80,470 C200,330 520,300 700,400 L840,300 L800,470 L850,620 L700,530 C520,640 220,620 80,470 Z" fill="url(#shark)" {STROKE}/>'
    b += f'<path d="M380,340 L450,170 L520,330 Z" fill="url(#shark)" {STROKE}/>'
    b += f'<path d="M360,560 L300,700 L460,580 Z" fill="#4d7896" {STROKE}/>'
    b += '<path d="M110,480 C250,560 480,590 690,520 C500,620 230,610 110,480 Z" fill="#eef6ff"/>'
    for x in (520, 545, 570):
        b += f'<path d="M{x},420 C{x-10},450 {x-10},480 {x},510" stroke="#2a1630" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += '<path d="M120,505 C170,520 220,520 260,505" stroke="#2a1630" stroke-width="9" fill="none" stroke-linecap="round"/>'
    for i in range(5):
        x = 140 + i * 25
        b += f'<path d="M{x},508 L{x+10},526 L{x+20},510" fill="#fff" stroke="#2a1630" stroke-width="4"/>'
    b += face(250, 430, 0.55, "happy")
    return svg(b)

def tree_small():
    b = (f'<rect x="125" y="210" width="50" height="120" rx="10" fill="#8a5f3c" {S6}/>'
         f'<circle cx="150" cy="150" r="110" fill="url(#leaf)" {S6}/>'
         '<circle cx="110" cy="110" r="25" fill="#fff" opacity=".35"/>')
    b += face(150, 150, 0.45, "shock")
    return svg(b, 300, 340)

def flamingo(color="flam", mood="happy"):
    fill = f"url(#{color})"
    b = ""
    b += f'<path d="M430,620 L410,860 M500,620 L540,760 L470,760" fill="none" stroke="#2a1630" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>'
    leg = "#ff7fb0" if color == "flam" else "#9a9aa8"
    b += f'<path d="M430,620 L410,860 M500,620 L540,760 L470,760" fill="none" stroke="{leg}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<path d="M260,520 C260,400 420,360 560,420 C660,460 700,540 640,600 C560,670 300,660 260,520 Z" fill="{fill}" {STROKE}/>'
    b += f'<path d="M330,500 C400,450 520,460 590,520" fill="none" stroke="#fff" stroke-width="12" opacity=".4" stroke-linecap="round"/>'
    # pescoço
    b += f'<path d="M560,430 C640,330 520,280 520,200" fill="none" stroke="#2a1630" stroke-width="66" stroke-linecap="round"/>'
    b += f'<path d="M560,430 C640,330 520,280 520,200" fill="none" stroke="{"#ff8fbe" if color=="flam" else "#bdbdc8"}" stroke-width="46" stroke-linecap="round"/>'
    b += f'<circle cx="520" cy="170" r="95" fill="{fill}" {STROKE}/>'
    b += f'<path d="M600,150 C690,150 720,210 700,270 C680,240 640,215 600,215 Z" fill="#fff" {STROKE}/>'
    b += f'<path d="M690,230 C700,250 702,262 700,270 C685,250 670,240 655,236 Z" fill="#2a1630"/>'
    b += face(500, 160, 0.5, mood)
    return svg(b)

def shrimp_sprite():
    b = (f'<path d="M40,150 C40,70 140,40 200,80 C240,105 250,150 220,175 C190,150 150,140 120,160 C90,180 60,190 40,150 Z" fill="#ff8a7a" {S6}/>'
         '<circle cx="190" cy="100" r="10" fill="#2a1630"/>')
    return svg(b, 260, 220)

def koala():
    b = ""
    b += f'<circle cx="210" cy="250" r="140" fill="url(#koala)" {STROKE}/><circle cx="690" cy="250" r="140" fill="url(#koala)" {STROKE}/>'
    b += '<circle cx="210" cy="260" r="80" fill="#f2e6ee"/><circle cx="690" cy="260" r="80" fill="#f2e6ee"/>'
    b += f'<ellipse cx="450" cy="460" rx="300" ry="270" fill="url(#koala)" {STROKE}/>'
    b += f'<path d="M400,450 C400,380 500,380 500,450 L500,560 C500,610 400,610 400,560 Z" fill="#3a3346" {STROKE}/>'
    b += '<ellipse cx="430" cy="430" rx="16" ry="28" fill="#fff" opacity=".5"/>'
    b += face(450, 420, 0.95, "happy").replace(f'cy="{420+50*0.95}"', 'cy="9999"')
    # dedinho com digital
    b += f'<g transform="translate(700,700) rotate(-20)"><rect x="-80" y="-140" width="160" height="230" rx="80" fill="#c9cfdb" {STROKE}/>'
    for r in range(1, 6):
        b += f'<ellipse cx="0" cy="-60" rx="{12*r}" ry="{16*r}" fill="none" stroke="#6b7385" stroke-width="5"/>'
    b += '</g>'
    return svg(b)

def fingerprint():
    b = f'<ellipse cx="150" cy="170" rx="120" ry="150" fill="#ffe9d6" {S6}/>'
    for r in range(1, 8):
        b += f'<path d="M{150-14*r},{200} C{150-14*r},{200-24*r} {150+14*r},{200-24*r} {150+14*r},{200}" fill="none" stroke="#a8673d" stroke-width="6" stroke-linecap="round"/>'
    return svg(b, 300, 340)

def starfish():
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36)
        r = 400 if i % 2 == 0 else 165
        pts.append((450 + r * math.cos(a), 470 + r * math.sin(a)))
    d = "M" + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + " Z"
    b = f'<path d="{d}" fill="url(#star)" {STROKE} />'
    for i in range(5):
        a = math.radians(-90 + i * 72)
        for k in range(1, 5):
            r = 120 + k * 60
            b += f'<circle cx="{450+r*math.cos(a):.0f}" cy="{470+r*math.sin(a):.0f}" r="{16-k*2}" fill="#ffe0a8"/>'
    b += face(450, 450, 0.9, "bored")
    b += '<text x="450" y="300" font-family="Montserrat" font-weight="900" font-size="80" text-anchor="middle" fill="#2a1630">?</text>'
    return svg(b)

def wave_drop():
    b = (f'<path d="M110,20 C150,90 200,140 200,190 C200,250 150,280 110,280 C70,280 20,250 20,190 C20,140 70,90 110,20 Z" fill="url(#sea)" {S6}/>'
         '<ellipse cx="80" cy="180" rx="18" ry="30" fill="#fff" opacity=".6"/>')
    return svg(b, 220, 300)

def mantis():
    b = ""
    # corpo segmentado
    for i in range(6):
        x = 640 - i * 85
        b += f'<ellipse cx="{x}" cy="{520+i*12}" rx="80" ry="{110-i*6}" fill="url(#mantis)" {STROKE}/>'
    b += f'<path d="M170,600 L60,520 L80,640 L50,740 L170,660 Z" fill="#ff5fa2" {STROKE}/>'
    # cabeça e olhos
    b += f'<ellipse cx="740" cy="460" rx="110" ry="100" fill="#2ee6c5" {STROKE}/>'
    for (x, y) in [(700, 300), (800, 300)]:
        b += f'<path d="M{x},{y+90} L{x},{y+20}" stroke="#2a1630" stroke-width="14"/>'
        b += f'<ellipse cx="{x}" cy="{y}" rx="38" ry="48" fill="#ffd23f" {STROKE}/><circle cx="{x}" cy="{y}" r="14" fill="#2a1630"/>'
    b += f'<path d="M700,500 Q740,530 780,500" fill="none" {STROKE}/>'
    # braço de soco
    b += f'<path d="M700,560 C680,680 760,720 820,690" fill="none" stroke="#2a1630" stroke-width="64" stroke-linecap="round"/>'
    b += f'<path d="M700,560 C680,680 760,720 820,690" fill="none" stroke="#ff5fa2" stroke-width="44" stroke-linecap="round"/>'
    b += f'<circle cx="835" cy="680" r="48" fill="#ffd23f" {STROKE}/>'
    # linhas de velocidade
    for i, y in enumerate((620, 680, 740)):
        b += f'<path d="M{560+i*20},{y+40} L{640+i*20},{y+10}" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
    return svg(b)

def bubble():
    b = (f'<circle cx="100" cy="100" r="80" fill="#d6fbff" fill-opacity=".7" {S6}/>'
         '<circle cx="70" cy="70" r="18" fill="#fff"/>')
    return svg(b, 200, 200)

def flash():
    pts = []
    for i in range(16):
        a = math.radians(i * 22.5)
        r = 140 if i % 2 == 0 else 60
        pts.append(f"{150+r*math.cos(a):.0f},{150+r*math.sin(a):.0f}")
    b = f'<polygon points="{" ".join(pts)}" fill="#fff8a0" {S6}/><circle cx="150" cy="150" r="40" fill="#fff"/>'
    return svg(b, 300, 300)

ART = {
    "wombat": wombat("happy"), "wombat_shock": wombat("shock"), "poo_cube": poo_cube(),
    "octopus": octopus(), "hearts3": hearts3(), "heart_blue": heart_small(),
    "butterfly": butterfly(), "tongue": tongue_sprite(),
    "shark": shark(), "tree_small": tree_small(),
    "flamingo_grey": flamingo("grey", "bored"), "flamingo_pink": flamingo("flam", "happy"), "shrimp_small": shrimp_sprite(),
    "koala": koala(), "fingerprint": fingerprint(),
    "starfish": starfish(), "drop": wave_drop(),
    "mantis_shrimp": mantis(), "bubble": bubble(), "flash": flash(),
}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art")
    os.makedirs(out, exist_ok=True)
    for k, v in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(v)
    print(len(ART), "artes")
