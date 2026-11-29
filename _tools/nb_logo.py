"""Norte Basket — gerador das peças do logo (SVG)."""

ORANGE = "#E2582B"
BLACK = "#0E0E0E"
ANTH = "#2B2D30"
WHITE = "#FFFFFF"

# Monograma geométrico com chanfros (caixa 110 x 150)
N_PTS = [(0, 150), (0, 14), (14, 0), (34, 0), (78, 92), (78, 0), (110, 0),
         (110, 136), (96, 150), (76, 150), (32, 58), (32, 150)]
B_OUT = [(0, 0), (84, 0), (110, 22), (110, 62), (98, 75), (110, 88),
         (110, 128), (84, 150), (0, 150)]
B_C1 = [(32, 28), (72, 28), (80, 35), (80, 54), (72, 61), (32, 61)]
B_C2 = [(32, 89), (72, 89), (80, 96), (80, 115), (72, 122), (32, 122)]


def _poly(pts, ox, oy, s):
    return "M" + " L".join(f"{ox + x * s:g},{oy + y * s:g}" for x, y in pts) + " Z"


def monogram(ox, oy, s, gap, fill, stroke, sw, back=None):
    n = _poly(N_PTS, ox, oy, s)
    bx = ox + 110 * s + gap
    backing = f'<path d="{_poly(B_OUT, bx, oy, s)}" fill="{back}"></path>' if back else ""
    b = " ".join(_poly(p, bx, oy, s) for p in (B_OUT, B_C1, B_C2))
    st = (f' stroke="{stroke}" stroke-width="{sw:g}" stroke-linejoin="miter" paint-order="stroke"'
          if stroke else "")
    return (backing + f'<path d="{n}" fill="{fill}"{st}></path>'
            f'<path d="{b}" fill="{fill}" fill-rule="evenodd"{st}></path>')


SHIELD_OUT = "M40,20 L360,20 L380,40 L380,250 C380,350 300,420 200,460 C100,420 20,350 20,250 L20,40 Z"
SHIELD_IN = "M47,36 L353,36 L364,47 L364,250 C364,338 292,402 200,442 C108,402 36,338 36,250 L36,47 Z"


def seams(color, w, cy=180):
    return (f'<g fill="none" stroke="{color}" stroke-width="{w:g}">'
            f'<path d="M200,20 L200,460"></path>'
            f'<path d="M20,{cy} L380,{cy}"></path>'
            f'<path d="M96,20 Q176,{cy} 96,460"></path>'
            f'<path d="M304,20 Q224,{cy} 304,460"></path></g>')


def emblem(uid, outer=BLACK, field=ORANGE, seam=BLACK, letter=WHITE, lstroke=BLACK,
           band=BLACK, band_text=WHITE, banner=True, band_edge=None):
    """Emblema completo. viewBox 0 0 400 480."""
    p = [f'<defs><clipPath id="{uid}"><path d="{SHIELD_IN}"></path></clipPath></defs>',
         f'<path d="{SHIELD_OUT}" fill="{outer}"></path>',
         f'<path d="{SHIELD_IN}" fill="{field}"></path>',
         f'<g clip-path="url(#{uid})">{seams(seam, 7)}</g>']
    oy = 105 if banner else 118
    p.append(monogram(75, oy, 1, 30, letter, lstroke, 12, field))
    if banner:
        edge = f' stroke="{band_edge}" stroke-width="4"' if band_edge else ""
        p.append(f'<path d="M14,290 L386,290 L398,302 L398,348 L386,360 L14,360 L2,348 L2,302 Z" fill="{band}"{edge}></path>')
        p.append(f'<text x="200" y="343" text-anchor="middle" font-family="\'Barlow Condensed\', sans-serif" '
                 f'font-weight="800" font-size="52" letter-spacing="5" fill="{band_text}">NORTE BASKET</text>')
    return "".join(p)


TILE = "M44,0 L356,0 L400,44 L400,356 L356,400 L44,400 L0,356 L0,44 Z"


def icon(uid, field=ORANGE, seam=BLACK, letter=WHITE, lstroke=BLACK, tile=TILE):
    """Ícone: só o NB num azulejo chanfrado. viewBox 0 0 400 400."""
    s = 1.22
    gap = 34
    w = 110 * s * 2 + gap
    ox = (400 - w) / 2
    oy = (400 - 150 * s) / 2
    sm = (f'<g fill="none" stroke="{seam}" stroke-width="9">'
          f'<path d="M200,0 L200,400"></path><path d="M0,200 L400,200"></path>'
          f'<path d="M70,0 Q168,200 70,400"></path><path d="M330,0 Q232,200 330,400"></path></g>')
    return (f'<defs><clipPath id="{uid}"><path d="{tile}"></path></clipPath></defs>'
            f'<path d="{tile}" fill="{field}"></path>'
            f'<g clip-path="url(#{uid})">{sm}</g>'
            + monogram(ox, oy, s, gap, letter, lstroke, 14, field))


