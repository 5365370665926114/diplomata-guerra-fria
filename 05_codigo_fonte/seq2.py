from lib import *
from seq1 import draw_germany, C_W, C_E, C_N

def serif(s, x, y, t, size, c=WH, w='Bold', anchor='la'):
    s.td.text((x * S, y * S), t, font=FS(size, w), fill=c, anchor=anchor)

def serif_para(s, x, y, t, width, size, c=WH, w='Bold', lh=1.12):
    f = FS(size, w)
    cur, lines = '', []
    for wd in t.split():
        tt = (cur + ' ' + wd).strip()
        if s.td.textlength(tt, font=f) / S <= width: cur = tt
        else: lines.append(cur); cur = wd
    lines.append(cur)
    for i, ln in enumerate(lines):
        serif(s, x, y + i * size * lh, ln, size, c, w)
    return len(lines) * size * lh

def f11():
    s = Scene(glow=((600, 560, 800, (20, 50, 120)),), seed=11)
    title(s, 'ÍALTA, 1945', 'Os líderes aliados redesenham a Europa')
    s.text(1000, 150, '4–11 DE FEVEREIRO', 30, YE, 'SemiBold', 'la', ls=5)
    for x, nm, pais, c in ((250, 'Roosevelt', 'EUA', BL), (540, 'Churchill', 'REINO UNIDO', CY), (830, 'Stalin', 'URSS', RD)):
        bust(s, x, 560, 190, c, 3)
        s.text(x, 600, nm, 34, WH, 'Bold', 'ma')
        s.text(x, 648, pais, 20, c, 'SemiBold', 'ma', ls=3)
    s.line([(110, 700), (970, 700)], WH, 3)
    s.line([(150, 700), (150, 790)], WH, 3); s.line([(930, 700), (930, 790)], WH, 3)
    s.panel(1000, 230, 1820, 800, fill=(8, 20, 46, 230), line=(60, 110, 200, 180))
    pts = ['Alemanha dividida em zonas de ocupação', 'Criação da futura ONU', 'URSS entraria na guerra contra o Japão', 'Promessa de eleições livres na Europa libertada']
    for i, t in enumerate(pts):
        y = 275 + i * 125
        s.circle(1050, y + 18, 17, CY, 3); s.text(1050, y + 18, str(i + 1), 22, CY, 'Bold', 'mm')
        s.para(1090, y, t, 680, 30, WH, 'Medium')
    s.caption('Os acordos de guerra plantaram as sementes da rivalidade')
    return s

def f12():
    s = Scene(glow=((960, 540, 1000, (14, 30, 80)),), seed=12)
    s.panel(300, 70, 1620, 960, fill=(14, 22, 40, 245), r=6, line=(120, 150, 200, 180), w=2)
    serif(s, 960, 105, 'THE WORLD TIMES', 76, WH, 'Bold', 'ma')
    s.td.line([(340 * S, 205 * S), (1580 * S, 205 * S)], fill=WH, width=3 * S)
    serif(s, 340, 218, 'QUARTA-FEIRA, 12 DE MARÇO DE 1947', 22, (190, 205, 230), 'Regular')
    serif(s, 1580, 218, 'EDIÇÃO ESPECIAL', 22, (190, 205, 230), 'Regular', 'ra')
    s.td.line([(340 * S, 252 * S), (1580 * S, 252 * S)], fill=(140, 160, 200), width=S)
    h = serif_para(s, 340, 280, 'TRUMAN PEDE US$ 400 MILHÕES PARA AJUDAR GRÉCIA E TURQUIA', 820, 62, WH, 'Bold')
    s.td.line([(340 * S, (300 + h) * S), (1160 * S, (300 + h) * S)], fill=(140, 160, 200), width=S)
    serif_para(s, 340, 320 + h, 'Presidente diz ao Congresso que os EUA devem apoiar povos que resistem à pressão externa.', 820, 30, (205, 218, 240), 'Italic')
    for col in range(2):
        for i in range(11):
            y = 640 + i * 26
            s.td.line([((340 + col * 420) * S, y * S), ((340 + col * 420 + 390 - (i % 3) * 40) * S, y * S)], fill=(60, 78, 112), width=5 * S)
    s.panel(1220, 280, 1580, 660, fill=(8, 18, 40, 255), r=4, line=(120, 150, 200, 200))
    pr = Proj(19, 45, 34, 43, (1235, 295, 330, 350))
    s.countries(pr, {'GRC': (255, 72, 84, 200), 'TUR': (255, 72, 84, 140)}, only=['GRC', 'TUR', 'BGR', 'MKD', 'ALB', 'ROU', 'SYR', 'GEO'], ol=(100, 140, 210))
    s.text(1400, 668, 'Grécia e Turquia', 20, GR, 'Medium', 'ma', glow=False)
    for i in range(7):
        y = 710 + i * 26
        s.td.line([(1220 * S, y * S), ((1220 + 360 - (i % 3) * 50) * S, y * S)], fill=(60, 78, 112), width=5 * S)
    s.dip(4, 430, 1740, 1030, back_a=0.0) if False else None
    return s

