"""Flat vector illustrations (SVG) for each scene, rasterized with rsvg-convert."""
import subprocess, os

OUT = "/home/claude/v1/art"
os.makedirs(OUT, exist_ok=True)

DEFS = """
<defs>
 <linearGradient id="pink" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9fb8"/><stop offset="1" stop-color="#f0607f"/></linearGradient>
 <linearGradient id="acid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8ff5a"/><stop offset="1" stop-color="#5fd12a"/></linearGradient>
 <linearGradient id="bone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e6dccb"/></linearGradient>
 <linearGradient id="bat" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b3f58"/><stop offset=".5" stop-color="#5a6080"/><stop offset="1" stop-color="#2d3046"/></linearGradient>
 <linearGradient id="energy" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#22e6ff"/><stop offset="1" stop-color="#9dffb0"/></linearGradient>
 <radialGradient id="iris" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#0b3b2e"/><stop offset=".35" stop-color="#1fa37a"/><stop offset=".8" stop-color="#2bd1c4"/><stop offset="1" stop-color="#0f6b78"/></radialGradient>
 <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
 <linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd2a8"/><stop offset="1" stop-color="#f2a877"/></linearGradient>
 <linearGradient id="shirt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fd1ff"/><stop offset="1" stop-color="#2479ff"/></linearGradient>
</defs>"""

STROKE = 'stroke="#2a1630" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"'

def face(cx, cy, s=1.0, mood="worried"):
    e = 22 * s
    eyes = (f'<ellipse cx="{cx-55*s}" cy="{cy}" rx="{e}" ry="{e*1.25}" fill="#fff" {STROKE}/>'
            f'<ellipse cx="{cx+55*s}" cy="{cy}" rx="{e}" ry="{e*1.25}" fill="#fff" {STROKE}/>'
            f'<circle cx="{cx-50*s}" cy="{cy+6*s}" r="{10*s}" fill="#2a1630"/>'
            f'<circle cx="{cx+60*s}" cy="{cy+6*s}" r="{10*s}" fill="#2a1630"/>'
            f'<circle cx="{cx-46*s}" cy="{cy+1*s}" r="{3.5*s}" fill="#fff"/>'
            f'<circle cx="{cx+64*s}" cy="{cy+1*s}" r="{3.5*s}" fill="#fff"/>')
    if mood == "worried":
        brows = (f'<path d="M{cx-85*s},{cy-40*s} L{cx-30*s},{cy-52*s}" {STROKE} fill="none"/>'
                 f'<path d="M{cx+85*s},{cy-40*s} L{cx+30*s},{cy-52*s}" {STROKE} fill="none"/>')
        mouth = f'<path d="M{cx-30*s},{cy+70*s} Q{cx},{cy+45*s} {cx+30*s},{cy+70*s}" {STROKE} fill="none"/>'
    elif mood == "happy":
        brows = ""
        mouth = f'<path d="M{cx-38*s},{cy+50*s} Q{cx},{cy+95*s} {cx+38*s},{cy+50*s} Z" fill="#7a1f3d" {STROKE}/>'
    elif mood == "shock":
        brows = (f'<path d="M{cx-85*s},{cy-50*s} Q{cx-55*s},{cy-70*s} {cx-28*s},{cy-52*s}" {STROKE} fill="none"/>'
                 f'<path d="M{cx+85*s},{cy-50*s} Q{cx+55*s},{cy-70*s} {cx+28*s},{cy-52*s}" {STROKE} fill="none"/>')
        mouth = f'<ellipse cx="{cx}" cy="{cy+68*s}" rx="{22*s}" ry="{28*s}" fill="#7a1f3d" {STROKE}/>'
    else:  # bored
        brows = ""
        mouth = f'<path d="M{cx-30*s},{cy+60*s} L{cx+30*s},{cy+60*s}" {STROKE} fill="none"/>'
    blush = (f'<ellipse cx="{cx-95*s}" cy="{cy+40*s}" rx="{20*s}" ry="{11*s}" fill="#ff5c8a" opacity=".45"/>'
             f'<ellipse cx="{cx+95*s}" cy="{cy+40*s}" rx="{20*s}" ry="{11*s}" fill="#ff5c8a" opacity=".45"/>')
    return eyes + brows + mouth + blush

def svg(body, w=900, h=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}</svg>'

STOMACH_PATH = ("M330,120 C330,60 420,60 420,120 L420,230 C520,210 700,260 720,430 "
                "C745,640 560,790 380,770 C250,755 175,690 160,610 C150,560 190,530 235,555 "
                "C270,575 290,620 350,630 C400,638 420,560 360,500 C320,460 330,330 330,230 Z")

