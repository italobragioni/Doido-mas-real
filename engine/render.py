"""Doido, Mas Real — motor de render de Shorts.

Uso:
    python3 engine/render.py videos/<pasta>

A pasta precisa ter:
    spec.json   roteiro + cenas (ver ROTINA.md)
    voz.mp3     narração do ElevenLabs
    art/*.svg   ilustrações desenhadas para este vídeo (opcional; também usa art_lib/)

Gera na mesma pasta: <slug>.mp4 (1080x1920) e capa.jpg (1280x720).
"""
import json, math, os, random, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
YELLOW = (255, 222, 59)
INK = (24, 12, 30)
WHITE = (255, 255, 255)
COLORS = {"yellow": YELLOW, "white": WHITE, "red": (255, 60, 70), "green": (90, 220, 120), "blue": (80, 180, 255)}

_fonts = {}
def font(size, weight=b"Black"):
    key = (size, weight)
    if key not in _fonts:
        f = ImageFont.truetype(FONT, max(8, int(size)))
        f.set_variation_by_name(weight)
        _fonts[key] = f
    return _fonts[key]

# ---------------------------------------------------------------- art
class Art:
    def __init__(self, folder):
        self.dirs = [os.path.join(folder, "art"), os.path.join(ROOT, "art_lib")]
        self.cache = {}
        self.png_dir = os.path.join(folder, "_png"); os.makedirs(self.png_dir, exist_ok=True)

    def get(self, name):
        if name in self.cache:
            return self.cache[name]
        for d in self.dirs:
            svg = os.path.join(d, name + ".svg")
            if os.path.exists(svg):
                png = os.path.join(self.png_dir, name + ".png")
                subprocess.run(["rsvg-convert", "-w", "1100", "--keep-aspect-ratio", svg, "-o", png], check=True)
                im = Image.open(png).convert("RGBA")
                bbox = im.getchannel("A").getbbox()
                if bbox: im = im.crop(bbox)
                self.cache[name] = im
                return im
        raise FileNotFoundError(f"arte '{name}' não encontrada (procure em art/ ou art_lib/)")

# ---------------------------------------------------------------- timing
def speech_intervals(audio):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", audio, "-af", "silencedetect=noise=-35dB:d=0.15", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", audio],
                               capture_output=True, text=True).stdout.strip())
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
    sil = list(zip(starts, ends + [dur] * (len(starts) - len(ends))))
    iv, t = [], 0.0
    for a, b in sil:
        if a > t + 0.05: iv.append((t, a))
        t = b
    if dur > t + 0.05: iv.append((t, dur))
    return iv, dur

def split_sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]

def align(text, audio):
    """Tempo de cada palavra: distribui o texto proporcionalmente sobre os trechos com fala."""
    iv, dur = speech_intervals(audio)
    total = sum(b - a for a, b in iv)
    sents = split_sentences(text)
    words = []  # [word, sentence_idx, start, end]
    weights = []
    for si, s in enumerate(sents):
        for w in s.split():
            words.append([w, si, 0, 0]); weights.append(len(w.strip(",.!?")) + 2)
    cum = np.concatenate([[0], np.cumsum(weights)]) / sum(weights)
    def to_time(f):
        pos = f * total
        for a, b in iv:
            if pos <= (b - a) + 1e-9:
                return a + pos
            pos -= (b - a)
        return iv[-1][1]
    for i, w in enumerate(words):
        w[2] = to_time(cum[i]); w[3] = to_time(cum[i + 1])
    sent_start = {}
    for w in words:
        sent_start.setdefault(w[1], w[2])
    return words, sent_start, dur

def build_groups(words):
    groups = []
    by_sent = {}
    for w in words: by_sent.setdefault(w[1], []).append(w)
    for si in sorted(by_sent):
        ws = [[w[0].strip(",.!?").upper(), w[2], w[3]] for w in by_sent[si]]
        for k in range(0, len(ws), 3):
            g = ws[k:k + 3]
            end = ws[k + 3][1] if k + 3 < len(ws) else g[-1][2] + 0.15
            groups.append((g[0][1], end, g))
    return groups

