from lib import *
from seq1 import C_W, C_E

def f21():
    s = Scene(glow=((480, 540, 700, (20, 50, 130)), (1440, 540, 700, (110, 20, 40))), seed=21)
    title(s, 'DOIS SISTEMAS EM CHOQUE', 'Como cada lado organizava economia, política e ideologia')
    s.panel(110, 250, 690, 900, fill=(8, 22, 54, 200), line=(70, 140, 255, 200))
    s.panel(1230, 250, 1810, 900, fill=(40, 10, 22, 200), line=(255, 72, 84, 200))
    s.text(400, 290, 'EUA · CAPITALISMO', 34, BL, 'ExtraBold', 'ma')
    s.text(1520, 290, 'URSS · SOCIALISMO REAL', 34, RD, 'ExtraBold', 'ma')
    rows = [('ECONOMIA', 'Mercado e propriedade privada', 'Planejamento estatal centralizado'),
            ('POLÍTICA', 'Multipartidarismo e eleições', 'Partido único (PCUS)'),
            ('IDEOLOGIA', 'Liberalismo', 'Marxismo-leninismo')]
    for i, (k, a, b) in enumerate(rows):
        y = 400 + i * 165
        s.text(960, y + 16, k, 26, YE, 'Bold', 'mm', ls=3)
        s.line([(780, y + 50), (1140, y + 50)], DK, 2)
        s.para(400, y - 14, a, 440, 30, WH, 'Medium', anchor='m')
        s.para(1520, y - 14, b, 440, 30, WH, 'Medium', anchor='m')
    s.caption('Duas visões de mundo que competiam por seguidores')
    return s

def f22():
    s = Scene(seed=22)
    title(s, 'DESTRUIÇÃO MÚTUA ASSEGURADA', 'A lógica que mantinha o equilíbrio do terror')
    x0, y0, cw, ch = 330, 330, 360, 220
    s.text(x0 + cw, y0 - 50, 'URSS', 30, RD, 'ExtraBold', 'mm'); s.text(x0 + cw * 2, y0 - 50, '', 20)
    s.text(x0 + cw / 2, y0 - 20, 'ataca', 24, GR, 'Medium', 'mm'); s.text(x0 + cw * 1.5, y0 - 20, 'não ataca', 24, GR, 'Medium', 'mm')
    s.text(x0 - 90, y0 + ch, 'EUA', 30, BL, 'ExtraBold', 'mm')
    s.text(x0 - 20, y0 + ch / 2, 'ataca', 24, GR, 'Medium', 'rm'); s.text(x0 - 20, y0 + ch * 1.5, 'não ataca', 24, GR, 'Medium', 'rm')
    cells = [(0, 0, 'Os dois lados\nsão destruídos', RD), (1, 0, 'Retaliação\ncerta: ambos\nperdem', RD), (0, 1, 'Retaliação\ncerta: ambos\nperdem', RD), (1, 1, 'Paz armada', CY)]
    for cx, cy, t, c in cells:
        s.rect(x0 + cx * cw + 6, y0 + cy * ch + 6, x0 + (cx + 1) * cw - 6, y0 + (cy + 1) * ch - 6, c, 3, r=14, fill=None)
        s.text(x0 + (cx + .5) * cw, y0 + (cy + .5) * ch, t, 30, WH, 'Bold', 'mm', glow=False)
    s.text(960, 880, 'Atacar primeiro não compensava', 40, YE, 'Bold', 'ma')
    s.dip(4, 780, 1700, 1030)
    return s

def f23():
    s = Scene(seed=23)
    title(s, 'ARSENAIS NUCLEARES, 1950–1990', 'Ogivas estimadas (valores aproximados)')
    xs = [1950, 1955, 1960, 1965, 1970, 1975, 1980, 1985, 1990]
    us = [299, 3057, 20434, 31139, 26119, 27052, 24304, 23368, 21392]
    su = [5, 200, 1605, 6129, 11643, 19055, 30062, 39197, 37000]
    linechart(s, (210, 280, 1700, 850), [('EUA', us, BL), ('URSS', su, RD)], xs, 45000, xs, [0, 15000, 30000, 45000], ylabf=lambda v: f'{v // 1000} mil' if v else '0')
    s.line([(1300, 300), (1350, 300)], BL, 4); s.text(1368, 288, 'EUA', 26, WH, 'Bold', 'la', glow=False)
    s.line([(1470, 300), (1520, 300)], RD, 4); s.text(1538, 288, 'URSS', 26, WH, 'Bold', 'la', glow=False)
    s.caption('Em 1980 o arsenal soviético já superava o americano')
    return s