def f13():
    s = Scene(seed=13)
    title(s, 'O PLANO MARSHALL', '~US$ 13 bilhões em ajuda à Europa Ocidental, 1948–1952')
    data = [('Reino Unido', 3.2), ('França', 2.7), ('Itália', 1.5), ('Alemanha Ocidental', 1.4), ('Países Baixos', 1.1)]
    for i, (n, v) in enumerate(data):
        y = 300 + i * 120
        s.text(110, y + 6, n, 32, WH, 'Medium', 'la', glow=False)
        barh(s, 440, y, 900 * 1.0, v / 3.2, BL, 40)
        s.text(440 + 900 * v / 3.2 + 22, y + 4, f'US$ {str(v).replace(".", ",")} bi', 30, YE, 'Bold', 'la')
    label(s, 110, 910, 'valores aproximados, em bilhões de dólares da época', GR, 22, 'la')
    s.dip(4, 760, 1680, 1030)
    return s

def f14():
    s = Scene(glow=((700, 540, 800, (20, 50, 120)),), seed=14)
    title(s, 'A PONTE AÉREA DE BERLIM', '24 de junho de 1948 – 12 de maio de 1949')
    pr = Proj(5.5, 15.5, 47, 55.2, (60, 180, 940, 780))
    s.countries(pr, {}, only=['DEU', 'POL', 'CZE', 'DNK', 'NLD', 'BEL', 'FRA', 'AUT', 'CHE', 'LUX'])
    draw_germany(s, pr)
    a, b = pr(8.7, 50.1), pr(13.4, 52.5)
    s.circle(*b, 11, WH, 3, fill=WH)
    s.text(b[0] + 18, b[1] - 12, 'Berlim', 26, WH, 'Bold', 'la')
    s.line([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 20), b], CY, 3, dash=(14, 10))
    for t in (0.25, 0.55, 0.8):
        x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t - 20 * math.sin(math.pi * t)
        plane(s, x, y, 22, WH, 2.5, ang=-18)
    s.dot(*a, 8, CY)
    s.text(a[0], a[1] + 16, 'Zonas ocidentais', 20, GR, 'Medium', 'ma', glow=False)
    s.text(1160, 300, '~270 mil', 120, WH, 'ExtraBold', 'la')
    s.text(1166, 440, 'voos', 40, CY, 'SemiBold', 'la')
    s.text(1160, 560, '~2,3 mi', 120, WH, 'ExtraBold', 'la')
    s.text(1166, 700, 'toneladas de suprimentos', 40, CY, 'SemiBold', 'la')
    s.caption('Resposta ao bloqueio soviético: abastecer uma cidade pelo ar')
    return s