# ---------------------------------------------------------------- drawing helpers
def ease_back(x):
    x = max(0.0, min(1.0, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def ease_out(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def make_rays():
    s = 2400
    im = Image.new("L", (s, s), 0); d = ImageDraw.Draw(im); c = s / 2
    for i in range(18):
        a0 = math.radians(i * 20); a1 = math.radians(i * 20 + 9)
        d.polygon([(c, c), (c + s * math.cos(a0), c + s * math.sin(a0)), (c + s * math.cos(a1), c + s * math.sin(a1))], fill=38)
    yy, xx = np.mgrid[0:s, 0:s]
    r = np.sqrt((xx - c) ** 2 + (yy - c) ** 2) / (s / 2)
    return Image.fromarray((np.array(im, dtype=np.float32) * np.clip(1.2 - r, 0, 1)).astype(np.uint8), "L")

RAYS = make_rays()
random.seed(3)
PARTICLES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(4, 12), random.uniform(20, 60)) for _ in range(40)]
_grad = {}
def bg_frame(c1, c2, t, cy=880):
    key = (tuple(c1), tuple(c2))
    if key not in _grad:
        y = np.linspace(0, 1, H)[:, None]
        arr = np.array(c1)[None, None, :] * (1 - y[..., None]) + np.array(c2)[None, None, :] * y[..., None]
        _grad[key] = Image.fromarray(np.broadcast_to(arr, (H, W, 3)).astype(np.uint8).copy()).convert("RGBA")
    fr = _grad[key].copy()
    r = RAYS.rotate(t * 8, resample=Image.BILINEAR).crop((1200 - 540, 1200 - cy, 1200 - 540 + W, 1200 - cy + H))
    white = Image.new("RGBA", (W, H), (255, 255, 255, 0)); white.putalpha(r); fr.alpha_composite(white)
    d = ImageDraw.Draw(fr)
    for x, y, rr, sp in PARTICLES:
        yy = (y - t * sp) % H
        d.ellipse((x - rr, yy - rr, x + rr, yy + rr), fill=(255, 255, 255, 70))
    return fr

def paste(frame, im, cx, cy, size, scale=1.0, rot=0.0, alpha=1.0, shadow=True):
    s = size * scale
    if s < 2: return
    ratio = s / max(im.size)
    im2 = im.resize((max(1, int(im.size[0] * ratio)), max(1, int(im.size[1] * ratio))), Image.BILINEAR)
    if rot: im2 = im2.rotate(rot, resample=Image.BILINEAR, expand=True)
    if alpha < 1:
        im2 = im2.copy(); im2.putalpha(im2.getchannel("A").point(lambda v: int(v * alpha)))
    x, y = int(cx - im2.size[0] / 2), int(cy - im2.size[1] / 2)
    layers = []
    if shadow:
        sh = Image.new("RGBA", im2.size, (0, 0, 0, 0)); sh.putalpha(im2.getchannel("A").point(lambda v: int(v * 0.35)))
        layers.append((sh, x + 14, y + 22))
    layers.append((im2, x, y))
    for L, lx, ly in layers:
        cx0, cy0 = max(0, -lx), max(0, -ly)
        if cx0 >= L.size[0] or cy0 >= L.size[1]: continue
        frame.alpha_composite(L.crop((cx0, cy0, L.size[0], L.size[1])), (max(lx, 0), max(ly, 0)))

def pill(frame, cx, cy, txt, size=52, bg=YELLOW, fg=INK, scale=1.0):
    if scale <= 0.02: return
    f = font(size)
    l, t, r, b = ImageDraw.Draw(frame).textbbox((0, 0), txt, font=f)
    w, h = (r - l) + 72, (b - t) + 36
    layer = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((10, 14, w + 10, h + 14), radius=h // 2, fill=(0, 0, 0, 110))
    ld.rounded_rectangle((10, 10, w + 10, h + 10), radius=h // 2, fill=bg, outline=INK, width=7)
    ld.text((10 + w / 2, 10 + h / 2), txt, font=f, fill=fg, anchor="mm")
    if w + 20 > 1040:  # never wider than the frame
        k = 1040 / (w + 20); layer = layer.resize((int(layer.size[0] * k), int(layer.size[1] * k)), Image.LANCZOS)
    if scale != 1.0:
        layer = layer.resize((max(1, int(layer.size[0] * scale)), max(1, int(layer.size[1] * scale))), Image.BILINEAR)
    frame.alpha_composite(layer, (int(cx - layer.size[0] / 2), int(cy - layer.size[1] / 2)))

def fit_text(d, txt, size, maxw, stroke=12):
    while size > 30:
        if d.textbbox((0, 0), txt, font=font(size), stroke_width=stroke)[2] <= maxw: break
        size -= 4
    return size

def big_text(frame, xy, txt, size, fill=WHITE, stroke=14, scale=1.0):
    if scale <= 0.02: return
    d = ImageDraw.Draw(frame)
    size = fit_text(d, txt, size, 1010, stroke)
    d.text(xy, txt, font=font(size * scale), fill=fill, stroke_width=stroke, stroke_fill=INK, anchor="mm")

def captions(frame, t, groups):
    for (a, b, g) in groups:
        if not (a <= t < b): continue
        d = ImageDraw.Draw(frame)
        widths = [d.textbbox((0, 0), w, font=font(96), stroke_width=14)[2] for w, _, _ in g]
        space = 26
        lines = [[]]; cur = 0
        for i, wd in enumerate(widths):
            add = wd + (space if lines[-1] else 0)
            if lines[-1] and cur + add > 1000: lines.append([i]); cur = wd
            else: lines[-1].append(i); cur += add
        y0 = 1470 - (len(lines) - 1) * 60
        for li, line in enumerate(lines):
            lw = sum(widths[i] for i in line) + space * (len(line) - 1)
            x = W / 2 - lw / 2
            for i in line:
                w, s, e = g[i]
                active = s <= t < e or (i == len(g) - 1 and t >= e)
                pop = 1 + 0.12 * (1 - ease_out((t - s) / 0.12)) if active else 1.0
                sz = 96 * pop
                if widths[i] > 1000: sz *= 1000 / widths[i]
                d.text((x + widths[i] / 2, y0 + li * 120), w, font=font(sz), fill=YELLOW if active else WHITE,
                       stroke_width=14, stroke_fill=INK, anchor="mm")
                x += widths[i] + space
        return

# ---------------------------------------------------------------- scene drawing
def draw_scene(fr, sc, lt, gt, art, sent_start, scene_t0):
    kind = sc.get("type", "fact")
    def at(si, delay=0.0):  # local time when sentence si starts
        return sent_start.get(si, 0) - scene_t0 + delay

    if kind == "hook":
        for i, ln in enumerate(sc.get("hook_title", [])):
            k = ease_back((lt - i * 0.12) / 0.4)
            big_text(fr, (540, 250 + i * 110), ln, 92, fill=YELLOW if i == len(sc["hook_title"]) - 1 else WHITE, scale=k)
    elif kind == "fact":
        k = ease_back(lt / 0.35)
        if sc.get("num"): pill(fr, 540, 250, sc["num"], 64, scale=k)
        if sc.get("title") and k > 0.2: big_text(fr, (540, 370), sc["title"], 70, stroke=12)

    # main art (optionally swapped to art2 at a sentence)
    name, t_in = sc.get("art"), 0.0
    if sc.get("art2") and lt >= at(sc["art2"]["at_sentence"], sc["art2"].get("delay", 0)):
        name, t_in = sc["art2"]["name"], at(sc["art2"]["at_sentence"], sc["art2"].get("delay", 0))
    if name:
        anim = sc.get("anim", "float")
        cx, cy = 540, sc.get("art_y", 900 if kind != "outro" else 760)
        size = sc.get("art_size", 700 if kind != "outro" else 600)
        rot = 0
        if anim == "shake": cx += 6 * math.sin(lt * 40) if lt < 1.2 else 3 * math.sin(lt * 20)
        elif anim == "wiggle": rot = 3 * math.sin(lt * 18)
        elif anim == "spin": rot = (lt * 40) % 360
        elif anim == "pulse": size *= 1 + 0.04 * math.sin(lt * 6)
        if anim != "pulse": cy += 12 * math.sin(lt * 2)
        if kind == "outro": rot = 4 * math.sin(lt * 2)
        paste(fr, art.get(name), cx, cy, size, ease_back((lt - t_in) / 0.4), rot)

    # floating small sprites around the art
    for sp in sc.get("sprites", []):
        t0 = at(sp["at_sentence"], sp.get("delay", 0)) if "at_sentence" in sp else 0
        if lt < t0: continue
        n = sp.get("count", 6)
        for i in range(n):
            if sp.get("mode", "orbit") == "orbit":
                a = i / n * 2 * math.pi + (lt - t0) * 0.6
                x = 540 + 420 * math.cos(a); y = 880 + 380 * math.sin(a)
                al = 1.0
            else:  # rise
                ph = ((lt - t0) * 0.5 + i / n) % 1
                x = 200 + (i * 137) % 680; y = 1250 - ph * 800
                al = math.sin(ph * math.pi)
            paste(fr, art.get(sp["name"]), x, y, sp.get("size", 140), ease_back((lt - t0 - 0.05 * i) / 0.35), alpha=al)

    for p in sc.get("pills", []):
        t0 = at(p["at_sentence"], p.get("delay", 0)) if "at_sentence" in p else p.get("at", 0.6)
        col = COLORS.get(p.get("color", "yellow"), YELLOW)
        fg = WHITE if p.get("color") in ("red", "blue", "green") else INK
        pill(fr, 540, p.get("y", 1260), p["text"], p.get("size", 52), bg=col, fg=fg, scale=ease_back((lt - t0) / 0.35))

    if sc.get("counter"):
        c = sc["counter"]
        t0 = at(c["at_sentence"], c.get("delay", 0)) if "at_sentence" in c else 0
        t1 = at(c["to_sentence"], c.get("to_delay", 0)) if "to_sentence" in c else t0 + 1
        v = c["from"] if lt < t1 else c["from"] + (c["to"] - c["from"]) * ease_out((lt - t1) / 1.4)
        txt = c.get("fmt", "{}").format(int(round(v)))
        big_text(fr, (540, c.get("y", 1225)), txt, 140, fill=YELLOW if lt >= t1 + 1.4 else WHITE, scale=ease_back((lt - t0) / 0.35))

    if kind == "outro":
        big_text(fr, (540, 1170), "DOIDO, MAS REAL", 96, fill=YELLOW, scale=ease_back((lt - 0.2) / 0.4))
        if lt > 1.3:
            pill(fr, 540, 1300, sc.get("cta", "SEGUE PRA PARTE 2  >>"), 56, bg=(255, 40, 60), fg=WHITE,
                 scale=ease_back((lt - 1.3) / 0.35) * (1 + 0.04 * math.sin(lt * 8)))

PALETTE = [((60, 20, 90), (20, 8, 40)), ((120, 30, 80), (40, 10, 50)), ((20, 120, 170), (10, 40, 90)),
           ((40, 40, 140), (15, 15, 60)), ((20, 90, 110), (8, 30, 45)), ((220, 160, 20), (150, 70, 10)),
           ((20, 130, 160), (10, 45, 80)), ((30, 140, 90), (10, 50, 35)), ((190, 70, 30), (80, 20, 10)),
           ((200, 40, 90), (70, 10, 50))]

# ---------------------------------------------------------------- audio
def music_bed(path, dur, seed):
    sr = 44100; n = int(sr * (dur + 0.5)); mix = np.zeros(n)
    rng = np.random.default_rng(seed)
    progs = [[[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]],
             [[57, 60, 64, 69], [53, 57, 60, 65], [60, 64, 67, 72], [55, 59, 62, 67]],
             [[62, 65, 69, 74], [58, 62, 65, 70], [60, 64, 67, 72], [57, 60, 64, 69]]]
    chords = progs[seed % len(progs)]
    bpm = 104 + seed % 20; step = 60 / bpm / 2
    def pluck(f, d):
        tt = np.arange(int(sr * d)) / sr
        return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 6)
    k, t = 0, 0.0
    while t < dur:
        ch = chords[(k // 8) % 4]; note = ch[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
        i = int(t * sr)
        s = pluck(440 * 2 ** ((note - 69) / 12), 0.5); e = min(n, i + len(s)); mix[i:e] += 0.10 * s[:e - i]
        if k % 8 == 0:
            b = pluck(440 * 2 ** ((ch[0] - 81) / 12), 1.0) * 0.9; e = min(n, i + len(b)); mix[i:e] += 0.12 * b[:e - i]
        if k % 2 == 0:
            hl = int(sr * 0.03); h = rng.standard_normal(hl) * np.exp(-np.arange(hl) / sr * 150)
            e = min(n, i + hl); mix[i:e] += 0.02 * h[:e - i]
        k += 1; t += step
    return mix

def pops(starts, dur):
    sr = 44100; out = np.zeros(int(sr * (dur + 0.5)))
    for st in starts:
        tt = np.arange(int(sr * 0.18)) / sr
        p = np.sin(2 * np.pi * np.cumsum(np.maximum(900 - 3000 * tt, 200)) / sr) * np.exp(-tt * 25)
        i = int(st * sr); out[i:i + len(tt)] += 0.35 * (p + np.random.randn(len(tt)) * np.exp(-tt * 30) * 0.3)
    return out

def write_wav(path, x):
    x = np.clip(x / (np.max(np.abs(x)) + 1e-9) * 0.6, -1, 1)
    with wave.open(path, "wb") as wv:
        wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(44100); wv.writeframes((x * 32767).astype(np.int16).tobytes())

# ---------------------------------------------------------------- thumbnail
def thumbnail(spec, art, out):
    th = spec.get("thumb", {})
    Wt, Ht = 1280, 720
    c1, c2 = th.get("bg", [(90, 20, 120), (20, 8, 40)])
    y = np.linspace(0, 1, Ht)[:, None]
    arr = np.array(c1)[None, None, :] * (1 - y[..., None]) + np.array(c2)[None, None, :] * y[..., None]
    im = Image.fromarray(np.broadcast_to(arr, (Ht, Wt, 3)).astype(np.uint8).copy()).convert("RGBA")
    r = RAYS.crop((1200 - 320, 1200 - 360, 1200 - 320 + Wt, 1200 - 360 + Ht))
    wl = Image.new("RGBA", (Wt, Ht), (255, 255, 255, 0)); wl.putalpha(r.point(lambda v: v * 2)); im.alpha_composite(wl)
    arts = th.get("arts", [])
    spots = [(300, 430, 560, 5), (1030, 470, 440, -6)]
    for nm, (x, yy, s, rot) in zip(arts, spots):
        paste(im, art.get(nm), x, yy, s, 1.0, rot)
    d = ImageDraw.Draw(im)
    s1 = fit_text(d, th.get("line1", ""), 96, 760, 14)
    d.text((660, 150), th.get("line1", ""), font=font(s1), fill=WHITE, stroke_width=14, stroke_fill=INK, anchor="mm")
    s2 = fit_text(d, th.get("line2", ""), 130, 820, 16)
    d.text((660, 275), th.get("line2", ""), font=font(s2), fill=YELLOW, stroke_width=16, stroke_fill=INK, anchor="mm")
    if th.get("pill"): pill(im, 660, 625, th["pill"], 46, bg=(255, 40, 60), fg=WHITE)
    im.convert("RGB").save(out, quality=92)

# ---------------------------------------------------------------- main
def main(folder, preview=False, reuse=False):
    folder = os.path.abspath(folder)
    spec = json.load(open(os.path.join(folder, "spec.json")))
    voz = os.path.join(folder, "voz.mp3")
    art = Art(folder)
    words, sent_start, dur = align(spec["narration"], voz)
    groups = build_groups(words)
    scenes = spec["scenes"]
    starts = [0.0 if i == 0 else sent_start[sc["from_sentence"]] - 0.05 for i, sc in enumerate(scenes)]
    ends = starts[1:] + [dur + 0.6]
    for i, sc in enumerate(scenes):
        if "bg" not in sc: sc["bg"] = PALETTE[i % len(PALETTE)] if sc.get("type") != "outro" else PALETTE[-1]
        if sc.get("type") == "hook" and "hook_title" not in sc: sc["hook_title"] = spec.get("hook_title", [])

    def frame(i, lt):
        sc = scenes[i]; gt = starts[i] + lt
        fr = bg_frame(sc["bg"][0], sc["bg"][1], gt)
        draw_scene(fr, sc, lt, gt, art, sent_start, starts[i])
        captions(fr, gt, groups)
        d = ImageDraw.Draw(fr)
        d.text((540, 130), "@doido.masreal", font=font(40, b"ExtraBold"), fill=(255, 255, 255, 200), anchor="mm",
               stroke_width=5, stroke_fill=(0, 0, 0, 120))
        if lt < 0.08 and i > 0:
            fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - lt / 0.08)))))
        return fr.convert("RGB")

    if preview:
        ims = [frame(i, min(ends[i] - starts[i] - 0.1, 2.5)) for i in range(len(scenes))]
        cols = 4; rows = math.ceil(len(ims) / cols)
        sheet = Image.new("RGB", (cols * W // 3, rows * H // 3))
        for k, im in enumerate(ims):
            sheet.paste(im.resize((W // 3, H // 3)), ((k % cols) * W // 3, (k // cols) * H // 3))
        sheet.save(os.path.join(folder, "preview.png"))
        thumbnail(spec, art, os.path.join(folder, "capa.jpg"))
        print("preview.png + capa.jpg"); return

    sdir = os.path.join(folder, "_scenes"); os.makedirs(sdir, exist_ok=True)
    listing = []
    for i in range(len(scenes)):
        n = int(round((ends[i] - starts[i]) * FPS))
        tmp, fin = os.path.join(sdir, f"s{i:02d}.tmp.mp4"), os.path.join(sdir, f"s{i:02d}.mp4")
        if reuse and os.path.exists(fin):
            listing.append(f"file '{fin}'"); continue
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                              "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for k in range(n):
            p.stdin.write(frame(i, k / FPS).tobytes())
        p.stdin.close(); p.wait()
        if p.returncode != 0: sys.exit(f"falha na cena {i}")
        os.replace(tmp, fin); listing.append(f"file '{fin}'"); print(f"cena {i+1}/{len(scenes)}", flush=True)
    open(os.path.join(sdir, "list.txt"), "w").write("\n".join(listing) + "\n")
    mudo = os.path.join(sdir, "mudo.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(sdir, "list.txt"), "-c", "copy", mudo], check=True)
    seed = sum(map(ord, spec.get("slug", "x")))
    bed = music_bed(None, dur + 0.6, seed); fx = pops(starts[1:], dur + 0.6)
    m = min(len(bed), len(fx)); write_wav(os.path.join(sdir, "bed.wav"), bed[:m] + fx[:m])
    out = os.path.join(folder, spec["slug"] + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mudo, "-i", voz, "-i", os.path.join(sdir, "bed.wav"),
                    "-filter_complex", "[2:a]volume=0.22[b];[1:a][b]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", out], check=True)
    thumbnail(spec, art, os.path.join(folder, "capa.jpg"))
    print("OK", out, f"{dur:.1f}s")

if __name__ == "__main__":
    main(sys.argv[1], preview="--preview" in sys.argv, reuse="--reuse" in sys.argv)
