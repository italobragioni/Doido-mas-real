"""Artes do vídeo 2026-12-08 12:00 — espaço. Rode: python3 gerar_arte.py"""
import math, os, importlib.util
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location("bib", os.path.join(ROOT, "art_lib", "biblioteca.py"))
bib = importlib.util.module_from_spec(spec); spec.loader.exec_module(bib)
STROKE, face = bib.STROKE, bib.face
S6 = 'stroke="#2a1630" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'

EXTRA = """<defs>
 <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1a0"/><stop offset=".5" stop-color="#ffc93a"/><stop offset="1" stop-color="#e08a12"/></linearGradient>
 <radialGradient id="nstar" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#9fe8ff"/><stop offset="1" stop-color="#3a7bff"/></radialGradient>
 <radialGradient id="moon" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#f4f4f7"/><stop offset="1" stop-color="#a9a9ba"/></radialGradient>
 <radialGradient id="sunw" cx=".45" cy=".4" r=".65"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e6ecff"/></radialGradient>
 <radialGradient id="suny" cx=".45" cy=".4" r=".65"><stop offset="0" stop-color="#fff38a"/><stop offset="1" stop-color="#ffb020"/></radialGradient>
 <radialGradient id="venus" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#fff0b8"/><stop offset="1" stop-color="#e3a24a"/></radialGradient>
 <linearGradient id="saturn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2a6"/><stop offset="1" stop-color="#d9964a"/></linearGradient>
 <linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fe9ff"/><stop offset="1" stop-color="#2b8cff"/></linearGradient>
 <linearGradient id="tub" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfd8ea"/></linearGradient>
 <linearGradient id="marsg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2733c"/><stop offset="1" stop-color="#9c3a1c"/></linearGradient>
 <linearGradient id="marss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b4a3c"/><stop offset="1" stop-color="#c9875a"/></linearGradient>
 <radialGradient id="bluehalo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e8fbff"/><stop offset=".35" stop-color="#7fd0ff" stop-opacity=".9"/><stop offset="1" stop-color="#3a8cff" stop-opacity="0"/></radialGradient>
 <linearGradient id="sugar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9f6ff"/><stop offset="1" stop-color="#7fb6ff"/></linearGradient>
 <linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd23f"/><stop offset="1" stop-color="#e89a12"/></linearGradient>
</defs>"""

def svg(body, w=900, h=900):
    return bib.svg(EXTRA + body, w, h)

