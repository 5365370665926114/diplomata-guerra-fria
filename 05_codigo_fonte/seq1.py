from lib import *

BLOC_W = ['USA', 'CAN', 'GBR', 'FRA', 'BEL', 'NLD', 'LUX', 'NOR', 'DNK', 'ISL', 'ITA', 'PRT', 'GRC', 'TUR', 'ESP']
BLOC_E = ['RUS', 'UKR', 'BLR', 'EST', 'LVA', 'LTU', 'MDA', 'GEO', 'ARM', 'AZE', 'KAZ', 'UZB', 'TKM', 'TJK', 'KGZ',
          'POL', 'CZE', 'SVK', 'HUN', 'ROU', 'BGR', 'ALB', 'MNG', 'PRK', 'CHN', 'VNM', 'CUB']
NAL = ['IND', 'EGY', 'IDN', 'SRB', 'HRV', 'BIH', 'SVN', 'MKD', 'MNE', 'MMR']
C_W = (40, 110, 255, 120)
C_E = (255, 72, 84, 120)
C_N = (255, 206, 64, 70)

def bloc_fills():
    f = {i: C_W for i in BLOC_W}
    f.update({i: C_E for i in BLOC_E})
    f.update({i: C_N for i in NAL})
    return f

def east_germany_polygon():
    # approximate inner-German border (lon, lat), north to south, closed to the east
    b = [(10.9, 54.2), (10.8, 53.6), (10.6, 53.2), (10.95, 52.9), (11.0, 52.3), (10.6, 51.8), (10.1, 51.4),
         (9.95, 50.8), (10.5, 50.4), (11.3, 50.3), (12.1, 50.3), (12.5, 50.2), (15.2, 50.2), (15.2, 54.2)]
    return b

def draw_germany(s, pr, west=C_W, east=C_E):
    polys = geo()['DEU']
    m = Image.new('L', (s.W, s.H), 0)
    md = ImageDraw.Draw(m)
    md.polygon(s.P([pr(*p) for p in east_germany_polygon()]), fill=255)
    layer_w = Image.new('RGBA', (s.W, s.H), (0, 0, 0, 0))
    layer_e = Image.new('RGBA', (s.W, s.H), (0, 0, 0, 0))
    dw, de = ImageDraw.Draw(layer_w), ImageDraw.Draw(layer_e)
    for p in polys:
        pts = s.P([pr(lo, la) for lo, la in p])
        dw.polygon(pts, fill=west); de.polygon(pts, fill=east)
    inv = Image.eval(m, lambda v: 255 - v)
    for lay, mk in ((layer_w, inv), (layer_e, m)):
        a = Image.composite(lay.split()[3], Image.new('L', lay.size, 0), mk)
        lay.putalpha(a)
        s.base.paste(lay, (0, 0), lay)
    for p in polys:
        pts = [pr(lo, la) for lo, la in p]
        s.line(pts + [pts[0]], (80, 140, 220), 2)
    bd = [pr(*p) for p in east_germany_polygon()[:10]]
    s.line(bd, RD, 3)

def f01():
    s = Scene(glow=((1250, 520, 900, (20, 40, 110)),), seed=1)
    s.text(110, 130, 'OUTUBRO DE 1962', 28, CY, 'SemiBold', 'la', ls=6)
    s.text(104, 230, '13', 330, YE, 'ExtraBold', 'la')
    s.text(112, 590, 'DIAS', 90, WH, 'Bold', 'la', ls=14)
    s.para(112, 720, 'Foi o tempo que o mundo ficou a um erro de distância de uma guerra nuclear.', 720, 38, WH, 'Medium')
    s.line([(112, 700), (232, 700)], RD, 4)
    s.dip(3, 900, 1290, 1030)
    for i, r in enumerate((150, 250, 360)):
        s.circle(1290, 560, r, dim(RD, 0.6 - i * 0.15), 2)
    return s

