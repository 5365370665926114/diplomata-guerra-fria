import math, json, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2                      # supersampling (renders 3840x2160, delivers 1920x1080)
W, H = 1920, 1080
NAVY = (4, 9, 22)
CY = (70, 225, 255)
BL = (70, 140, 255)
WH = (238, 244, 255)
YE = (255, 206, 64)
RD = (255, 72, 84)
GR = (110, 135, 170)
DK = (28, 48, 84)

FD = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
_fc = {}
def F(size, w='Regular'):
    k = (size, w)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD % w, int(size * S))
    return _fc[k]
def FS(size, w='Bold'):
    return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf' % w, int(size * S))

def dim(c, k):
    return tuple(int(v * k) for v in c)

POSES = {i: Image.open('/home/claude/work/poses/pose%02d.png' % i).convert('RGBA') for i in range(1, 11)}

# ---------------------------------------------------------------- geography
_geo = None
def geo():
    global _geo
    if _geo is None:
        d = json.load(open('/home/claude/work/world.geojson'))
        _geo = {}
        for f in d['features']:
            g = f['geometry']
            polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
            _geo[f['id']] = [np.array(p[0]) for p in polys]
    return _geo

class Proj:
    def __init__(s, lon0, lon1, lat0, lat1, box):
        x, y, w, h = box
        cosm = math.cos(math.radians((lat0 + lat1) / 2))
        sc = min(w / ((lon1 - lon0) * cosm), h / (lat1 - lat0))
        s.sx = sc * cosm
        s.sy = sc
        pw, ph = (lon1 - lon0) * s.sx, (lat1 - lat0) * s.sy
        s.ox = x + (w - pw) / 2
        s.oy = y + (h - ph) / 2
        s.lon0, s.lat1 = lon0, lat1
    def __call__(s, lon, lat):
        return (s.ox + (lon - s.lon0) * s.sx, s.oy + (s.lat1 - lat) * s.sy)

def gc_circle(lon, lat, km, n=180):
    pts = []
    la1, lo1 = math.radians(lat), math.radians(lon)
    d = km / 6371.0
    for i in range(n + 1):
        b = 2 * math.pi * i / n
        la2 = math.asin(math.sin(la1) * math.cos(d) + math.cos(la1) * math.sin(d) * math.cos(b))
        lo2 = lo1 + math.atan2(math.sin(b) * math.sin(d) * math.cos(la1), math.cos(d) - math.sin(la1) * math.sin(la2))
        pts.append((math.degrees(lo2), math.degrees(la2)))
    return pts