def stomach(shield=False):
    acid_clip = '<clipPath id="sc"><path d="' + STOMACH_PATH + '"/></clipPath>'
    body = acid_clip
    body += f'<path d="{STOMACH_PATH}" fill="url(#pink)" {STROKE}/>'
    body += ('<g clip-path="url(#sc)"><path d="M100,560 Q260,520 420,560 T800,550 L800,900 L100,900 Z" fill="url(#acid)"/>'
             '<path d="M100,560 Q260,520 420,560 T800,550" fill="none" stroke="#f4ffb0" stroke-width="10" opacity=".8"/></g>')
    if shield:
        # protective lining: row of new cells along the inner wall
        cells = ""
        import math
        for i in range(13):
            t = i / 12
            x = 250 + t * 430
            y = 560 + 120 * math.sin(t * math.pi) + 40
            cells += f'<circle cx="{x}" cy="{y}" r="26" fill="#ffd1dc" {STROKE.replace("10","6")}/><circle cx="{x-7}" cy="{y-8}" r="7" fill="#fff" opacity=".8"/>'
        body += f'<g clip-path="url(#sc)">{cells}</g>'
    body += f'<path d="{STOMACH_PATH}" fill="none" {STROKE}/>'
    body += '<path d="M380,140 C380,120 395,110 405,125" fill="none" stroke="#fff" stroke-width="10" opacity=".6" stroke-linecap="round"/>'
    body += '<path d="M500,300 C580,300 650,360 665,430" fill="none" stroke="#fff" stroke-width="14" opacity=".45" stroke-linecap="round"/>'
    body += face(520, 410, 0.95, "happy" if shield else "worried")
    return svg(body)

def spine_guy():
    b = ""
    # ruler / door frame
    b += f'<rect x="600" y="40" width="130" height="830" rx="18" fill="#c98a4b" {STROKE}/>'
    for i in range(16):
        y = 80 + i * 50
        ln = 60 if i % 2 == 0 else 35
        b += f'<line x1="600" y1="{y}" x2="{600+ln}" y2="{y}" stroke="#2a1630" stroke-width="8" stroke-linecap="round"/>'
    # body
    b += f'<path d="M220,470 C220,390 470,390 470,470 L480,860 L210,860 Z" fill="url(#shirt)" {STROKE}/>'
    # neck + head
    b += f'<rect x="310" y="350" width="70" height="70" fill="url(#skin)" {STROKE}/>'
    b += f'<circle cx="345" cy="250" r="140" fill="url(#skin)" {STROKE}/>'
    b += f'<path d="M210,230 C200,110 330,70 420,110 C470,130 495,190 485,240 C440,180 330,200 260,170 C240,200 225,215 210,230 Z" fill="#3b2418" {STROKE}/>'
    b += face(345, 270, 0.85, "shock")
    # glowing spine
    b += '<rect x="318" y="440" width="54" height="420" rx="27" fill="#bff6ff" opacity=".35"/>'
    for i in range(8):
        y = 460 + i * 50
        b += f'<rect x="322" y="{y}" width="46" height="34" rx="10" fill="url(#bone)" stroke="#2a1630" stroke-width="6"/>'
        b += f'<rect x="326" y="{y+36}" width="38" height="10" rx="5" fill="#ff8fb0"/>'
    # height mark arrow at head top
    b += '<path d="M600,110 L520,110" stroke="#ffde3b" stroke-width="14" stroke-linecap="round"/>'
    b += '<path d="M540,90 L515,110 L540,130" fill="none" stroke="#ffde3b" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(b)

BRAIN_PATH = ("M150,420 C110,330 170,250 250,250 C260,180 350,150 410,190 C460,140 560,150 590,220 "
              "C670,220 720,300 690,370 C750,420 720,520 640,530 C620,600 520,620 470,580 "
              "C420,630 310,620 290,560 C200,580 130,510 150,420 Z")