def f02():
    s = Scene(seed=2)
    title(s, 'UM MUNDO DIVIDIDO EM DOIS', 'Blocos de poder, 1949–1991')
    pr = Proj(-170, 180, -56, 80, (60, 190, 1800, 760))
    s.countries(pr, bloc_fills())
    draw_germany(s, pr)
    for (x, y, t, c) in ((250, 940, 'OTAN e aliados ocidentais', BL), (800, 940, 'Bloco soviético e aliados', RD), (1310, 940, 'Não alinhados', YE)):
        s.circle(x - 30, y + 14, 9, c, 3, fill=dim(c, 0.5))
        s.text(x, y, t, 26, WH, 'Medium', 'la', glow=False)
    return s

def f03():
    s = Scene(glow=((480, 540, 700, (20, 50, 130)), (1440, 540, 700, (110, 20, 40))), seed=3)
    title(s, 'DUAS SUPERPOTÊNCIAS', 'Arsenal nuclear estimado em 1962 (ogivas)')
    building(s, 480, 560, 300, BL, 3)
    s.text(480, 600, 'EUA', 64, BL, 'ExtraBold', 'ma')
    s.text(480, 690, '~27.000', 84, WH, 'ExtraBold', 'ma')
    building(s, 1440, 560, 300, RD, 3)
    s.text(1440, 600, 'URSS', 64, RD, 'ExtraBold', 'ma')
    s.text(1440, 690, '~3.300', 84, WH, 'ExtraBold', 'ma')
    s.text(960, 480, 'VS', 70, YE, 'ExtraBold', 'mm')
    s.line([(960, 300), (960, 440)], DK, 3); s.line([(960, 520), (960, 800)], DK, 3)
    barh(s, 260, 830, 440, 1.0, BL, 26); barh(s, 1220, 830, 440, 0.12, RD, 26)
    label(s, 960, 900, 'estimativas aproximadas', GR, 20)
    s.caption('Os dois lados podiam destruir o mundo várias vezes')
    return s

def f04():
    s = Scene(seed=4)
    title(s, 'A CORTINA DE FERRO', 'De Stettin, no Báltico, a Trieste, no Adriático (Churchill, 1946)')
    pr = Proj(0, 34, 39, 58, (80, 190, 1760, 780))
    fills = {i: C_W for i in BLOC_W}
    fills.update({i: C_E for i in ['RUS', 'UKR', 'BLR', 'EST', 'LVA', 'LTU', 'MDA', 'POL', 'CZE', 'SVK', 'HUN', 'ROU', 'BGR', 'ALB']})
    fills.update({'SRB': C_N, 'HRV': C_N, 'BIH': C_N, 'SVN': C_N, 'MKD': C_N, 'MNE': C_N, 'CHE': (20, 40, 90, 255), 'AUT': (20, 40, 90, 255), 'SWE': (20, 40, 90, 255), 'FIN': (20, 40, 90, 255)})
    s.countries(pr, fills, clip=(0, 0, W, H))
    draw_germany(s, pr)
    line = [pr(14.55, 53.45), pr(14.0, 52.3), pr(14.9, 51.0), pr(14.6, 50.3), pr(13.0, 49.6), pr(13.8, 48.7), pr(16.9, 48.0), pr(16.6, 47.0),
            pr(16.0, 46.2), pr(13.7, 45.6)]
    s.line([pr(14.55, 53.45), pr(14.2, 52.2), pr(14.7, 51.0), pr(14.6, 50.3), pr(13.0, 49.4), pr(13.8, 48.7), pr(16.9, 48.0), pr(16.6, 47.0), pr(16.0, 46.4), pr(13.7, 45.6)], YE, 5, dash=(18, 10))
    tag(s, *pr(14.55, 53.45), 'Stettin', YE, 20)
    tag(s, *pr(13.7, 45.6), 'Trieste', YE, 20)
    bx, by = pr(13.4, 52.5)
    s.circle(bx, by, 9, WH, 3, fill=WH)
    s.text(bx + 18, by - 10, 'Berlim', 24, WH, 'Bold', 'la')
    s.dip(6, 560, 1750, 1010, back_a=0.4)
    return s