def star_pts(cx, cy, R, r, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        a = math.radians(rot + i * 180 / n)
        rr = R if i % 2 == 0 else r
        pts.append(f"{cx+rr*math.cos(a):.0f},{cy+rr*math.sin(a):.0f}")
    return " ".join(pts)

def gold_bar(mood="shock"):
    b = f'<path d="M140,620 L260,380 L640,380 L760,620 Z" fill="url(#gold)" {STROKE}/>'
    b += f'<path d="M140,620 L760,620 L760,700 L140,700 Z" fill="#d98a14" {STROKE}/>'
    b += '<path d="M290,410 L600,410" stroke="#fff" stroke-width="16" opacity=".7" stroke-linecap="round"/>'
    b += face(450, 500, 0.8, mood)
    for (x, y, s) in [(160, 220, 60), (760, 240, 75), (450, 170, 50)]:
        b += f'<polygon points="{star_pts(x, y, s, s*0.45, 4)}" fill="#fff8a0" {S6}/>'
    return svg(b)

def neutron_crash():
    b = ""
    pts = star_pts(450, 450, 330, 150, 12)
    b += f'<polygon points="{pts}" fill="#fff8a0" {STROKE}/>'
    b += '<circle cx="450" cy="450" r="120" fill="#fff" opacity=".9"/>'
    b += f'<circle cx="250" cy="470" r="150" fill="url(#nstar)" {STROKE}/>'
    b += f'<circle cx="650" cy="430" r="150" fill="url(#nstar)" {STROKE}/>'
    b += face(250, 460, 0.6, "shock") + face(650, 420, 0.6, "shock")
    for (x, y) in [(120, 250), (780, 650), (150, 720), (760, 200)]:
        b += f'<circle cx="{x}" cy="{y}" r="30" fill="url(#gold)" {S6}/>'
    return svg(b)

def gold_coin():
    b = f'<circle cx="110" cy="110" r="90" fill="url(#gold)" {S6}/><circle cx="110" cy="110" r="60" fill="none" stroke="#c97a10" stroke-width="8"/>'
    b += '<text x="110" y="135" font-family="Montserrat" font-weight="900" font-size="70" text-anchor="middle" fill="#a35d08">Au</text>'
    return svg(b, 220, 220)

def star_small():
    return svg(f'<polygon points="{star_pts(100, 100, 85, 38)}" fill="#ffe35c" {S6}/>', 200, 200)

def moon(mood="happy", nose=False, foot=False):
    b = f'<circle cx="450" cy="450" r="360" fill="url(#moon)" {STROKE}/>'
    for (x, y, r) in [(260, 270, 55), (620, 260, 40), (650, 600, 70), (300, 640, 35), (470, 720, 30)]:
        b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9a9aae" stroke="#2a1630" stroke-width="6"/>'
        b += f'<path d="M{x-r*0.6},{y-r*0.3} A{r*0.7},{r*0.7} 0 0 1 {x+r*0.3},{y-r*0.6}" fill="none" stroke="#fff" stroke-width="6" opacity=".6"/>'
    b += face(450, 430, 1.0, mood)
    if nose:
        b += f'<path d="M450,450 C420,500 430,520 470,515" fill="none" {STROKE}/>'
    if foot:
        for (x, y, ang) in [(250, 520, -20), (380, 600, -10), (540, 650, 0), (690, 560, 15)]:
            b += f'<g transform="translate({x},{y}) rotate({ang})"><path d="M-28,-45 C-28,-70 28,-70 28,-45 L28,40 C28,60 -28,60 -28,40 Z" fill="#7d7d90" stroke="#2a1630" stroke-width="5"/>'
            for k in range(4):
                b += f'<line x1="-18" y1="{-35+k*20}" x2="18" y2="{-35+k*20}" stroke="#55556a" stroke-width="6"/>'
            b += '</g>'
    return svg(b)

def smoke():
    b = '<g fill="#bdbdcc" stroke="#2a1630" stroke-width="7">'
    b += '<circle cx="80" cy="140" r="55"/><circle cx="150" cy="100" r="65"/><circle cx="210" cy="150" r="50"/></g>'
    b += '<circle cx="130" cy="80" r="18" fill="#fff" opacity=".6"/>'
    return svg(b, 280, 220)

def boot():
    b = '<path d="M60,30 L160,30 L170,150 L240,170 C260,175 260,230 230,230 L50,230 Z" fill="#f2f2f7" stroke="#2a1630" stroke-width="8" stroke-linejoin="round"/>'
    b += '<path d="M50,205 L240,205" stroke="#9aa0c0" stroke-width="18"/>'
    return svg(b, 280, 260)

def sun(color="suny", mood="happy"):
    b = ""
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1 = 450 + 300 * math.cos(a), 450 + 300 * math.sin(a)
        x2, y2 = 450 + 410 * math.cos(a), 450 + 410 * math.sin(a)
        b += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#2a1630" stroke-width="44" stroke-linecap="round"/>'
        b += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{"#ffd23f" if color=="suny" else "#ffffff"}" stroke-width="26" stroke-linecap="round"/>'
    b += f'<circle cx="450" cy="450" r="270" fill="url(#{color})" {STROKE}/>'
    b += '<path d="M290,330 C330,250 420,220 480,230" fill="none" stroke="#fff" stroke-width="18" opacity=".7" stroke-linecap="round"/>'
    b += face(450, 450, 1.0, mood)
    return svg(b)

def venus():
    b = f'<circle cx="450" cy="470" r="330" fill="url(#venus)" {STROKE}/>'
    for d in ["M150,380 C300,340 600,420 760,360", "M140,520 C330,480 560,570 770,500", "M200,650 C350,620 520,690 700,640"]:
        b += f'<path d="{d}" fill="none" stroke="#d48a35" stroke-width="22" stroke-linecap="round" opacity=".55"/>'
    b += face(450, 460, 0.95, "bored")
    # relógio
    b += f'<circle cx="740" cy="170" r="120" fill="#fff" {STROKE}/>'
    b += '<path d="M740,170 L740,95 M740,170 L800,200" stroke="#2a1630" stroke-width="12" stroke-linecap="round"/>'
    b += '<circle cx="740" cy="170" r="12" fill="#2a1630"/>'
    return svg(b)

def clock():
    b = f'<circle cx="110" cy="110" r="90" fill="#fff" {S6}/>'
    b += '<path d="M110,110 L110,55 M110,110 L150,130" stroke="#2a1630" stroke-width="10" stroke-linecap="round"/>'
    return svg(b, 220, 220)

def saturn_tub():
    b = ""
    # água atrás
    b += f'<path d="M110,560 L790,560 L760,790 C750,830 720,850 680,850 L220,850 C180,850 150,830 140,790 Z" fill="url(#tub)" {STROKE}/>'
    b += '<path d="M150,600 L750,600 L735,760 L165,760 Z" fill="url(#water)"/>'
    # planeta
    b += f'<ellipse cx="450" cy="470" rx="400" ry="95" fill="none" stroke="#2a1630" stroke-width="44" transform="rotate(-12 450 470)"/>'
    b += f'<circle cx="450" cy="440" r="210" fill="url(#saturn)" {STROKE}/>'
    for y in (370, 450, 520):
        b += f'<path d="M260,{y} C380,{y-20} 520,{y+20} 640,{y}" fill="none" stroke="#c97a3a" stroke-width="16" opacity=".45" stroke-linecap="round"/>'
    b += face(450, 420, 0.8, "happy")
    # anel da frente
    b += '<path d="M60,540 C200,600 650,520 840,390" fill="none" stroke="#2a1630" stroke-width="44" stroke-linecap="round"/>'
    b += '<path d="M60,540 C200,600 650,520 840,390" fill="none" stroke="#f3d29a" stroke-width="26" stroke-linecap="round"/>'
    # borda da banheira na frente + ondinhas
    b += '<path d="M140,640 C260,615 340,665 450,640 C560,615 640,665 760,640 L740,780 L160,780 Z" fill="url(#water)" opacity=".85"/>'
    b += f'<rect x="90" y="540" width="720" height="40" rx="20" fill="#fff" {STROKE}/>'
    for x in (200, 700):
        b += f'<rect x="{x-20}" y="840" width="40" height="45" rx="10" fill="#ffd23f" {S6}/>'
    return svg(b)

def duck():
    b = (f'<path d="M40,160 C40,110 110,100 160,120 C150,70 190,40 225,60 C260,80 250,120 230,135 C280,140 270,210 200,215 L80,215 C50,215 40,190 40,160 Z" fill="#ffe35c" {S6}/>'
         '<path d="M245,80 L285,92 L245,105 Z" fill="#ff8a3a" stroke="#2a1630" stroke-width="5"/>'
         '<circle cx="222" cy="82" r="9" fill="#2a1630"/>')
    return svg(b, 300, 250)

def mars_sunset():
    b = '<clipPath id="mc"><rect x="60" y="60" width="780" height="780" rx="120"/></clipPath>'
    b += '<g clip-path="url(#mc)">'
    b += '<rect x="60" y="60" width="780" height="780" fill="url(#marss)"/>'
    b += '<circle cx="450" cy="470" r="300" fill="url(#bluehalo)"/>'
    b += '<circle cx="450" cy="480" r="70" fill="#f4fdff" stroke="#2a1630" stroke-width="8"/>'
    b += f'<path d="M60,560 C200,520 300,600 450,560 C600,520 700,590 840,550 L840,840 L60,840 Z" fill="url(#marsg)" {STROKE}/>'
    b += '<path d="M120,700 C180,690 220,720 260,700" fill="none" stroke="#ffb07a" stroke-width="12" opacity=".6" stroke-linecap="round"/>'
    b += '</g>'
    b += f'<rect x="60" y="60" width="780" height="780" rx="120" fill="none" {STROKE}/>'
    # rover simpático
    b += f'<rect x="560" y="610" width="200" height="90" rx="18" fill="#f2f2f7" {S6}/>'
    b += f'<rect x="640" y="530" width="20" height="80" fill="#9aa0c0" {S6}/><rect x="600" y="490" width="100" height="56" rx="14" fill="#f2f2f7" {S6}/>'
    b += '<circle cx="630" cy="518" r="14" fill="#2a1630"/><circle cx="672" cy="518" r="14" fill="#2a1630"/>'
    for x in (585, 660, 735):
        b += f'<circle cx="{x}" cy="720" r="30" fill="#55556a" {S6}/>'
    return svg(b)

def sugar_cube():
    b = ""
    # balança/guindaste quebrado: gancho
    b += f'<rect x="600" y="40" width="60" height="300" fill="url(#steel)" {STROKE}/>'
    b += f'<rect x="250" y="40" width="560" height="60" fill="url(#steel)" {STROKE}/>'
    b += '<path d="M380,100 L380,260" stroke="#2a1630" stroke-width="10"/>'
    b += '<path d="M380,260 C330,260 330,320 380,320" fill="none" stroke="#2a1630" stroke-width="14" stroke-linecap="round"/>'
    # chão rachado
    b += f'<path d="M60,820 L840,820 L840,880 L60,880 Z" fill="#8a5f3c" {STROKE}/>'
    b += '<path d="M450,820 L420,860 L470,880 M450,820 L500,850" fill="none" stroke="#2a1630" stroke-width="8"/>'
    # cubinho brilhante
    b += f'<path d="M250,500 L450,420 L650,500 L450,580 Z" fill="#ffffff" {STROKE}/>'
    b += f'<path d="M250,500 L450,580 L450,820 L250,740 Z" fill="url(#sugar)" {STROKE}/>'
    b += f'<path d="M650,500 L450,580 L450,820 L650,740 Z" fill="#5d93ff" {STROKE}/>'
    b += face(350, 650, 0.5, "shock")
    for (x, y) in [(170, 420), (740, 400), (720, 620)]:
        b += f'<polygon points="{star_pts(x, y, 40, 16, 4)}" fill="#bff6ff" {S6}/>'
    return svg(b)

def weight():
    b = f'<path d="M70,240 L110,90 L230,90 L270,240 Z" fill="#55556a" {S6}/>'
    b += f'<circle cx="170" cy="70" r="30" fill="none" stroke="#2a1630" stroke-width="14"/>'
    b += '<text x="170" y="200" font-family="Montserrat" font-weight="900" font-size="64" text-anchor="middle" fill="#fff">T</text>'
    return svg(b, 340, 270)

ART = {
    "gold_bar": gold_bar("shock"), "gold_happy": gold_bar("happy"), "neutron_crash": neutron_crash(),
    "gold_coin": gold_coin(), "star_small": star_small(),
    "moon_sniff": moon("shock", nose=True), "smoke": smoke(),
    "sun_yellow": sun("suny", "happy"), "sun_white": sun("sunw", "shock"),
    "venus": venus(), "clock": clock(),
    "saturn_tub": saturn_tub(), "duck": duck(),
    "mars_sunset": mars_sunset(),
    "moon_steps": moon("happy", foot=True), "boot": boot(),
    "neutron_cube": sugar_cube(), "weight": weight(),
}

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "art")
    os.makedirs(out, exist_ok=True)
    for k, v in ART.items():
        open(os.path.join(out, k + ".svg"), "w").write(v)
    print(len(ART), "artes")