def svg(inner, vb, w=None, h=None, label="Norte Basket"):
    size = f' width="{w}" height="{h}"' if w else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{size} role="img" '
            f'aria-label="{label}">{inner}</svg>')


if __name__ == "__main__":
    import sys
    out = sys.argv[1]
    sheet = ['<rect width="2000" height="560" fill="#fff"></rect>',
             f'<g transform="translate(20,30)">{emblem("a")}</g>',
             f'<g transform="translate(440,30)">{emblem("b", banner=False)}</g>',
             f'<g transform="translate(860,60)">{icon("c")}</g>',
             f'<g transform="translate(1300,30)">{emblem("d", BLACK, WHITE, BLACK, BLACK, WHITE, BLACK, WHITE)}</g>',
             '<rect x="1700" width="300" height="560" fill="#0E0E0E"></rect>',
             f'<g transform="translate(1720,90) scale(.65)">{emblem("e", WHITE, BLACK, WHITE, WHITE, BLACK, WHITE, BLACK)}</g>',
             f'<g transform="translate(1300,500) scale(.1)">{icon("f")}</g>',
             f'<g transform="translate(1360,490) scale(.16)">{emblem("g")}</g>']
    open(out, "w").write(svg("".join(sheet), "0 0 2000 560", 2000, 560))


# ---------------------------------------------------------------- escudo navy (logo atual do @nortebasket, redesenhado em vetor)
NAVY = "#0B1F3A"
BLUE = "#1E5AA8"
ICE = "#A9D6F5"
BALL = "#E8772E"

SH = "M200,14 L372,58 L372,250 C372,350 300,420 200,466 C100,420 28,350 28,250 L28,58 Z"
SH_IN = "M200,32 L356,72 L356,250 C356,340 290,402 200,446 C110,402 44,340 44,250 L44,72 Z"


def escudo(uid, navy=NAVY, blue=BLUE, ice=ICE, white=WHITE, texto=True, ball="#163F73"):
    """Escudo Norte Basket (evolução em vetor do logo do @nortebasket). viewBox 0 0 400 480."""
    bc = "'Barlow Condensed', sans-serif"
    sw = (f'<g fill="none" stroke="{ice}" stroke-width="11" stroke-linecap="round">'
          f'<path d="M128,292 C78,300 46,262 66,232 C80,212 108,220 104,240"></path>'
          f'<path d="M272,292 C322,300 354,262 334,232 C320,212 292,220 296,240"></path></g>')
    p = [f'<defs><clipPath id="{uid}c"><circle cx="200" cy="250" r="86"></circle></clipPath></defs>',
         f'<path d="{SH}" fill="{navy}"></path>',
         f'<path d="{SH_IN}" fill="none" stroke="{ice}" stroke-width="6"></path>',
         f'<path d="M58,82 L200,46 L342,82 L342,150 L58,150 Z" fill="{blue}"></path>',
         sw,
         f'<circle cx="200" cy="250" r="86" fill="{ball}"></circle>',
         f'<g clip-path="url(#{uid}c)" fill="none" stroke="{ice}" stroke-width="6">'
         f'<path d="M200,160 L200,340"></path><path d="M110,250 L290,250"></path>'
         f'<path d="M142,172 Q186,250 142,328"></path><path d="M258,172 Q214,250 258,328"></path></g>',
         f'<circle cx="200" cy="250" r="86" fill="none" stroke="{white}" stroke-width="5"></circle>']
    if texto:
        p.append(f'<text x="200" y="140" text-anchor="middle" font-family="{bc}" font-weight="800" font-size="78" '
                 f'letter-spacing="5" fill="{white}" stroke="{navy}" stroke-width="3" paint-order="stroke">NORTE</text>')
        p.append(f'<g transform="rotate(-7 200 360)"><path d="M40,330 Q200,306 360,330 L374,362 L360,396 Q200,372 40,396 L26,362 Z" '
                 f'fill="{ice}" stroke="{navy}" stroke-width="5"></path>'
                 f'<text x="200" y="380" text-anchor="middle" font-family="{bc}" font-weight="800" font-size="56" '
                 f'letter-spacing="8" fill="{navy}">BASKET</text></g>')
    return "".join(p)