def f24():
    s = Scene(seed=24)
    title(s, 'TRÊS ESTRATÉGIAS', 'Como os dois lados tentaram evitar a derrota sem entrar em guerra')
    cols = [(360, 'CONTENÇÃO', 'desde 1947', 'Impedir a expansão do outro lado', BL), (960, 'DISSUASÃO', 'ao longo de toda a era', 'Ameaçar uma retaliação que torne o ataque inútil', YE), (1560, 'DISTENSÃO', 'anos 1970', 'Reduzir tensões e negociar limites para as armas', CY)]
    for x, t, sub, d, c in cols:
        s.panel(x - 270, 250, x + 270, 880, fill=(8, 20, 46, 215), line=dim(c, 0.9) + (255,))
        s.text(x, 310, t, 42, c, 'ExtraBold', 'mm')
        s.text(x, 360, sub, 24, GR, 'Medium', 'mm')
        s.para(x, 720, d, 440, 30, WH, 'Medium', anchor='m')
    # icons
    x, y = 360, 540
    s.circle(x, y, 90, BL, 3); s.circle(x, y, 28, RD, 3, fill=RD)
    for a in range(0, 360, 45):
        ax, ay = x + 150 * math.cos(math.radians(a)), y + 150 * math.sin(math.radians(a))
        s.arrow((ax, ay), (x + 98 * math.cos(math.radians(a)), y + 98 * math.sin(math.radians(a))), BL, 3, 12)
    x = 960
    s.poly([(x - 80, y - 100), (x + 80, y - 100), (x + 80, y + 20), (x, y + 100), (x - 80, y + 20)], YE, 4)
    missile(s, x, y + 55, 110, YE, -90, 3)
    x = 1560
    s.line([(x - 150, y + 60), (x - 40, y + 60), (x, y + 20), (x + 40, y + 60), (x + 150, y + 60)], CY, 4)
    s.arrow((x - 150, y - 40), (x - 40, y - 40), CY, 4, 14); s.arrow((x + 150, y - 40), (x + 40, y - 40), CY, 4, 14)
    doc(s, x - 36, y - 110, 72, 90, CY, 3, 3) if False else None
    return s

def f25():
    s = Scene(glow=((480, 540, 700, (20, 50, 130)), (1440, 540, 700, (110, 20, 40))), seed=25)
    title(s, 'GUERRAS POR PROCURAÇÃO', 'Quem apoiava quem em quatro conflitos')
    s.circle(200, 540, 90, BL, 4); s.text(200, 540, 'EUA', 44, BL, 'ExtraBold', 'mm')
    s.circle(1720, 540, 90, RD, 4); s.text(1720, 540, 'URSS', 44, RD, 'ExtraBold', 'mm')
    rows = [('Coreia · 1950–53', 'Coreia do Sul', 'Coreia do Norte'), ('Vietnã · 1955–75', 'Vietnã do Sul', 'Vietnã do Norte'),
            ('Angola · 1975–2002', 'UNITA e FNLA', 'MPLA (com Cuba)'), ('Afeganistão · 1979–89', 'Guerrilha mujahidin', 'Governo afegão')]
    for i, (n, a, b) in enumerate(rows):
        y = 290 + i * 190
        s.panel(760, y - 55, 1160, y + 55, fill=(9, 22, 50, 230), line=(120, 150, 200, 200), r=14)
        s.text(960, y, n, 30, WH, 'Bold', 'mm', glow=False)
        s.arrow((290, 540), (500, y), BL, 2.5, 12); s.line([(500, y), (750, y)], BL, 2.5)
        s.arrow((1630, 540), (1420, y), RD, 2.5, 12); s.line([(1420, y), (1170, y)], RD, 2.5)
        s.text(630, y - 34, a, 22, WH, 'Medium', 'ma', glow=False)
        s.text(1290, y - 34, b, 22, WH, 'Medium', 'ma', glow=False)
    return s