def brain_battery():
    b = ""
    # battery
    b += f'<rect x="560" y="120" width="300" height="640" rx="40" fill="url(#bat)" {STROKE}/>'
    b += f'<rect x="650" y="80" width="120" height="50" rx="14" fill="#9aa0c0" {STROKE}/>'
    b += '<rect x="595" y="330" width="230" height="395" rx="22" fill="url(#energy)"/>'
    b += '<path d="M730,370 L660,520 L715,520 L690,660 L780,480 L725,480 L760,370 Z" fill="#fff8a0" stroke="#2a1630" stroke-width="8" stroke-linejoin="round"/>'
    b += '<rect x="580" y="150" width="30" height="580" rx="15" fill="#fff" opacity=".18"/>'
    # straw
    b += '<path d="M470,430 C520,380 560,420 600,420" fill="none" stroke="#2a1630" stroke-width="40" stroke-linecap="round"/>'
    b += '<path d="M470,430 C520,380 560,420 600,420" fill="none" stroke="#ff4f8b" stroke-width="24" stroke-linecap="round"/>'
    b += '<path d="M470,430 C520,380 560,420 600,420" fill="none" stroke="#fff" stroke-width="24" stroke-linecap="round" stroke-dasharray="20 28"/>'
    # brain (scaled down, left)
    b += '<g transform="translate(-60,140) scale(0.78)">'
    b += f'<path d="{BRAIN_PATH}" fill="url(#pink)" {STROKE}/>'
    for d in ["M260,300 C300,330 280,380 330,400", "M420,230 C400,290 460,310 440,370", "M560,270 C520,320 590,350 560,420",
              "M240,470 C300,450 330,500 380,480", "M500,480 C540,450 600,500 640,470", "M420,520 C430,560 470,560 480,590"]:
        b += f'<path d="{d}" fill="none" stroke="#c23a63" stroke-width="12" stroke-linecap="round" opacity=".7"/>'
    b += face(430, 400, 0.9, "happy")
    b += '</g>'
    return svg(b)

def bone(x, y, length, angle, scale=1.0):
    L = length; h = 30; r = 44; o = 34
    sw = 'stroke="#2a1630" stroke-width="9"'
    return (f'<g transform="translate({x},{y}) rotate({angle}) scale({scale})">'
            f'<circle cx="{-L/2}" cy="{-o}" r="{r}" fill="url(#bone)" {sw}/>'
            f'<circle cx="{-L/2}" cy="{o}" r="{r}" fill="url(#bone)" {sw}/>'
            f'<circle cx="{L/2}" cy="{-o}" r="{r}" fill="url(#bone)" {sw}/>'
            f'<circle cx="{L/2}" cy="{o}" r="{r}" fill="url(#bone)" {sw}/>'
            f'<rect x="{-L/2}" y="{-h}" width="{L}" height="{2*h}" fill="url(#bone)" {sw}/>'
            f'<rect x="{-L/2-10}" y="{-h+5}" width="{L+20}" height="{2*h-10}" fill="url(#bone)"/>'
            f'<line x1="{-L/2+20}" y1="{-h+14}" x2="{L/2-20}" y2="{-h+14}" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
            '</g>')

def bones():
    import random
    random.seed(7)
    b = ""
    # big adult bone in center
    b += bone(450, 450, 480, -30, 1.15)
    # face on big bone
    b += '<g transform="translate(450,450) rotate(-30)">' + face(0, 0, 0.42, "happy") + '</g>'
    return svg(b)

def small_bone():
    return svg(bone(150, 150, 130, -20, 0.8), 300, 300)

def tickle():
    b = ""
    # feather
    b += '<g transform="translate(660,560) rotate(-50) scale(.8)">'
    b += f'<path d="M0,-260 C120,-200 140,60 0,260 C-140,60 -120,-200 0,-260 Z" fill="#ffe35c" {STROKE}/>'
    for i in range(7):
        y = -180 + i * 55
        b += f'<path d="M0,{y} L{-70+i*4},{y+45}" stroke="#d9a700" stroke-width="7" stroke-linecap="round"/>'
        b += f'<path d="M0,{y} L{70-i*4},{y+45}" stroke="#d9a700" stroke-width="7" stroke-linecap="round"/>'
    b += '<path d="M0,-240 L0,330" stroke="#2a1630" stroke-width="10" stroke-linecap="round"/>'
    b += '</g>'
    # bored round character
    b += f'<circle cx="330" cy="560" r="230" fill="#7ad7ff" {STROKE}/>'
    b += '<path d="M200,400 C240,360 300,350 340,360" stroke="#fff" stroke-width="16" fill="none" opacity=".5" stroke-linecap="round"/>'
    b += face(330, 560, 1.1, "bored")
    # half-closed eyelids for bored look
    b += f'<path d="M245,545 L325,545 L325,520 C300,505 265,505 245,520 Z" fill="#7ad7ff" stroke="#2a1630" stroke-width="8"/>'
    b += f'<path d="M345,545 L425,545 L425,520 C400,505 365,505 345,520 Z" fill="#7ad7ff" stroke="#2a1630" stroke-width="8"/>'
    return svg(b)