def f05():
    s = Scene(glow=((700, 540, 800, (20, 50, 120)),), seed=5)
    title(s, 'BERLIM: UMA CIDADE DIVIDIDA', 'Dentro de um país dividido (1945)')
    pr = Proj(5.5, 15.5, 47, 55.2, (80, 180, 900, 760))
    s.countries(pr, {}, only=['DEU', 'POL', 'CZE', 'DNK', 'NLD', 'BEL', 'FRA', 'AUT', 'CHE', 'LUX'], base_fill=(10, 24, 54, 255))
    draw_germany(s, pr)
    bx, by = pr(13.4, 52.5)
    s.line([(bx, by), (1130, 300)], CY, 2.5); s.line([(bx, by), (1130, 800)], CY, 2.5, dash=(8, 8))
    s.circle(bx, by, 11, WH, 3)
    # four sectors diagram
    cx, cy, R = 1380, 540, 220
    s.circle(cx, cy, R, WH, 3)
    s.line([(cx, cy - R), (cx, cy + R)], WH, 3); s.line([(cx - R, cy), (cx + R, cy)], WH, 3)
    for (qx, qy, t, c) in ((cx - R / 2, cy - R / 2, 'URSS', RD), (cx + R / 2, cy - R / 2, 'EUA', BL), (cx - R / 2, cy + R / 2, 'REINO\nUNIDO', CY), (cx + R / 2, cy + R / 2, 'FRANÇA', YE)):
        pass
    s.fillpoly([(cx, cy), (cx - R, cy), (cx - R * .7, cy - R * .7), (cx, cy - R)], (255, 72, 84, 70))
    s.text(cx - R / 2 + 10, cy - R / 2, 'URSS', 34, RD, 'ExtraBold', 'mm')
    s.text(cx + R / 2, cy - R / 2, 'EUA', 34, BL, 'ExtraBold', 'mm')
    s.text(cx - R / 2, cy + R / 2, 'REINO\nUNIDO', 26, CY, 'ExtraBold', 'mm')
    s.text(cx + R / 2, cy + R / 2, 'FRANÇA', 30, YE, 'ExtraBold', 'mm')
    s.text(cx, cy + R + 50, 'Quatro setores de ocupação', 28, WH, 'Medium', 'ma', glow=False)
    s.dip(5, 520, 1690, 1010, back_a=0.4)
    return s

def f06():
    s = Scene(seed=6)
    title(s, 'QUARENTA E QUATRO ANOS', 'A linha do tempo da Guerra Fria')
    y = 560
    s.arrow((100, y), (1830, y), WH, 4, head=20)
    ev = [(1947, 'Doutrina\nTruman', BL), (1949, 'OTAN', BL), (1955, 'Pacto de\nVarsóvia', RD), (1961, 'Muro de\nBerlim', WH),
          (1962, 'Crise dos\nMísseis', YE), (1979, 'Afeganistão', RD), (1989, 'Queda do\nMuro', CY), (1991, 'Fim da\nURSS', YE)]
    for i, (yr, t, c) in enumerate(ev):
        x = 170 + (yr - 1945) / 47 * 1550
        up = i % 2 == 0
        s.line([(x, y), (x, y - 120 if up else y + 120)], c, 2.5)
        s.dot(x, y, 9, c)
        s.text(x, y - 175 if up else y + 135, str(yr), 40, c, 'ExtraBold', 'ma')
        s.text(x, y - 125 if up else y + 185, t, 24, WH, 'Medium', 'ma', glow=False)
    s.dip(8, 360, 960, 1030, back_a=0.3) if False else None
    return s

