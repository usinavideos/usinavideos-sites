"""Escudo Norte Basket — evolução em vetor do logo do @nortebasket.

Mantém a ideia original: escudo navy com contorno gelo, «NORTE» em letra serifada no topo,
bola ao centro, a nortada (ventos gelo) a atravessar o escudo e «BASKET» em arco na base.
Letras convertidas em curvas (não dependem de fontes). viewBox 0 0 600 640.
"""
import math, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

NAVY = "#0B1F3A"
DEEP = "#071426"
BLUE = "#1E5AA8"
MID = "#14427E"
ICE = "#A9D6F5"
WHITE = "#FFFFFF"

_FONT = None
FONT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "AlfaSlabOne-Regular.ttf")


def _font():
    global _FONT
    if _FONT is None:
        _FONT = TTFont(FONT_PATH)
    return _FONT


def _glyph(ch, x, y, size, rot=0.0):
    """Path SVG de uma letra com a base em (x, y), centrada em x, rodada rot graus."""
    f = _font()
    gs = f.getGlyphSet()
    name = f.getBestCmap()[ord(ch)]
    upm = f["head"].unitsPerEm
    s = size / upm
    adv = gs[name].width * s
    pen = SVGPathPen(gs)
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)
    # glifo: origem na base esquerda, y para cima -> centrar e virar
    ox = -adv / 2
    t = (s * ca, s * sa, s * sa * -1 * -1 if False else s * sa, -s * ca, 0, 0)
    # matriz: rotação * escala(s, -s), depois translação
    m = (s * ca, s * sa, s * sa, -s * ca, x + ox * ca, y + ox * sa)
    gs[name].draw(TransformPen(pen, m))
    return pen.getCommands(), adv


def _advance(ch, size):
    f = _font()
    gs = f.getGlyphSet()
    return gs[f.getBestCmap()[ord(ch)]].width * size / f["head"].unitsPerEm


def word_straight(txt, cx, base, size, track=0):
    widths = [_advance(c, size) for c in txt]
    total = sum(widths) + track * (len(txt) - 1)
    x = cx - total / 2
    out = []
    for c, w in zip(txt, widths):
        d, _ = _glyph(c, x + w / 2, base, size)
        out.append(d)
        x += w + track
    return " ".join(out)


def word_arc(txt, cx, cy, r, size, track=0, start_deg=None):
    """Letras ao longo de um arco (por baixo do centro, a sorrir)."""
    widths = [_advance(c, size) for c in txt]
    total = sum(widths) + track * (len(txt) - 1)
    span = total / r  # radianos
    ang = math.pi / 2 + span / 2  # começa à esquerda, por baixo
    out = []
    for c, w in zip(txt, widths):
        ang -= (w / 2) / r
        x = cx + r * math.cos(ang)
        y = cy + r * math.sin(ang)
        rot = math.degrees(ang) - 90
        d, _ = _glyph(c, x, y, size, rot)
        out.append(d)
        ang -= (w / 2 + track) / r
    return " ".join(out)


SHIELD = ("M96,96 L300,62 L504,96 L528,128 L528,330 C528,470 420,560 300,612 "
          "C180,560 72,470 72,330 L72,128 Z")
SHIELD_IN = ("M108,112 L300,82 L492,112 L510,136 L510,330 C510,458 410,540 300,590 "
             "C190,540 90,458 90,330 L90,136 Z")
PANEL = ("M150,210 L450,210 L470,236 L470,350 C470,440 395,500 300,536 "
         "C205,500 130,440 130,350 L130,236 Z")


