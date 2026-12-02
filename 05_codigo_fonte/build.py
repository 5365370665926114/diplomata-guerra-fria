import os, shutil, zipfile
from PIL import Image, ImageDraw, ImageFont
import seq1, seq2, seq3, seq4
from lib import F as _F

ROOT = '/home/claude/pkg/Diplomata_Guerra_Fria'
if os.path.exists('/home/claude/pkg'):
    shutil.rmtree('/home/claude/pkg')
SEQ = [('sequencia_1_contextualizacao', 'SEQUÊNCIA 1 — CONTEXTUALIZAÇÃO', seq1.FRAMES),
       ('sequencia_2_historia_e_acontecimentos', 'SEQUÊNCIA 2 — HISTÓRIA E ACONTECIMENTOS', seq2.FRAMES),
       ('sequencia_3_analise_e_explicacao', 'SEQUÊNCIA 3 — ANÁLISE E EXPLICAÇÃO', seq3.FRAMES),
       ('sequencia_4_conclusao', 'SEQUÊNCIA 4 — CONCLUSÃO', seq4.FRAMES)]

# titulo, personagem, movimento, transicao, sfx, narracao
D = [
 ('Gancho: 13 dias', 'Pose 3 (pensativo), à direita', 'O número 13 entra com escala 1,15→1,0 e brilho amarelo pulsando; anéis vermelhos expandem atrás do personagem; câmera avança 4% em 6 s.', 'Corte seco de entrada (sem vinheta).', 'Batida grave + pulso de sonar a cada anel.', 'Em outubro de 1962, o mundo ficou 13 dias a um erro de distância de uma guerra nuclear.'),
 ('Mundo em dois blocos', 'Não utilizado', 'Países surgem por região (leste→oeste, 0,6 s) e pintam-se de azul, vermelho e amarelo; legenda sobe com fade. Pan lento 2% da esquerda para a direita.', 'Dissolve de 10 frames a partir do cartão anterior.', 'Whoosh suave em cada cor; drone contínuo baixo.', 'Depois da Segunda Guerra, o planeta se dividiu entre dois grandes blocos de poder.'),
 ('Duas superpotências', 'Não utilizado', 'Os dois edifícios se desenham em traço; números contam de 0 até ~27.000 e ~3.300 em 1,2 s; barras crescem com ease-out. Linha central pisca no "VS".', 'Wipe horizontal azul→vermelho.', 'Tick de contador + impacto no "VS".', 'Os Estados Unidos tinham muito mais ogivas, mas a União Soviética já podia causar um dano imenso.'),
 ('A Cortina de Ferro', 'Pose 6 (ajustando a gravata), à direita', 'Mapa faz zoom de 100%→112% sobre a Europa; a linha tracejada amarela é traçada de Stettin a Trieste em 1,5 s; rótulos aparecem nas pontas.', 'Zoom-through a partir do mapa mundi.', 'Risco de caneta/neon ao traçar a linha.', 'Churchill descreveu uma cortina que descia de Stettin, no Báltico, até Trieste, no Adriático.'),
 ('Berlim dividida', 'Pose 5 (apontando para o espectador), à direita', 'A Alemanha se divide em azul/vermelho de cima para baixo; linha de chamada leva de Berlim ao diagrama dos quatro setores, que se preenche em sentido horário.', 'Match-cut: ponto de Berlim vira centro do diagrama.', 'Estalo de divisão + som de relógio.', 'Berlim ficava dentro da Alemanha Oriental, mas foi dividida entre quatro potências.'),
 ('Linha do tempo', 'Não utilizado', 'Seta cresce da esquerda para a direita; cada marco sobe/desce com stagger de 8 frames e o ano ganha brilho. Câmera acompanha em travelling horizontal de 3%.', 'Whip pan para a direita.', 'Clique suave por marco.', 'Foram 44 anos de tensão, com crises, guerras indiretas e uma corrida armamentista.'),
 ('Guerra sem guerra direta', 'Não utilizado', 'Marcadores pulsam em sequência cronológica; cada anel expande e some (1 s); legenda inferior aparece depois do último ponto.', 'Dissolve cruzado.', 'Pulsos de sonar com pitches diferentes.', 'Os dois lados quase nunca se enfrentaram diretamente, mas disputaram cada conflito por aliados.'),
 ('Corrida pela bomba', 'Não utilizado', 'A linha se acende de 1945 a 1964; cada símbolo de radiação gira 120° ao aparecer e se fixa. Brilho aumenta a cada país.', 'Corte no tempo (match com o ano).', 'Ignição suave + sino metálico por país.', 'Em 19 anos, cinco países passaram a ter a bomba atômica.'),
 ('Duas alianças', 'Não utilizado', 'Escudos se desenham em traço; os números 12 e 8 contam de 0 ao valor final; o "VS" pulsa uma vez.', 'Wipe vertical.', 'Impacto metálico em cada escudo.', 'Em 1949 nasceu a OTAN; em 1955, o Pacto de Varsóvia respondeu.'),
 ('Volte a 1945', 'Pose 2 (mão estendida), à direita', 'Relógio gira anticlockwise acelerando; "1945" entra com blur de movimento e estabiliza; personagem faz leve aproximação de 6%.', 'Rewind visual (blur radial) para a sequência 2.', 'Som de fita retrocedendo.', 'Para entender 1962, precisamos voltar a 1945.'),
 ('Ialta', 'Não utilizado', 'Os três bustos entram da esquerda com stagger; a mesa se desenha; os quatro pontos surgem um a um no painel (0,5 s cada).', 'Corte com pulso de luz.', 'Murmúrio de sala + tick por ponto.', 'Em fevereiro de 1945, Roosevelt, Churchill e Stalin decidiram o futuro da Europa.'),
 ('Doutrina Truman', 'Não utilizado', 'A página entra com leve tilt (3°→0°); manchete é digitada por linhas; mapa de Grécia e Turquia acende em vermelho; parallax de 2% no papel.', 'Pan vertical.', 'Impressora/rotativa curta.', 'Em março de 1947, Truman pediu 400 milhões de dólares para Grécia e Turquia.'),
 ('Plano Marshall', 'Pose 4 (mãos abertas), à direita', 'Barras crescem em sequência com ease-out e os valores sobem junto; personagem entra por fade e leve deslocamento lateral.', 'Slide lateral.', 'Tick de contagem + sino por barra.', 'Os Estados Unidos injetaram cerca de 13 bilhões de dólares para reconstruir a Europa Ocidental.'),
 ('Ponte aérea', 'Não utilizado', 'Aviões percorrem a rota tracejada Frankfurt→Berlim em loop; os números contam até ~270 mil voos e ~2,3 milhões de toneladas.', 'Dissolve.', 'Motores distantes em loop baixo.', 'Durante o bloqueio, aviões abasteceram Berlim por quase onze meses.'),
 ('Guerra da Coreia', 'Pose 1 (mão na nuca), à direita', 'Zoom na península 100%→108%; paralelo 38 é traçado; texto "Armistício" entra com revelação por máscara.', 'Zoom out até o mapa regional.', 'Pulso grave no traçado do paralelo.', 'A guerra terminou em armistício, e a península seguiu dividida.'),
 ('Muro de Berlim', 'Não utilizado', 'O anel vermelho é traçado em 2 s; torres acendem em amarelo uma a uma; números 155 e 28 contam até o valor final.', 'Corte match no anel.', 'Concreto pesado + tic de torres.', 'Em agosto de 1961, um muro de 155 quilômetros isolou Berlim Ocidental.'),
 ('Mísseis em Cuba', 'Pose 6 (ajustando a gravata), à direita', 'Círculos de alcance crescem a partir de Cuba (2.000→4.500 km, 1,4 s); cidades acendem quando atingidas; câmera recua 4%.', 'Zoom-through da Flórida.', 'Sonar crescente + alerta curto.', 'Mísseis em Cuba colocavam as cidades americanas ao alcance de ataques.'),
 ('Treze dias', 'Não utilizado', 'A seta cresce de 16 a 28 de outubro; datas pulsam em sequência; câmera acompanha com travelling.', 'Whip pan.', 'Relógio acelerando + batida a cada data.', 'De 16 a 28 de outubro, cada dia podia mudar o destino do mundo.'),
 ('Vietnã', 'Não utilizado', 'A curva é desenhada da esquerda para a direita; ao atingir 1968 o ponto cresce e o tag aparece; eixo Y respira levemente.', 'Dissolve.', 'Tom ascendente na subida; queda ao fim da curva.', 'A presença americana cresceu até quase 540 mil militares em 1968.'),
 ('Afeganistão', 'Não utilizado', 'Seta amarela entra pelo norte; o país preenche em vermelho; números sobem em sequência (9 anos, ~15 mil).', 'Corte seco com flash vermelho.', 'Rumor de helicópteros distante.', 'A invasão de 1979 virou uma guerra longa e desgastante para a União Soviética.'),
 ('Dois sistemas', 'Não utilizado', 'Os painéis abrem das bordas ao centro; linhas de comparação se desenham e o texto entra com stagger de 10 frames.', 'Wipe central.', 'Clique de cartão + whoosh baixo.', 'Cada lado defendia uma forma diferente de organizar economia, política e sociedade.'),
 ('Destruição mútua', 'Pose 4 (mãos abertas), à direita', 'A matriz é montada célula a célula; as células vermelhas pulsam; a frase amarela entra por último.', 'Dissolve.', 'Tick de seleção + pulso grave nas células vermelhas.', 'Se alguém atacasse, os dois lados seriam destruídos; por isso atacar primeiro não compensava.'),
 ('Estoques nucleares', 'Não utilizado', 'As duas curvas são desenhadas juntas; legenda aparece depois; o cruzamento do fim dos anos 1970 recebe brilho extra.', 'Slide lateral.', 'Tom crescente por curva.', 'Os arsenais cresceram até que o soviético ultrapassou o americano.'),
 ('Três estratégias', 'Não utilizado', 'Os três painéis entram em cascata; ícones se desenham em traço (contenção, dissuasão, distensão).', 'Dissolve.', 'Clique + whoosh em cada painel.', 'Contenção, dissuasão e distensão foram as três ideias que guiaram essa disputa.'),
 ('Guerras por procuração', 'Não utilizado', 'Linhas partem dos dois polos e chegam a cada conflito com stagger; textos de apoio aparecem ao toque das linhas.', 'Match-cut nos polos.', 'Pulsos alternando azul e vermelho.', 'Em vários países, as potências apoiaram lados opostos sem se enfrentar diretamente.'),
 ('Corrida espacial', 'Não utilizado', 'Os três cartões entram em sequência cronológica; os ícones animam (satélite orbita, astronauta acende, Lua ganha bandeira).', 'Wipe lateral.', 'Bip do Sputnik estilizado + tom de rádio.', 'A disputa também foi parar no espaço: satélite, primeiro humano e a chegada à Lua.'),
 ('A guerra nas sombras', 'Pose 10 (dedo nos lábios), ao centro', 'Rede de nós se conecta em torno do personagem; olhos dos cartões piscam; câmera faz aproximação suave de 4%.', 'Dissolve escuro.', 'Respiração grave + estática leve.', 'Enquanto isso, CIA e KGB travavam uma guerra silenciosa de espionagem.'),
 ('Por que a URSS cedeu', 'Pose 9 (mão na cabeça), à direita', 'Caixas entram da esquerda para a direita; setas se desenham; a última caixa vermelha pulsa.', 'Dissolve.', 'Cliques sequenciais + pulso grave final.', 'Uma economia pouco eficiente e gastos militares altos aprofundaram a escassez.'),
 ('Gorbachev', 'Não utilizado', 'Título entra com revelação por máscara; painéis abrem; ícones (olho e engrenagem) se desenham em traço.', 'Dissolve.', 'Toque de piano suave e curto.', 'Em 1985, Gorbachev assumiu e abriu caminho para reformas de transparência e reestruturação.'),
 ('O dominó de 1989', 'Não utilizado', 'Países acendem em ordem cronológica; rótulos sobem com cada acendimento; "1989" entra por último com escala.', 'Zoom out do mapa.', 'Dominós caindo em cadeia (curto).', 'Em 1989, regimes comunistas caíram em seis países do Leste Europeu.'),
 ('A noite do Muro', 'Não utilizado', 'Os blocos do muro se abrem ao centro; as pessoas atravessam em fila; seta amarela marca a passagem.', 'Flash branco suave.', 'Multidão ao fundo + sino ao abrir o muro.', 'Em 9 de novembro de 1989, o Muro de Berlim deixou de ser uma barreira.'),
 ('Alemanha unida', 'Pose 2 (mão estendida), à direita', 'A fronteira interna tracejada some em fade e o país se unifica em ciano; data entra com escala.', 'Dissolve.', 'Acorde ascendente suave.', 'Em 3 de outubro de 1990, a Alemanha voltou a ser um só país.'),
 ('Fim da URSS', 'Não utilizado', 'Mapa se fragmenta em 15 cores; número 1 vira 15 com contagem; câmera recua 3%.', 'Corte com flash vermelho.', 'Vidro rachando suavemente.', 'Em dezembro de 1991, a União Soviética deixou de existir.'),
 ('44 anos', 'Pose 8 (braços cruzados), à direita', 'Arco amarelo é traçado em volta do número; o 44 entra com contagem de 0 a 44; personagem faz leve respiração (escala 1%).', 'Dissolve.', 'Batida grave final.', 'Foram 44 anos de tensão sem um confronto direto entre as superpotências.'),
 ('Arsenais hoje', 'Não utilizado', 'Barras crescem; seta amarela liga os valores; símbolo de radiação gira ao centro.', 'Slide vertical.', 'Contador + tom que cai na barra menor.', 'O arsenal mundial caiu muito desde 1986, mas ainda é enorme.'),
 ('Lições', 'Não utilizado', 'Cartões entram em cascata; a pergunta amarela surge por último com leve respiração.', 'Dissolve.', 'Clique suave por cartão.', 'A era deixou três marcas: diálogo, limites para as armas e um custo humano gigantesco.'),
 ('Pergunta final', 'Pose 4 (mãos abertas), ao centro', 'Os dois painéis entram pelas laterais e se encontram no personagem; destaque alterna entre os dois a cada 1 s.', 'Dissolve.', 'Pulso grave e silêncio breve.', 'Foi a dissuasão ou foi sorte? A resposta continua em debate.'),
 ('Petrov, 1983', 'Não utilizado', 'O painel de alerta pisca em vermelho; mísseis aparecem um a um; ao final, o alerta muda para "falso alarme".', 'Corte seco com apagão.', 'Alarme + silêncio súbito.', 'Em 1983, um oficial soviético duvidou de um alarme e o tratou como falso.'),
 ('Encerramento 1/2', 'Pose 8 (braços cruzados), ao centro', 'Ícones de like e sino entram laterais com escala elástica discreta; legenda no rodapé.', 'Continua direto.', 'Clique suave.', 'Se você chegou até aqui, deixa o like e se inscreve no canal.'),
 ('Encerramento 2/2', 'Pose 1 (mão na nuca), ao centro', 'Personagem em plano calmo; legenda no rodapé; fade para preto nos últimos 12 frames.', 'Fade para preto.', 'Acorde final suave.', 'Isso ajuda muito o Diplomata a continuar trazendo conteúdos como esse. Até o próximo vídeo.'),
]