def f07():
    s = Scene(seed=7)
    title(s, 'UMA GUERRA SEM GUERRA DIRETA', 'Conflitos indiretos espalhados pelo planeta')
    pr = Proj(-170, 180, -56, 80, (60, 190, 1800, 760))
    s.countries(pr, {}, base_fill=(9, 20, 46, 255))
    spots = [('Coreia\n1950–53', 127.5, 38, RD), ('Vietnã\n1955–75', 106, 16, RD), ('Cuba\n1962', -80, 21.5, YE), ('Angola\n1975–2002', 17.5, -12, YE), ('Afeganistão\n1979–89', 66, 34, RD)]
    for t, lo, la, c in spots:
        x, y = pr(lo, la)
        s.circle(x, y, 10, c, 3, fill=c)
        s.circle(x, y, 28, dim(c, 0.6), 2); s.circle(x, y, 48, dim(c, 0.3), 2)
        s.text(x, y - 90, t, 24, WH, 'SemiBold', 'ma', glow=False)
    s.caption('Cada conflito era também um duelo entre as duas potências')
    return s

def f08():
    s = Scene(seed=8)
    title(s, 'A CORRIDA PELA BOMBA', 'Quando cada país detonou sua primeira arma nuclear')
    items = [(1945, 'EUA', BL), (1949, 'URSS', RD), (1952, 'Reino Unido', CY), (1960, 'França', WH), (1964, 'China', YE)]
    y = 600
    s.line([(150, y), (1770, y)], DK, 5)
    for i, (yr, t, c) in enumerate(items):
        x = 280 + i * 340
        s.line([(150, y), (x, y)], c, 5) if i == len(items) - 1 else None
        radiation(s, x, y - 150, 60, c, 3)
        s.line([(x, y - 80), (x, y)], c, 3)
        s.dot(x, y, 12, c)
        s.text(x, y + 40, str(yr), 56, c, 'ExtraBold', 'ma')
        s.text(x, y + 120, t, 30, WH, 'SemiBold', 'ma', glow=False)
    s.caption('Em 19 anos, cinco países passaram a ter a bomba')
    return s

def f09():
    s = Scene(glow=((480, 540, 700, (20, 50, 130)), (1440, 540, 700, (110, 20, 40))), seed=9)
    title(s, 'DUAS ALIANÇAS MILITARES')
    for (cx, c, nm, yr, n, sub) in ((480, BL, 'OTAN', '4 de abril de 1949', '12', 'países fundadores'), (1440, RD, 'PACTO DE VARSÓVIA', '14 de maio de 1955', '8', 'países-membros')):
        pts = [(cx - 170, 250), (cx + 170, 250), (cx + 170, 520), (cx, 640), (cx - 170, 520)]
        s.poly(pts, c, 4, fill=None)
        s.text(cx, 340, nm, 44 if len(nm) < 8 else 24, c, 'ExtraBold', 'mm')
        s.text(cx, 470, n, 140, WH, 'ExtraBold', 'mm')
        s.text(cx, 700, sub, 30, WH, 'Medium', 'ma', glow=False)
        s.text(cx, 750, yr, 26, GR, 'Medium', 'ma', glow=False)
    s.text(960, 450, 'VS', 60, YE, 'ExtraBold', 'mm')
    s.caption('Segurança coletiva de um lado, influência soviética do outro')
    return s

def f10():
    s = Scene(glow=((960, 540, 900, (14, 40, 110)),), seed=10)
    s.text(960, 220, 'PARA ENTENDER 1962,', 40, GR, 'SemiBold', 'ma', ls=6)
    s.text(960, 280, 'VOLTE A', 110, WH, 'ExtraBold', 'ma')
    s.text(960, 420, '1945', 280, YE, 'ExtraBold', 'ma')
    clock(s, 330, 540, 150, CY, 10, 10, 4)
    s.arc(330, 540, 190, 200, 340, CY, 4); s.arrow((330 + 190 * math.cos(math.radians(200)), 540 + 190 * math.sin(math.radians(200))), (300, 395), CY, 4, 14)
    s.dip(2, 880, 1560, 1030)
    return s

FRAMES = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10]
