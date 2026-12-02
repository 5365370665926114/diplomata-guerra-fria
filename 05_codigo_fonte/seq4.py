from lib import *
from seq1 import draw_germany, C_W, C_E

def f31():
    s = Scene(glow=((960, 600, 900, (20, 50, 130)),), seed=31)
    s.text(960, 110, '9 DE NOVEMBRO DE 1989', 44, YE, 'Bold', 'ma', ls=8)
    s.text(960, 190, 'O MURO DEIXA DE SER BARREIRA', 70, WH, 'ExtraBold', 'ma')
    for x0, x1 in ((120, 760), (1160, 1800)):
        for k in range(0, int(x1 - x0), 80):
            s.rect(x0 + k, 560, min(x0 + k + 76, x1), 760, RD, 3, fill=(30, 8, 16))
    s.line([(110, 560), (770, 560)], RD, 5); s.line([(1150, 560), (1810, 560)], RD, 5)
    for i in range(8):
        x = 815 + i * 46
        h = 170 + (i % 3) * 16
        person(s, x, 770 - (i % 2) * 22, h, WH if i % 3 else CY, 2.5)
    s.arrow((960, 450), (960, 520), YE, 5, 20)
    s.caption('Milhares atravessaram a fronteira na mesma noite')
    return s

def f32():
    s = Scene(seed=32)
    title(s, 'ALEMANHA REUNIFICADA', '3 de outubro de 1990')
    pr = Proj(5.5, 15.5, 47, 55.2, (160, 170, 860, 800))
    s.countries(pr, {'DEU': (70, 225, 255, 120)}, only=['DEU', 'POL', 'CZE', 'DNK', 'NLD', 'BEL', 'FRA', 'AUT', 'CHE', 'LUX'], ol={'DEU': CY})
    from seq1 import east_germany_polygon
    bd = [pr(*p) for p in east_germany_polygon()[:10]]
    s.line(bd, dim(RD, 0.7), 3, dash=(8, 12))
    s.text(1160, 280, '3 OUT', 150, WH, 'ExtraBold', 'la')
    s.text(1160, 450, '1990', 150, YE, 'ExtraBold', 'la')
    s.para(1160, 650, 'A antiga fronteira interna some do mapa e a Alemanha volta a ser um só país.', 560, 32, WH, 'Medium')
    s.dip(2, 500, 1760, 1040, back_a=0.4)
    return s

def f33():
    s = Scene(seed=33)
    title(s, 'O FIM DA URSS', '26 de dezembro de 1991')
    rep = ['RUS', 'UKR', 'BLR', 'EST', 'LVA', 'LTU', 'MDA', 'GEO', 'ARM', 'AZE', 'KAZ', 'UZB', 'TKM', 'TJK', 'KGZ']
    pal = [(70, 225, 255), (255, 206, 64), (255, 72, 84), (70, 140, 255), (238, 244, 255)]
    fills = {iso: pal[i % 5] + (120,) for i, iso in enumerate(rep)}
    pr = Proj(18, 180, 34, 78, (40, 190, 1500, 760))
    s.countries(pr, fills, only=rep + ['CHN', 'MNG', 'POL', 'FIN', 'NOR', 'SWE', 'TUR', 'IRN', 'AFG', 'ROU', 'HUN', 'SVK', 'PRK'], ol=(90, 140, 220))
    s.text(1600, 330, '1', 90, RD, 'ExtraBold', 'ma'); s.arrow((1600, 440), (1600, 520), WH, 4, 16)
    s.text(1600, 560, '15', 150, CY, 'ExtraBold', 'ma')
    s.text(1600, 720, 'países independentes', 32, WH, 'Bold', 'ma')
    s.caption('A União Soviética deixou de existir')
    return s

def f34():
    s = Scene(glow=((960, 540, 800, (20, 40, 110)),), seed=34)
    s.text(960, 92, 'DE 1947 A 1991', 36, GR, 'SemiBold', 'ma', ls=8)
    s.text(960, 220, '44', 400, WH, 'ExtraBold', 'ma')
    s.text(960, 660, 'ANOS DE TENSÃO', 64, CY, 'ExtraBold', 'ma', ls=6)
    s.arc(960, 480, 330, 150, 390, YE, 5)
    s.text(960, 770, 'sem um confronto direto entre as duas superpotências', 34, WH, 'Medium', 'ma', glow=False)
    s.dip(8, 700, 1620, 1040)
    s.dip(3, 700, 300, 1040) if False else None
    return s

def f35():
    s = Scene(seed=35)
    title(s, 'ARSENAIS HOJE', 'Ogivas nucleares no mundo (estimativas aproximadas)')
    for x, c, yr, n, h in ((560, RD, '1986', '≈ 64 mil', 560), (1360, BL, 'HOJE', '≈ 12 mil', 105)):
        s.rect(x - 130, 880 - h, x + 130, 880, c, 4, r=10, fill=dim(c, 0.25))
        s.text(x, 880 - h - 120, n, 80, WH, 'ExtraBold', 'ma')
        s.text(x, 910, yr, 40, c, 'ExtraBold', 'ma', ls=6)
    s.arrow((780, 520), (1130, 700), YE, 5, 20)
    radiation(s, 960, 400, 70, YE, 3)
    s.caption('Uma redução enorme, mas o risco não desapareceu', 975)
    return s

