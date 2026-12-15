# -*- coding: utf-8 -*-
"""Pacote de stories Instagram @linhadafeoficial — Antífonas do Ó (17–23/dez/2026).
Decisão D-2 do proprietário (15/dez/2026): Alternativa C — híbrida do parecer
de 13/dez/2026. A peça única vive no site (secção do Advento, âncora
#antifonas-do-o); o ritmo diário vive nestes 7 stories, um por dia, pacote
único preparado e revisto numa só sessão (revisão 04: datas 17–23 conferidas
duas vezes; dias da semana verificados contra o calendário de 2026).
Publicação: dia a dia, 17–23/dez, ao abrigo da autorização permanente de
postagem (6/dez), ao lado dos stories da Novena de Natal — NÃO publicar o
pacote de uma vez.
Cada story: título do dia + frase da antífona (verbatim, Liturgia das Horas)
+ convite para a peça + remissão para o dia correspondente da Novena de
Natal (17/dez = Dia 2 … 23/dez = Dia 8).
Identidade da casa: creme #fbf9f4, tinta #1c1216, vermelho #9e1b30,
marca = cruz de favicon-512.png, tipografia Noto Serif / Noto Serif Display.
Formato story: 1080x1920."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.expanduser("~/workspace/linhadafe/auditoria/instagram")
os.makedirs(OUT, exist_ok=True)
F = "/usr/share/fonts/truetype/noto/"
SERIF   = F + "NotoSerif-Regular.ttf"
SERIF_B = F + "NotoSerif-Bold.ttf"
SERIF_I = F + "NotoSerif-Italic.ttf"
DISP_B  = F + "NotoSerifDisplay-Bold.ttf"
SANS_B  = F + "NotoSans-Bold.ttf"
SANS    = F + "NotoSans-Regular.ttf"

CREAM = (251, 249, 244)
INK   = (28, 18, 22)
RED   = (158, 27, 48)
MUTE  = (110, 96, 88)
LINE  = (221, 210, 186)

MARK = Image.open(os.path.expanduser("~/workspace/linhadafe/favicon-512.png")).convert("RGBA")

SW, SH = 1080, 1920
CX = SW // 2
MW = SW - 170

def font(path, size): return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def center_text(draw, cx, y, text, fnt, fill, lh=None):
    bbox = draw.textbbox((0, 0), "Ag", font=fnt)
    h = (bbox[3] - bbox[1]) if lh is None else lh
    for ln in text.split("\n"):
        w = draw.textlength(ln, font=fnt)
        draw.text((cx - w / 2, y), ln, font=fnt, fill=fill)
        y += h
    return y

def para_c(draw, cx, y, text, fnt, fill, maxw, lh):
    for ln in wrap(draw, text, fnt, maxw):
        w = draw.textlength(ln, font=fnt)
        draw.text((cx - w / 2, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def base(w, h):
    img = Image.new("RGB", (w, h), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([36, 36, w - 37, h - 37], outline=LINE, width=2)
    return img, d

def header(img, d, w, mark_h=110):
    m = MARK.copy(); m.thumbnail((mark_h, mark_h))
    img.paste(m, ((w - m.width) // 2, 84), m)
    return 84 + m.height + 30

def footer(d, w, h):
    txt = "A LINHA DA FÉ · linhadafe.com"
    f = font(SANS, 28)
    tw = d.textlength(txt, font=f)
    d.text(((w - tw) / 2, h - 130), txt, font=f, fill=MUTE)

# dia, data-extenso, semana, título, latim, frase verbatim (excerto), dia da novena
DIAS = [
    (17, "17 de dezembro", "quinta-feira", "Ó Sabedoria", "O Sapientia",
     "«Ó Sabedoria… oh vinde ensinar-nos o caminho da prudência!»", 2),
    (18, "18 de dezembro", "sexta-feira", "Ó Adonai", "O Adonai",
     "«Ó Adonai… vinde salvar-nos com o braço poderoso!»", 3),
    (19, "19 de dezembro", "sábado", "Ó Raiz de Jessé", "O Radix Jesse",
     "«Ó Raiz de Jessé… Vinde salvar-nos! Libertai-nos sem demora!»", 4),
    (20, "20 de dezembro", "domingo", "Ó Chave de Davi", "O Clavis David",
     "«Ó Chave de Davi… vinde logo e libertai o homem prisioneiro»", 5),
    (21, "21 de dezembro", "segunda-feira", "Ó Sol Nascente", "O Oriens",
     "«Ó Sol nascente justiceiro… vinde e iluminai os que jazem entre as trevas»", 6),
    (22, "22 de dezembro", "terça-feira", "Ó Rei das Nações", "O Rex Gentium",
     "«Ó Rei das nações… vinde e salvai esse homem tão frágil, que um dia criastes do barro da terra!»", 7),
    (23, "23 de dezembro", "quarta-feira", "Ó Emanuel", "O Emmanuel",
     "«Ó Emanuel… Vinde, enfim, para salvar-nos, ó Senhor e nosso Deus!»", 8),
]

for i, (dia, data_ext, semana, titulo, latim, frase, novena_dia) in enumerate(DIAS, start=1):
    img, d = base(SW, SH)
    y = header(img, d, SW, 110)
    y += 70
    y = center_text(d, CX, y, f"ANTÍFONAS DO Ó · DIA {i} DE 7", font(SANS_B, 38), RED) + 58
    y = center_text(d, CX, y, f"{data_ext} · {semana}", font(SANS, 34), MUTE) + 96
    fT = font(DISP_B, 104)
    for ln in wrap(d, titulo, fT, MW):
        y = center_text(d, CX, y, ln, fT, INK, 128)
    y += 26
    y = center_text(d, CX, y, latim, font(SERIF_I, 46), MUTE) + 84
    d.line([CX - 130, y, CX + 130, y], fill=RED, width=3)
    y += 74
    y = para_c(d, CX, y, frase, font(SERIF_I, 50), INK, MW, 76)
    y += 92
    y = center_text(d, CX, y, "Nas Vésperas de hoje, antes do Magnificat", font(SERIF, 38), INK) + 84
    y = para_c(d, CX, y, "A peça completa — os sete nomes de Cristo, dia a dia — está no site", font(SANS_B, 36), RED, MW, 54)
    y = para_c(d, CX, y, "Link na bio · linhadafe.com", font(SANS_B, 36), RED, MW, 54)
    y += 44
    y = center_text(d, CX, y, f"E hoje é também o Dia {novena_dia} da Novena de Natal", font(SANS, 33), MUTE)
    footer(d, SW, SH)
    img.save(f"{OUT}/story-antifonas-2026-12-{dia}.jpg", quality=92)
    print("story", dia)

print("done")