def f15():
    s = Scene(seed=15)
    title(s, 'A GUERRA DA COREIA', '25 de junho de 1950 – 27 de julho de 1953')
    pr = Proj(123, 132, 33, 44, (80, 180, 1000, 800))
    s.countries(pr, {'PRK': (255, 72, 84, 140), 'KOR': (40, 110, 255, 140)}, only=['PRK', 'KOR', 'CHN', 'JPN', 'RUS'], ol=(110, 160, 230))
    x0, y0 = pr(123, 38); x1, _ = pr(132, 38)
    s.line([(x0, y0), (x1, y0)], YE, 4, dash=(16, 10))
    s.text(x1 - 20, y0 - 34, 'Paralelo 38', 28, YE, 'Bold', 'ra')
    tx, ty = pr(126.5, 40.2); s.text(tx, ty, 'COREIA\nDO NORTE', 30, WH, 'ExtraBold', 'mm')
    tx, ty = pr(127.8, 36.3); s.text(tx, ty, 'COREIA\nDO SUL', 30, WH, 'ExtraBold', 'mm')
    s.text(1200, 260, 'Armistício,', 70, WH, 'ExtraBold', 'la')
    s.text(1200, 345, 'não tratado de paz', 50, CY, 'Bold', 'la')
    s.para(1200, 450, 'A península seguiu dividida perto do mesmo paralelo, com uma zona desmilitarizada entre os dois lados.', 440, 30, WH, 'Medium')
    s.dip(1, 520, 1700, 1030, back_a=0.4)
    return s

def f16():
    s = Scene(glow=((700, 560, 700, (24, 40, 110)),), seed=16)
    title(s, 'O MURO DE BERLIM', '13 de agosto de 1961 – 9 de novembro de 1989')
    ring = [(300, 520), (360, 400), (500, 330), (650, 360), (770, 330), (900, 420), (940, 560), (880, 700), (740, 790), (580, 770), (440, 800), (330, 700)]
    s.fillpoly(ring, (40, 110, 255, 70))
    s.poly(ring, RD, 7)
    for i, (x, y) in enumerate(ring):
        nx, ny = ring[(i + 1) % len(ring)]
        mx, my = (x + nx) / 2, (y + ny) / 2
        s.rect(mx - 7, my - 7, mx + 7, my + 7, YE, 3, fill=(60, 50, 10))
    s.text(620, 565, 'BERLIM\nOCIDENTAL', 42, BL, 'ExtraBold', 'mm')
    s.text(170, 920, 'Território da Alemanha Oriental ao redor', 24, RD, 'Medium', 'la', glow=False)
    s.text(1130, 280, '155', 180, WH, 'ExtraBold', 'la')
    s.text(1450, 370, 'km', 56, CY, 'Bold', 'la')
    s.text(1130, 500, 'de muro e cercas isolando\nBerlim Ocidental', 34, WH, 'Medium', 'la', glow=False)
    s.text(1130, 650, '28', 150, YE, 'ExtraBold', 'la')
    s.text(1360, 720, 'anos de divisão', 44, WH, 'Bold', 'la')
    s.caption('Um quadrado amarelo marca uma torre de vigilância')
    return s

def f17():
    s = Scene(seed=17)
    title(s, 'MÍSSEIS A ~150 KM DA FLÓRIDA', 'Alcance dos mísseis soviéticos instalados em Cuba, 1962')
    pr = Proj(-125, -30, -6, 58, (60, 180, 1500, 800))
    s.countries(pr, {'CUB': (255, 72, 84, 190), 'USA': (40, 110, 255, 90)}, ol=(45, 95, 160))
    cx, cy = -83.0, 22.7
    for km, c, nm in ((2000, YE, 'R-12  ~2.000 km'), (4500, RD, 'R-14  ~4.500 km')):
        pts = [pr(lo, la) for lo, la in gc_circle(cx, cy, km)]
        s.line(pts, c, 4, dash=(16, 10))
    x, y = pr(cx, cy)
    s.circle(x, y, 10, RD, 3, fill=RD)
    for nm, lo, la in (('Washington', -77.0, 38.9), ('Nova York', -74.0, 40.7), ('Cidade do México', -99.1, 19.4), ('Miami', -80.2, 25.8)):
        px, py = pr(lo, la)
        s.dot(px, py, 6, WH)
        dx, dy, an = {'Cidade do México': (-12, -8, 'ra'), 'Nova York': (16, -34, 'la'), 'Washington': (16, 4, 'la')}.get(nm, (12, -8, 'la'))
        s.text(px + dx, py + dy, nm, 20, WH, 'SemiBold', an)
    
    for i, (t, c) in enumerate((('R-12 · alcance ~2.000 km', YE), ('R-14 · alcance ~4.500 km', RD))):
        s.line([(1560, 270 + i * 70), (1610, 270 + i * 70)], c, 4, dash=(12, 6))
        s.text(1628, 258 + i * 70, t, 24, WH, 'Medium', 'la', glow=False)
    s.dip(6, 520, 1760, 1040, back_a=0.4)
    return s