os.makedirs(ROOT + '/01_storyboards', exist_ok=True)
os.makedirs(ROOT + '/03_descricao_das_cenas', exist_ok=True)
os.makedirs(ROOT + '/04_personagem_referencia', exist_ok=True)
os.makedirs(ROOT + '/05_codigo_fonte', exist_ok=True)

def font(size, w='Regular'):
    return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % w, size)

n = 0
for si, (folder, name, frames) in enumerate(SEQ):
    os.makedirs(f'{ROOT}/02_frames/{folder}', exist_ok=True)
    thumbs = []
    for f in frames:
        n += 1
        t = D[n - 1][0]
        slug = ''.join(c if c.isalnum() else '_' for c in t.lower().replace('ã', 'a').replace('ç', 'c').replace('é', 'e').replace('í', 'i').replace('ó', 'o').replace('ú', 'u').replace('õ', 'o').replace('â', 'a').replace('ê', 'e'))
        slug = '_'.join(x for x in slug.split('_') if x)
        path = f'{ROOT}/02_frames/{folder}/frame_{n:02d}_{slug}.png'
        im = f().render(path)
        thumbs.append((n, t, im))
        print(n, t, flush=True)
    # storyboard sheet
    tw, th, m = 680, 383, 40
    Wd, Hd = 5 * tw + 6 * m, 150 + 2 * (th + 100) + 3 * m
    sh = Image.new('RGB', (Wd, Hd), (4, 9, 22))
    d = ImageDraw.Draw(sh)
    d.text((m, 40), name, font=font(54, 'ExtraBold'), fill=(238, 244, 255))
    d.line([(m, 112), (m + 120, 112)], fill=(70, 225, 255), width=5)
    d.text((Wd - m, 52), 'DIPLOMATA · Prancha %d de 4' % (si + 1), font=font(30, 'Medium'), fill=(110, 135, 170), anchor='ra')
    for i, (num, t, im) in enumerate(thumbs):
        x = m + (i % 5) * (tw + m); y = 150 + (i // 5) * (th + 100 + m)
        sh.paste(im.resize((tw, th), Image.LANCZOS), (x, y))
        d.rectangle([x - 2, y - 2, x + tw + 1, y + th + 1], outline=(40, 85, 150), width=2)
        d.text((x, y + th + 14), f'{num:02d}', font=font(34, 'ExtraBold'), fill=(255, 206, 64))
        d.text((x + 62, y + th + 18), t, font=font(28, 'SemiBold'), fill=(238, 244, 255))
        d.text((x, y + th + 60), D[num - 1][1], font=font(22, 'Medium'), fill=(110, 135, 170))
    sh.save(f'{ROOT}/01_storyboards/prancha_{si + 1}_{folder[12:]}.png', optimize=True)

# descriptions
md = ['# Descrição das cenas — Diplomata (tema de exemplo: Guerra Fria)\n',
      'Especificação geral de animação (aplicada a todas as cenas):\n',
      '- 1920×1080, 16:9, 60 FPS.',
      '- Entradas: ease-out (cubic-bezier 0,22 / 1 / 0,36 / 1), 18–24 frames; stagger de 6–10 frames entre elementos.',
      '- Câmera: deriva contínua de 2–4% de escala por cena; parallax com grade de fundo a 0,3x, gráficos a 1x e personagem a 1,3x.',
      '- Brilho neon: pulsação senoidal de 2 s com amplitude baixa; textos principais com glow suave.',
      '- Personagem Diplomata: sempre as poses originais, sem rosto, boca ou lip-sync; só escala, posição, luz de fundo e sombra mudam.',
      '- Duração sugerida por cena: 4–8 s, alinhada à narração.',
      '- Sem introdução, sem vinheta e sem animação de logotipo.\n']
for si, (folder, name, frames) in enumerate(SEQ):
    md.append(f'\n## {name}\n')
    for k in range(len(frames)):
        num = si * 10 + k + 1
        t, pers, mov, tr, sfx, nar = D[num - 1]
        md.append(f'### Frame {num:02d} — {t}\n')
        md.append(f'- **Personagem:** {pers}')
        md.append(f'- **Movimento e efeitos:** {mov}')
        md.append(f'- **Transição:** {tr}')
        md.append(f'- **Som:** {sfx}')
        md.append(f'- **Narração sugerida:** {nar}\n')
open(f'{ROOT}/03_descricao_das_cenas/descricao_cenas.md', 'w', encoding='utf-8').write('\n'.join(md))

# character references
shutil.copy('/mnt/user-data/uploads/9de83b6e-d18c-4e57-95a5-da3eb6ff9093.png', f'{ROOT}/04_personagem_referencia/personagem_diplomata_original.png')
for i in range(1, 11):
    shutil.copy(f'/home/claude/work/poses/pose{i:02d}.png', f'{ROOT}/04_personagem_referencia/pose_{i:02d}.png')
for fn in ('lib.py', 'seq1.py', 'seq2.py', 'seq3.py', 'seq4.py', 'build.py'):
    shutil.copy(f'/home/claude/work/{fn}', f'{ROOT}/05_codigo_fonte/{fn}')

open(f'{ROOT}/README.md', 'w', encoding='utf-8').write('''# Diplomata — pacote de identidade visual e storyboard

Tema de exemplo usado para demonstrar a linguagem visual: **Guerra Fria** (você não indicou um assunto).
Troque o conteúdo de cada frame mantendo a mesma linguagem: fundo azul-marinho, traço neon, rótulos pequenos, legendas em negrito, personagem como presença recorrente.

- `01_storyboards/` — 4 pranchas, 10 frames cada
- `02_frames/` — 40 frames em 1920×1080 (PNG), em 4 pastas
- `03_descricao_das_cenas/descricao_cenas.md` — movimento, transição, som e narração de cada cena
- `04_personagem_referencia/` — imagem original e as 10 poses recortadas (fundo transparente)
- `05_codigo_fonte/` — scripts Python usados para gerar os frames

Regras seguidas: sem introdução nem vinheta; personagem sem alterações, sem rosto/boca inventados e sem lip-sync; encerramento obrigatório nos frames 39 e 40.

Valores numéricos (ogivas, tropas, ajuda do Plano Marshall etc.) são estimativas aproximadas e devem ser conferidas antes da publicação.
''')

os.makedirs('/mnt/user-data/outputs', exist_ok=True)
zp = '/mnt/user-data/outputs/Diplomata_Guerra_Fria.zip'
if os.path.exists(zp): os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for dp, dn, fn in os.walk('/home/claude/pkg'):
        for f in fn:
            full = os.path.join(dp, f)
            z.write(full, os.path.relpath(full, '/home/claude/pkg'))
print('ZIP', os.path.getsize(zp) / 1e6, 'MB')