def f36():
    s = Scene(seed=36)
    title(s, 'O QUE FICOU DE LIÇÃO', 'Três marcas deixadas pela Guerra Fria')
    cards = [(380, CY, 'DIÁLOGO', 'Linha direta Moscou–Washington, criada em 1963'), (960, YE, 'LIMITES', 'Acordos como o SALT I (1972) e o INF (1987)'), (1540, RD, 'CUSTO HUMANO', 'Os conflitos indiretos mataram milhões fora do foco das potências')]
    for x, c, t, d in cards:
        s.panel(x - 260, 280, x + 260, 760, fill=(8, 20, 46, 215), line=dim(c, 0.9) + (255,))
        s.text(x, 380, t, 46, c, 'ExtraBold', 'mm')
        s.line([(x - 60, 430), (x + 60, 430)], c, 3)
        s.para(x, 480, d, 420, 30, WH, 'Medium', anchor='m')
    s.dip(5, 330, 1500, 1040, back_a=0.0) if False else None
    s.text(960, 880, 'E você, o que acha que mais pesou?', 38, YE, 'Bold', 'ma')
    return s

def f37():
    s = Scene(glow=((480, 540, 700, (20, 50, 130)), (1440, 540, 700, (60, 40, 10))), seed=37)
    s.text(960, 120, 'O QUE EVITOU A TERCEIRA GUERRA MUNDIAL?', 52, WH, 'ExtraBold', 'ma')
    for x, c, t, d in ((420, BL, 'DISSUASÃO', 'O medo da retaliação tornou o ataque inviável'), (1500, YE, 'SORTE', 'Falhas técnicas e alarmes falsos quase causaram um desastre')):
        s.panel(x - 300, 290, x + 300, 780, fill=(8, 20, 46, 215), line=dim(c, 0.9) + (255,))
        s.text(x, 400, t, 70, c, 'ExtraBold', 'mm')
        s.line([(x - 70, 460), (x + 70, 460)], c, 3)
        s.para(x, 520, d, 480, 32, WH, 'Medium', anchor='m')
    s.dip(4, 760, 960, 1040)
    return s

def f38():
    s = Scene(glow=((700, 520, 700, (70, 14, 24)),), seed=38)
    title(s, '26 DE SETEMBRO DE 1983', 'Um alarme, um oficial e uma decisão')
    s.panel(110, 260, 1010, 780, fill=(14, 6, 12, 240), line=(255, 72, 84, 255), w=3)
    s.text(560, 330, 'ALERTA', 90, RD, 'ExtraBold', 'mm', ls=14)
    s.text(560, 450, 'LANÇAMENTO DE MÍSSEIS DETECTADO', 28, WH, 'Bold', 'mm')
    for i in range(5):
        x = 260 + i * 100
        missile(s, x + 25, 700, 160, RD, -90, 3)
    s.circle(560, 560, 70, RD, 2)
    s.text(1090, 290, 'Stanislav Petrov', 52, WH, 'ExtraBold', 'la')
    s.text(1090, 360, 'oficial soviético de plantão', 30, CY, 'Bold', 'la')
    s.para(1090, 440, 'Ele suspeitou que o alerta fosse falso e não o tratou como ataque real. Os sensores haviam confundido reflexos do sol em nuvens.', 700, 32, WH, 'Medium')
    s.dip(7, 520, 1760, 1040, back_a=0.0) if False else None
    s.caption('Era um falso alarme', 985)
    return s

def thumb(s, x, y, c=YE, k=1.0):
    s.rect(x - 70 * k, y - 10 * k, x - 28 * k, y + 70 * k, c, 4, r=6)
    s.poly([(x - 20 * k, y - 4 * k), (x + 10 * k, y - 70 * k), (x + 34 * k, y - 62 * k), (x + 26 * k, y - 10 * k), (x + 78 * k, y - 10 * k), (x + 70 * k, y + 66 * k), (x - 20 * k, y + 70 * k)], c, 4, closed=True)

def bell(s, x, y, c=RD, k=1.0):
    s.arc(x, y - 6 * k, 46 * k, 180, 360, c, 4)
    s.line([(x - 46 * k, y - 6 * k), (x - 62 * k, y + 40 * k), (x + 62 * k, y + 40 * k), (x + 46 * k, y - 6 * k)], c, 4)
    s.circle(x, y + 62 * k, 11 * k, c, 4)

def f39():
    s = Scene(glow=((960, 520, 900, (20, 45, 120)),), seed=39)
    s.dip(8, 760, 960, 1030, back_a=0.6)
    thumb(s, 420, 440, YE, 1.8); bell(s, 1500, 440, RD, 1.8)
    s.text(420, 600, 'LIKE', 40, YE, 'ExtraBold', 'ma', ls=6)
    s.text(1500, 600, 'INSCREVA-SE', 40, RD, 'ExtraBold', 'ma', ls=6)
    s.caption('Se você chegou até aqui, deixa o like e se inscreve no canal.', 985, 42)
    return s

def f40():
    s = Scene(glow=((960, 520, 900, (14, 36, 100)),), seed=40)
    s.dip(1, 780, 960, 1030, back_a=0.6)
    s.caption('Isso ajuda muito o Diplomata a continuar trazendo conteúdos como esse. Até o próximo vídeo.', 985, 34)
    return s

FRAMES = [f31, f32, f33, f34, f35, f36, f37, f38, f39, f40]