def f26():
    s = Scene(seed=26)
    title(s, 'A CORRIDA ESPACIAL', 'A disputa que levou a rivalidade para além da Terra')
    items = [(380, '4 OUT 1957', 'Sputnik 1', 'URSS · primeiro satélite', RD), (960, '12 ABR 1961', 'Yuri Gagarin', 'URSS · primeiro humano no espaço', RD), (1540, '20 JUL 1969', 'Apollo 11', 'EUA · primeiros passos na Lua', BL)]
    for x, d, t, sub, c in items:
        s.panel(x - 260, 250, x + 260, 880, fill=(8, 20, 46, 215), line=dim(c, 0.9) + (255,))
        s.text(x, 590, d, 30, c, 'Bold', 'mm', ls=3)
        s.text(x, 660, t, 50, WH, 'ExtraBold', 'mm')
        s.para(x, 720, sub, 440, 28, GR, 'Medium', anchor='m')
    s.circle(380, 440, 14, WH, 3, fill=WH)
    s.nd.ellipse([(380 - 140) * S, (440 - 60) * S, (380 + 140) * S, (440 + 60) * S], outline=RD, width=3 * S)
    s.circle(960, 440, 85, RD, 4); person(s, 960, 500, 130, RD, 3)
    s.circle(1540, 440, 100, BL, 4, fill=(20, 40, 80)); s.circle(1500, 410, 18, BL, 2); s.circle(1580, 470, 26, BL, 2)
    s.line([(1550, 330), (1550, 300)], WH, 3); s.poly([(1550, 300), (1600, 310), (1550, 320)], WH, 2, fill=(180, 190, 220))
    return s

def f27():
    s = Scene(glow=((960, 560, 700, (30, 20, 60)),), seed=27)
    title(s, 'A GUERRA NAS SOMBRAS', 'Espionagem e inteligência dos dois lados')
    for x, c, n, yr in ((340, BL, 'CIA', 'criada em 1947'), (1580, RD, 'KGB', 'criado em 1954')):
        s.panel(x - 230, 270, x + 230, 800, fill=(8, 20, 46, 215), line=dim(c, 0.9) + (255,))
        s.text(x, 330, n, 90, c, 'ExtraBold', 'ma')
        s.text(x, 450, yr, 28, WH, 'Medium', 'ma', glow=False)
        bust(s, x, 700, 150, c, 3)
        s.circle(x, 560, 46, c, 3); s.circle(x, 560, 18, c, 3, fill=c)
    import random as rr
    r = rr.Random(5); pts = [(640 + r.random() * 640, 330 + r.random() * 380) for _ in range(9)]
    for i, p in enumerate(pts):
        for q in pts[i + 1:i + 3]:
            s.line([p, q], dim(CY, 0.5), 1.5)
        s.dot(p[0], p[1], 5, CY)
    s.dip(10, 640, 960, 1040)
    return s

def f28():
    s = Scene(seed=28)
    title(s, 'POR QUE A URSS PERDEU O FÔLEGO', 'Pressões que se acumularam dentro do bloco soviético')
    boxes = [('Economia planificada pouco eficiente', 120, 330), ('Gastos militares altos', 120, 560), ('Menos recursos para o consumo', 700, 445), ('Escassez de bens', 1190, 445)]
    for t, x, y in boxes:
        s.panel(x, y - 70, x + 420, y + 70, fill=(8, 20, 46, 230), line=(70, 140, 255, 220), r=14)
        s.para(x + 210, y - 22, t, 360, 28, WH, 'Bold', anchor='m')
    s.arrow((545, 330), (695, 425), CY, 4, 16); s.arrow((545, 560), (695, 465), CY, 4, 16)
    s.arrow((1125, 445), (1185, 445), CY, 4, 16)
    s.arrow((1400, 515), (1400, 640), RD, 4, 16)
    s.panel(1190, 650, 1610, 790, fill=(40, 10, 22, 230), line=(255, 72, 84, 230), r=14)
    s.para(1400, 690, 'Insatisfação popular', 360, 32, WH, 'ExtraBold', anchor='m')
    s.dip(9, 640, 1790, 1040, back_a=0.4)
    return s