def f18():
    s = Scene(seed=18)
    title(s, 'TREZE DIAS EM OUTUBRO', 'Cronologia da Crise dos Mísseis, 1962')
    y = 520
    s.arrow((160, y), (1780, y), WH, 4, head=20)
    ev = [(16, 'Kennedy é informado\nsobre os mísseis em Cuba', YE), (22, 'Discurso na TV e\nbloqueio naval', BL), (24, 'Quarentena\nem vigor', CY),
          (27, 'Avião espião U-2\nabatido sobre Cuba', RD), (28, 'Khrushchev anuncia\nretirada dos mísseis', WH)]
    for i, (d, t, c) in enumerate(ev):
        x = 260 + (d - 16) / 12 * 1380
        up = i % 2 == 0
        s.line([(x, y), (x, y - 140 if up else y + 140)], c, 2.5)
        s.dot(x, y, 10, c)
        s.text(x, y - 245 if up else y + 165, f'{d} OUT', 52, c, 'ExtraBold', 'ma')
        s.text(x, y - 175 if up else y + 235, t, 24, WH, 'Medium', 'ma', glow=False)
    s.dip(7, 340, 150, 1040, back_a=0.0, shadow=False) if False else None
    return s

def f19():
    s = Scene(seed=19)
    title(s, 'O VIETNÃ E O PESO DA GUERRA', 'Militares dos EUA no Vietnã (final de cada ano, em milhares)')
    xs = list(range(1960, 1974))
    ys = [0.9, 3.2, 11.3, 16.3, 23.3, 184.3, 385.3, 485.6, 536.1, 475.2, 334.6, 156.8, 24.2, 0.2]
    linechart(s, (200, 300, 1620, 840), [('EUA', ys, CY)], xs, 600, [1960, 1965, 1968, 1970, 1973], [0, 200, 400, 600], ylabf=lambda v: f'{v} mil')
    px = 200 + 1420 * (1968 - 1960) / 13; py = 840 - 540 * 536.1 / 600
    tag(s, px, py - 70, 'pico em 1968: ~536 mil', YE, 26)
    label(s, 200, 925, 'valores aproximados', GR, 22, 'la')
    return s

def f20():
    s = Scene(seed=20)
    title(s, 'O VIETNÃ SOVIÉTICO', 'Invasão do Afeganistão, dezembro de 1979')
    pr = Proj(55, 80, 22, 42, (60, 180, 1000, 800))
    s.countries(pr, {'AFG': (255, 72, 84, 170)}, only=['AFG', 'PAK', 'IRN', 'TKM', 'UZB', 'TJK', 'KGZ', 'CHN', 'IND', 'KAZ', 'ARE', 'OMN'], ol=(80, 130, 200))
    tx, ty = pr(66, 34); s.text(tx, ty, 'AFEGANISTÃO', 28, WH, 'ExtraBold', 'mm')
    a, b = pr(63.5, 39.6), pr(66.6, 35.3)
    s.arrow(a, b, YE, 5, 20)
    s.text(1200, 260, '9', 220, WH, 'ExtraBold', 'la')
    s.text(1380, 400, 'anos de guerra', 48, CY, 'Bold', 'la')
    s.text(1200, 520, '~15 mil', 100, WH, 'ExtraBold', 'la')
    s.text(1200, 640, 'soldados soviéticos mortos', 36, CY, 'Bold', 'la')
    s.text(1200, 730, 'Retirada concluída em fevereiro de 1989', 28, GR, 'Medium', 'la', glow=False)
    s.dip(9, 460, 1700, 1040, back_a=0.4) if False else None
    return s

FRAMES = [f11, f12, f13, f14, f15, f16, f17, f18, f19, f20]