# ---------------------------------------------------------------- scene
class Scene:
    def __init__(s, glow=((960, 540, 900, (14, 40, 100)),), grid=True, seed=1, vign=True):
        s.W, s.H = W * S, H * S
        yy, xx = np.mgrid[0:s.H:4, 0:s.W:4]
        base = np.zeros((yy.shape[0], yy.shape[1], 3), np.float32) + np.array(NAVY, np.float32)
        for gx, gy, gr, gc in glow:
            d = np.sqrt((xx - gx * S) ** 2 + (yy - gy * S) ** 2) / (gr * S)
            a = np.clip(1 - d, 0, 1) ** 2
            base += a[..., None] * np.array(gc, np.float32)
        small = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        s.base = small.resize((s.W, s.H), Image.BICUBIC)
        s.bd = ImageDraw.Draw(s.base, 'RGBA')
        if grid:
            step = 60
            for x in range(0, W + 1, step):
                s.bd.line([(x * S, 0), (x * S, s.H)], fill=(60, 110, 200, 14), width=S)
            for y in range(0, H + 1, step):
                s.bd.line([(0, y * S), (s.W, y * S)], fill=(60, 110, 200, 14), width=S)
        rnd = random.Random(seed)
        for _ in range(120):  # dust / stars
            x, y = rnd.randint(0, W), rnd.randint(0, H)
            a = rnd.randint(25, 90)
            s.bd.ellipse([x * S - S, y * S - S, x * S + S, y * S + S], fill=(150, 190, 255, a))
        s.neon = Image.new('RGB', (s.W, s.H), (0, 0, 0))
        s.nd = ImageDraw.Draw(s.neon)
        s.top = Image.new('RGB', (s.W, s.H), (0, 0, 0))
        s.td = ImageDraw.Draw(s.top)
        s.vign = vign
        s.extra = []

    # --- drawing on neon layer (glow) ---------------------------------
    def P(s, pts):
        return [(x * S, y * S) for x, y in pts]
    def line(s, pts, c=WH, w=3, dash=None, layer='n'):
        d = s.nd if layer == 'n' else s.td
        if dash:
            on, off = dash
            for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
                L = math.hypot(x1 - x0, y1 - y0)
                if L == 0: continue
                t = 0
                while t < L:
                    t2 = min(t + on, L)
                    d.line([((x0 + (x1 - x0) * t / L) * S, (y0 + (y1 - y0) * t / L) * S),
                            ((x0 + (x1 - x0) * t2 / L) * S, (y0 + (y1 - y0) * t2 / L) * S)], fill=c, width=int(w * S))
                    t += on + off
        else:
            d.line(s.P(pts), fill=c, width=int(w * S), joint='curve')
    def rect(s, x0, y0, x1, y1, c=WH, w=3, r=0, fill=None):
        if r:
            s.nd.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, outline=c, width=int(w * S), fill=fill)
        else:
            s.nd.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], outline=c, width=int(w * S), fill=fill)
    def circle(s, cx, cy, r, c=WH, w=3, fill=None):
        s.nd.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], outline=c, width=int(w * S), fill=fill)
    def dot(s, cx, cy, r, c=WH):
        s.circle(cx, cy, r, c, 1, fill=c)
    def arc(s, cx, cy, r, a0, a1, c=WH, w=3):
        s.nd.arc([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], a0, a1, fill=c, width=int(w * S))
    def poly(s, pts, c=WH, w=3, closed=True, fill=None):
        if fill is not None:
            s.nd.polygon(s.P(pts), fill=fill)
        pp = pts + [pts[0]] if closed else pts
        s.line(pp, c, w)
    def arrow(s, p0, p1, c=WH, w=3, head=16, dash=None):
        s.line([p0, p1], c, w, dash)
        a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        for da in (2.6, -2.6):
            s.line([p1, (p1[0] + head * math.cos(a + da), p1[1] + head * math.sin(a + da))], c, w)
    def text(s, x, y, t, size=28, c=WH, w='Regular', anchor='la', glow=True, ls=0):
        d = s.nd if glow else s.td
        f = F(size, w)
        if ls:
            tw = sum(d.textlength(ch, font=f) + ls * S for ch in t) - ls * S
            ox = x * S - (tw / 2 if anchor[0] == 'm' else tw if anchor[0] == 'r' else 0)
            for ch in t:
                d.text((ox, y * S), ch, font=f, fill=c, anchor='l' + anchor[1])
                ox += d.textlength(ch, font=f) + ls * S
        else:
            d.text((x * S, y * S), t, font=f, fill=c, anchor=anchor)
    def para(s, x, y, t, width, size=26, c=WH, w='Regular', lh=1.35, anchor='l', glow=False):
        f = F(size, w)
        words, lines, cur = t.split(), [], ''
        for wd in words:
            tt = (cur + ' ' + wd).strip()
            if s.nd.textlength(tt, font=f) / S <= width:
                cur = tt
            else:
                lines.append(cur); cur = wd
        lines.append(cur)
        for i, ln in enumerate(lines):
            s.text(x, y + i * size * lh, ln, size, c, w, anchor + 'a', glow)
        return len(lines) * size * lh
    def caption(s, t, y=985, size=40):
        s.panel(0, y - 22, W, y + 60, fill=(2, 5, 14, 150), r=0)
        s.text(W / 2, y, t, size, WH, 'ExtraBold', 'ma', glow=False)

    # --- base layer (panels, fills) -------------------------------------
    def panel(s, x0, y0, x1, y1, fill=(9, 22, 50, 215), r=16, line=None, w=2):
        s.bd.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, fill=fill,
                               outline=line, width=int(w * S) if line else 0)
    def fillpoly(s, pts, fill):
        s.bd.polygon(s.P(pts), fill=fill)

    # --- maps ---------------------------------------------------------
    def countries(s, pr, fills=None, ol=(40, 85, 150), ow=1.3, only=None, base_fill=(10, 24, 54, 255), clip=None):
        fills = fills or {}
        for iso, polys in geo().items():
            if only is not None and iso not in only:
                continue
            fc = fills.get(iso, base_fill)
            for p in polys:
                pts = [pr(lo, la) for lo, la in p]
                if clip and not any(clip[0] <= x <= clip[2] and clip[1] <= y <= clip[3] for x, y in pts):
                    continue
                s.bd.polygon(s.P(pts), fill=fc)
                oc = ol.get(iso, (40, 85, 150)) if isinstance(ol, dict) else ol
                s.nd.line(s.P(pts + [pts[0]]), fill=oc, width=max(1, int(ow * S)), joint='curve')

    # --- Diplomata character ---------------------------------------------
    def dip(s, pose, h, x, yb, back=(40, 90, 200), back_a=0.55, shadow=True, alpha=1.0):
        im = POSES[pose]
        sc = h * S / im.height
        im2 = im.resize((max(1, int(im.width * sc)), int(h * S)), Image.LANCZOS)
        px, py = int(x * S - im2.width / 2), int(yb * S - im2.height)
        # backlight (cool rim behind the silhouette so the black suit reads on navy)
        if back_a > 0:
            bw, bh = int(im2.width * 1.5), int(im2.height * 0.95)
            gx, gy = px + im2.width // 2, py + int(im2.height * 0.46)
            yy, xx = np.mgrid[0:bh:6, 0:bw:6]
            d = np.sqrt(((xx - bw / 2) / (bw / 2)) ** 2 + ((yy - bh / 2) / (bh / 2)) ** 2)
            a = np.clip(1 - d, 0, 1) ** 1.6 * back_a
            glow = Image.fromarray((a * 255).astype(np.uint8)).resize((bw, bh), Image.BICUBIC)
            col = Image.new('RGB', (bw, bh), back)
            s.base.paste(col, (gx - bw // 2, gy - bh // 2), glow)
        if shadow:
            sh = Image.new('L', (int(im2.width * 1.3), int(40 * S)), 0)
            ImageDraw.Draw(sh).ellipse([0, 0, sh.width, sh.height], fill=170)
            sh = sh.filter(ImageFilter.GaussianBlur(10 * S))
            s.base.paste((0, 0, 0), (px + im2.width // 2 - sh.width // 2, int(yb * S) - sh.height // 2), sh)
        if alpha < 1:
            a = im2.split()[3].point(lambda v: int(v * alpha))
            im2.putalpha(a)
        s.base.paste(im2, (px, py), im2)
        # eyes glow into the neon layer so they bloom
        arr = np.array(im2).astype(int)
        top = int(arr.shape[0] * 0.17)
        m = (arr[..., 0] > 190) & (arr[..., 1] < 130) & (arr[..., 3] > 200)
        m[top:] = False
        if m.any():
            eye = Image.fromarray((m * 255).astype(np.uint8))
            s.neon.paste((255, 60, 60), (px, py), eye)

    # --- final render --------------------------------------------------------
    def render(s, path):
        b = np.array(s.base).astype(np.float32)
        n = s.neon
        g1 = np.array(n.filter(ImageFilter.GaussianBlur(5 * S))).astype(np.float32)
        g2 = np.array(n.filter(ImageFilter.GaussianBlur(16 * S))).astype(np.float32)
        out = b + g1 * 0.75 + g2 * 0.85 + np.array(n).astype(np.float32) + np.array(s.top).astype(np.float32)
        if s.vign:
            yy, xx = np.mgrid[0:s.H:8, 0:s.W:8]
            d = np.sqrt(((xx - s.W / 2) / (s.W / 2)) ** 2 + ((yy - s.H / 2) / (s.H / 2)) ** 2)
            v = 1 - np.clip(d - 0.55, 0, 1) ** 1.5 * 0.55
            v = np.array(Image.fromarray((v * 255).astype(np.uint8)).resize((s.W, s.H), Image.BICUBIC)).astype(np.float32) / 255
            out *= v[..., None]
        out = np.clip(out, 0, 255).astype(np.uint8)
        im = Image.fromarray(out).resize((W, H), Image.LANCZOS)
        im.save(path, optimize=True)
        return im

# ---------------------------------------------------------------- icons (neon line art, 1x coords)
def person(s, x, y, h, c=WH, w=2.5):
    r = h * 0.14
    s.circle(x, y - h + r, r, c, w)
    s.line([(x, y - h + 2 * r), (x, y - h * 0.38)], c, w)
    s.line([(x - h * 0.22, y - h * 0.72), (x + h * 0.22, y - h * 0.72)], c, w)
    s.line([(x, y - h * 0.38), (x - h * 0.16, y)], c, w)
    s.line([(x, y - h * 0.38), (x + h * 0.16, y)], c, w)

def bust(s, x, y, size, c=WH, w=2.5, hat=False):
    """head-and-shoulders silhouette icon (generic, no likeness)"""
    s.circle(x, y - size * 0.62, size * 0.26, c, w)
    s.arc(x, y + size * 0.12, size * 0.52, 180, 360, c, w)
    s.line([(x - size * 0.52, y + size * 0.12), (x + size * 0.52, y + size * 0.12)], c, w)
    if hat:
        s.line([(x - size * 0.3, y - size * 0.78), (x + size * 0.3, y - size * 0.78)], c, w)

def building(s, x, y, w, c=WH, lw=2.5):
    h = w * 0.62
    s.poly([(x - w / 2, y - h * 0.55), (x, y - h), (x + w / 2, y - h * 0.55)], c, lw)
    for i in range(5):
        cx = x - w * 0.4 + i * w * 0.2
        s.line([(cx, y - h * 0.5), (cx, y - h * 0.08)], c, lw)
    s.line([(x - w / 2, y - h * 0.02), (x + w / 2, y - h * 0.02)], c, lw)

def doc(s, x, y, w, h, c=WH, lines=4, lw=2.5):
    s.poly([(x, y), (x + w * 0.72, y), (x + w, y + w * 0.28), (x + w, y + h), (x, y + h)], c, lw)
    for i in range(lines):
        yy = y + h * 0.35 + i * (h * 0.5 / lines)
        s.line([(x + w * 0.15, yy), (x + w * 0.85, yy)], dim(c, 0.7), 2)

def missile(s, x, y, L, c=WH, ang=-90, lw=2.5):
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    w = L * 0.09
    pts = [(x + ux * L, y + uy * L), (x + ux * L * 0.78 + px * w, y + uy * L * 0.78 + py * w),
           (x + ux * L * 0.1 + px * w, y + uy * L * 0.1 + py * w), (x + ux * L * 0.1 - px * w, y + uy * L * 0.1 - py * w),
           (x + ux * L * 0.78 - px * w, y + uy * L * 0.78 - py * w)]
    s.poly(pts, c, lw)
    for sg in (1, -1):
        s.line([(x + ux * L * 0.2 + px * w * sg, y + uy * L * 0.2 + py * w * sg),
                (x + px * w * 2.2 * sg, y + py * w * 2.2 * sg)], c, lw)

def plane(s, x, y, size, c=WH, lw=2.5, ang=0):
    pts = [(1, 0), (0.3, 0.12), (0.2, 0.7), (0.05, 0.7), (-0.05, 0.14), (-0.7, 0.12), (-0.75, 0.3), (-0.85, 0.3),
           (-0.85, -0.3), (-0.75, -0.3), (-0.7, -0.12), (-0.05, -0.14), (0.05, -0.7), (0.2, -0.7), (0.3, -0.12)]
    a = math.radians(ang)
    q = [(x + size * (px * math.cos(a) - py * math.sin(a)), y + size * (px * math.sin(a) + py * math.cos(a))) for px, py in pts]
    s.poly(q, c, lw)

def radiation(s, x, y, r, c=YE, lw=2.5):
    s.circle(x, y, r * 0.18, c, lw)
    for k in range(3):
        a0 = 90 + k * 120 + 12
        s.nd.pieslice([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], -a0 - 96, -a0, outline=c, width=int(lw * S))
    s.circle(x, y, r, dim(c, 0.55), 2)

def star(s, x, y, r, c=YE, lw=2.5):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    s.poly(pts, c, lw)

def clock(s, x, y, r, c=YE, h=10, m=0, lw=2.5):
    s.circle(x, y, r, c, lw)
    a = math.radians((h % 12) * 30 + m * 0.5 - 90)
    b = math.radians(m * 6 - 90)
    s.line([(x, y), (x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a))], c, lw)
    s.line([(x, y), (x + r * 0.8 * math.cos(b), y + r * 0.8 * math.sin(b))], c, lw)

def tag(s, x, y, t, c=CY, size=22, w='SemiBold', pad=12, anchor='m'):
    f = F(size, w)
    tw = s.nd.textlength(t, font=f) / S
    x0 = x - tw / 2 - pad if anchor == 'm' else x
    s.panel(x0, y - size * 0.8, x0 + tw + 2 * pad, y + size * 0.75, fill=(6, 16, 38, 230), r=8, line=c, w=1.6)
    s.text(x0 + pad, y - size * 0.62, t, size, c, w, 'la')
    return x0 + tw + 2 * pad

def label(s, x, y, t, c=GR, size=20, anchor='ma', w='Medium'):
    s.text(x, y, t, size, c, w, anchor, glow=False)

def title(s, t, sub=None, x=96, y=70, c=WH):
    s.text(x, y, t, 56, c, 'ExtraBold', 'la', glow=False)
    s.line([(x, y + 78), (x + 90, y + 78)], CY, 4)
    if sub:
        s.text(x, y + 96, sub, 26, GR, 'Medium', 'la', glow=False)

def linechart(s, box, series, xs, ymax, xt, yt, unit='', draw_to=None, ylabf=None):
    x0, y0, x1, y1 = box
    s.line([(x0, y0), (x0, y1), (x1, y1)], GR, 2)
    for v in yt:
        yy = y1 - (y1 - y0) * v / ymax
        s.line([(x0, yy), (x1, yy)], (30, 52, 92), 1.2, dash=(6, 8))
        s.text(x0 - 14, yy, ylabf(v) if ylabf else f'{v:,}'.replace(',', '.'), 18, GR, 'Medium', 'rm', glow=False)
    for v in xt:
        xx = x0 + (x1 - x0) * (v - xs[0]) / (xs[-1] - xs[0])
        s.line([(xx, y1), (xx, y1 + 8)], GR, 2)
        s.text(xx, y1 + 16, str(v), 19, GR, 'Medium', 'ma', glow=False)
    for name, ys, c in series:
        pts = [(x0 + (x1 - x0) * (a - xs[0]) / (xs[-1] - xs[0]), y1 - (y1 - y0) * b / ymax) for a, b in zip(xs, ys)]
        if draw_to is not None:
            pts = pts[:draw_to]
        s.line(pts, c, 4)
        for p in pts:
            s.dot(p[0], p[1], 4.5, c)
        s.dot(pts[-1][0], pts[-1][1], 8, c)
    return

def barh(s, x, y, w, frac, c, h=22):
    s.rect(x, y, x + w, y + h, dim(c, 0.55), 1.6, r=6)
    s.nd.rounded_rectangle([x * S, y * S, (x + w * frac) * S, (y + h) * S], radius=6 * S, fill=c)