def nortada(c=ICE, w=1.0):
    """Os ventos da nortada: duas rajadas que atravessam o escudo e enrolam por fora."""
    sw = lambda x: f'{x * w:g}'
    return (f'<g fill="none" stroke="{c}" stroke-linecap="round" stroke-linejoin="round">'
            # rajada direita (alta): entra pela direita, enrola por fora e atravessa a bola
            f'<path d="M170,312 C250,292 330,292 420,286 C500,280 548,262 552,226 C556,192 520,176 498,196 C482,212 494,236 514,230" stroke-width="{sw(22)}"></path>'
            f'<path d="M402,320 C460,318 520,318 556,292" stroke-width="{sw(9)}"></path>'
            # rajada esquerda (baixa): entra pela esquerda, enrola e atravessa a bola
            f'<path d="M430,402 C350,392 260,384 180,386 C100,388 48,410 46,446 C44,480 82,494 102,474 C118,458 104,434 84,442" stroke-width="{sw(22)}"></path>'
            f'<path d="M196,356 C140,352 84,354 44,374" stroke-width="{sw(9)}"></path>'
            f'</g>')


def bola(c_ball=MID, c_dark=DEEP, c_seam=WHITE):
    return (f'<circle cx="300" cy="345" r="128" fill="{c_ball}"></circle>'
            f'<path d="M300,217 A128,128 0 0 0 300,473 A100,128 0 0 1 300,217 Z" fill="{c_dark}" fill-opacity="0.45"></path>'
            f'<g fill="none" stroke-linecap="round">'
            f'<g stroke="{c_dark}" stroke-width="16">'
            f'<path d="M196,270 C260,300 340,300 412,262"></path>'
            f'<path d="M352,224 C318,300 318,390 360,462"></path>'
            f'<path d="M232,236 C200,300 214,396 268,466"></path>'
            f'<path d="M180,380 C250,352 350,350 424,382"></path></g>'
            f'<g stroke="{c_seam}" stroke-width="7">'
            f'<path d="M196,270 C260,300 340,300 412,262"></path>'
            f'<path d="M352,224 C318,300 318,390 360,462"></path>'
            f'<path d="M232,236 C200,300 214,396 268,466"></path>'
            f'<path d="M180,380 C250,352 350,350 424,382"></path></g></g>'
            f'<circle cx="300" cy="345" r="128" fill="none" stroke="{c_dark}" stroke-width="6"></circle>')


def escudo(uid="nb", mono=None, texto=True):
    """mono: None (cores), 'pos' (navy sobre claro) ou 'neg' (branco sobre escuro)."""
    if mono == "pos":
        sh, edge, panel, ball, dark, seam, wind, nf, ns, bf, bs = (NAVY, WHITE, NAVY, WHITE, NAVY, NAVY, WHITE, WHITE, NAVY, WHITE, NAVY)
        panel_c = NAVY
    elif mono == "neg":
        sh, edge, panel, ball, dark, seam, wind, nf, ns, bf, bs = (WHITE, NAVY, WHITE, NAVY, WHITE, WHITE, NAVY, NAVY, WHITE, NAVY, WHITE)
        panel_c = WHITE
    else:
        sh, edge, ball, dark, seam, wind, nf, ns, bf, bs = (DEEP, ICE, MID, DEEP, WHITE, ICE, BLUE, ICE, WHITE, BLUE)
        panel_c = NAVY
    p = [f'<path d="{SHIELD}" fill="{sh}"></path>',
         f'<path d="{SHIELD_IN}" fill="none" stroke="{edge}" stroke-width="7"></path>',
         f'<path d="{PANEL}" fill="{panel_c}"></path>']
    p.append(bola(ball, dark, seam))
    p.append(nortada(wind))
    if texto:
        n = word_straight("NORTE", 300, 186, 82, 0)
        p.append(f'<path d="{n}" fill="{nf}" stroke="{ns}" stroke-width="8" stroke-linejoin="round" paint-order="stroke"></path>')
        b = word_arc("BASKET", 300, 330, 196, 64, 1)
        p.append(f'<path d="{b}" fill="{bf}" stroke="{bs}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"></path>')
    return "".join(p)


def svg(inner, vb="0 0 600 640", w=None, h=None, label="Norte Basket"):
    size = f' width="{w}" height="{h}"' if w else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{size} role="img" aria-label="{label}">{inner}</svg>')