def f29():
    s = Scene(seed=29)
    s.text(960, 130, '11 DE MARÇO DE 1985', 32, YE, 'SemiBold', 'ma', ls=6)
    s.text(960, 190, 'GORBACHEV ASSUME O PODER', 70, WH, 'ExtraBold', 'ma')
    for x, c, n, sub in ((520, CY, 'GLASNOST', 'transparência'), (1400, YE, 'PERESTROIKA', 'reestruturação')):
        s.panel(x - 330, 380, x + 330, 780, fill=(8, 20, 46, 215), line=dim(c, 0.9) + (255,))
        s.text(x, 590, n, 60, c, 'ExtraBold', 'mm')
        s.text(x, 660, sub, 34, WH, 'Medium', 'mm', glow=False)
    # eye icon / gear icon
    s.nd.ellipse([(520 - 90) * S, (470 - 42) * S, (520 + 90) * S, (470 + 42) * S], outline=CY, width=3 * S); s.circle(520, 470, 24, CY, 3, fill=CY)
    s.circle(1400, 470, 50, YE, 4); s.circle(1400, 470, 18, YE, 3)
    for a in range(0, 360, 45):
        s.line([(1400 + 50 * math.cos(math.radians(a)), 470 + 50 * math.sin(math.radians(a))), (1400 + 70 * math.cos(math.radians(a)), 470 + 70 * math.sin(math.radians(a)))], YE, 6)
    s.caption('Chernobyl, em 1986, testou a promessa de transparência', 900)
    return s

def f30():
    s = Scene(seed=30)
    title(s, 'O DOMINÓ DE 1989', 'Os regimes do Leste Europeu caem em cadeia')
    pr = Proj(10, 32, 40.5, 56, (60, 190, 1300, 780))
    seq = [('POL', 'Polônia', 'jun', 4), ('HUN', 'Hungria', 'set', 3), ('CZE', 'Tchecoslováquia', 'nov', 1), ('SVK', '', '', 1), ('BGR', 'Bulgária', 'nov', 1), ('ROU', 'Romênia', 'dez', 0)]
    pal = {'POL': (70, 225, 255, 150), 'HUN': (70, 225, 255, 150), 'CZE': (70, 225, 255, 150), 'SVK': (70, 225, 255, 150), 'BGR': (70, 225, 255, 150), 'ROU': (70, 225, 255, 150)}
    pal.update({'RUS': (255, 72, 84, 90), 'UKR': (255, 72, 84, 90), 'BLR': (255, 72, 84, 90)})
    s.countries(pr, pal, only=['POL', 'HUN', 'CZE', 'SVK', 'BGR', 'ROU', 'DEU', 'AUT', 'UKR', 'BLR', 'RUS', 'SRB', 'HRV', 'BIH', 'GRC', 'TUR', 'ITA', 'FRA', 'CHE', 'DNK', 'SWE', 'LTU', 'LVA', 'MDA', 'ALB', 'MKD', 'MNE', 'SVN', 'EST', 'NOR', 'FIN', 'GBR', 'BEL', 'NLD', 'LUX'], ol=(60, 110, 190))
    from seq1 import draw_germany
    draw_germany(s, pr, west=(40, 110, 255, 100), east=(70, 225, 255, 150))
    labels = [('Polônia · jun', 19.5, 52.2), ('Hungria · set', 19.2, 47.1), ('RDA · nov', 12.4, 52.0), ('Tchecoslováquia · nov', 15.5, 49.7), ('Bulgária · nov', 25.2, 42.7), ('Romênia · dez', 25.0, 45.9)]
    for t, lo, la in labels:
        x, y = pr(lo, la)
        s.dot(x, y, 7, WH)
        s.text(x, y - 36, t, 22, WH, 'Bold', 'ma')
    s.text(1480, 330, '1989', 160, YE, 'ExtraBold', 'la')
    s.para(1480, 540, 'Em poucos meses, governos comunistas deixaram o poder em seis países.', 380, 30, WH, 'Medium')
    return s

FRAMES = [f21, f22, f23, f24, f25, f26, f27, f28, f29, f30]