def brain_block():
    b = '<g transform="translate(40,60) scale(0.9)">'
    b += f'<path d="{BRAIN_PATH}" fill="url(#pink)" {STROKE}/>'
    for d in ["M260,300 C300,330 280,380 330,400", "M420,230 C400,290 460,310 440,370", "M560,270 C520,320 590,350 560,420",
              "M240,470 C300,450 330,500 380,480", "M500,480 C540,450 600,500 640,470"]:
        b += f'<path d="{d}" fill="none" stroke="#c23a63" stroke-width="12" stroke-linecap="round" opacity=".7"/>'
    b += face(430, 400, 0.9, "happy")
    b += '</g>'
    # stop sign
    b += '<g transform="translate(700,170)">'
    import math
    pts = " ".join(f"{120*math.cos(math.radians(22.5+45*i)):.1f},{120*math.sin(math.radians(22.5+45*i)):.1f}" for i in range(8))
    b += f'<polygon points="{pts}" fill="#ff3b3b" {STROKE}/>'
    b += '<path d="M-50,-50 L50,50 M50,-50 L-50,50" stroke="#fff" stroke-width="26" stroke-linecap="round"/>'
    b += '</g>'
    return svg(b)

def eye():
    b = ""
    b += f'<path d="M60,450 C220,180 680,180 840,450 C680,720 220,720 60,450 Z" fill="#fff" {STROKE}/>'
    b += '<clipPath id="ec"><path d="M60,450 C220,180 680,180 840,450 C680,720 220,720 60,450 Z"/></clipPath>'
    b += '<g clip-path="url(#ec)">'
    b += '<circle cx="450" cy="450" r="200" fill="url(#iris)" stroke="#0b2b2a" stroke-width="10"/>'
    import math
    for i in range(28):
        a = i * 2 * math.pi / 28
        b += f'<line x1="{450+95*math.cos(a):.1f}" y1="{450+95*math.sin(a):.1f}" x2="{450+185*math.cos(a):.1f}" y2="{450+185*math.sin(a):.1f}" stroke="#8ff5d8" stroke-width="5" opacity=".55"/>'
    b += '<circle cx="450" cy="450" r="88" fill="#081414"/>'
    b += '<ellipse cx="385" cy="380" rx="55" ry="38" fill="#fff" opacity=".9"/>'
    b += '<circle cx="510" cy="520" r="18" fill="#fff" opacity=".7"/>'
    # cornea dome highlight
    b += '<path d="M260,450 C260,300 640,300 640,450" fill="none" stroke="#bdf7ff" stroke-width="14" opacity=".6"/>'
    b += '</g>'
    # lashes
    for i in range(9):
        t = i / 8
        x = 140 + t * 620
        y = 450 - 260 * math.sin(t * math.pi) * 0.92 + 10
        ang = -90 + (t - 0.5) * 80
        dx = 55 * math.cos(math.radians(ang)); dy = 55 * math.sin(math.radians(ang))
        b += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{y+dy:.1f}" stroke="#2a1630" stroke-width="12" stroke-linecap="round"/>'
    return svg(b)

def o2():
    b = '<circle cx="60" cy="60" r="52" fill="#d6fbff" fill-opacity=".85" stroke="#2a1630" stroke-width="7"/>'
    b += '<circle cx="42" cy="42" r="12" fill="#fff"/>'
    b += '<text x="60" y="75" font-family="Montserrat" font-weight="900" font-size="40" text-anchor="middle" fill="#1773c9">O₂</text>'
    return svg(b, 120, 120)

def logo():
    b = '<circle cx="450" cy="450" r="400" fill="#ffde3b" stroke="#2a1630" stroke-width="16"/>'
    b += '<g transform="translate(20,40) scale(0.95)">'
    b += f'<path d="{BRAIN_PATH}" fill="url(#pink)" {STROKE}/>'
    for d in ["M260,300 C300,330 280,380 330,400", "M420,230 C400,290 460,310 440,370", "M560,270 C520,320 590,350 560,420",
              "M240,470 C300,450 330,500 380,480", "M500,480 C540,450 600,500 640,470"]:
        b += f'<path d="{d}" fill="none" stroke="#c23a63" stroke-width="12" stroke-linecap="round" opacity=".7"/>'
    b += face(430, 400, 0.9, "shock")
    b += '</g>'
    return svg(b)

ART = {
    "stomach": stomach(False), "stomach_shield": stomach(True), "spine": spine_guy(),
    "brain_battery": brain_battery(), "bone_big": bones(), "bone_small": small_bone(),
    "tickle": tickle(), "brain_block": brain_block(), "eye": eye(), "o2": o2(), "logo": logo(),
}

if __name__ == "__main__":
    for name, s in ART.items():
        p = f"{OUT}/{name}.svg"
        open(p, "w").write(s)
        subprocess.run(["rsvg-convert", "-z", "1.2" if name not in ("o2", "bone_small") else "1.5", p, "-o", f"{OUT}/{name}.png"], check=True)
    print("ok")
