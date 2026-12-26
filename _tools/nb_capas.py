"""Capas gráficas (1200x675) para as notícias do Norte Basket que não têm foto nem vídeo próprios.
Desenho: fundo navy, linhas do campo, escudo NB, etiqueta, título e data. Sem fotos de atletas.
Uso: chamado por nortebasket.py (capa_gerada(n)). Requer cairocffi, rsvg-convert e as fontes Barlow em ~/.fonts.
"""
import os, subprocess, math, hashlib
import cairocffi as cairo

W, H = 1200, 675
NAVY, A, LINE = (8/255, 22/255, 41/255), (22/255, 50/255, 90/255), (35/255, 64/255, 107/255)
ICE, BOLA = (169/255, 214/255, 245/255), (232/255, 119/255, 46/255)


def _escudo_png(out_dir, nb):
    p = '/tmp/_nb_escudo-capa.png'
    if not os.path.exists(p):
        s = '/tmp/_nb_escudo-capa.svg'
        open(s, 'w').write(nb.svg(nb.escudo('capa'), '60 50 480 570', 480, 570))
        subprocess.run(['rsvg-convert', '-w', '400', s, '-o', p], check=True)
        os.remove(s)
    return p


def _linhas(ctx, txt, fam, size, maxw):
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    out, cur = [], ''
    for w in txt.split():
        t = (cur + ' ' + w).strip()
        if ctx.text_extents(t)[4] > maxw and cur:
            out.append(cur); cur = w
        else:
            cur = t
    if cur:
        out.append(cur)
    return out


def desenhar(path, etiqueta, categoria, data_txt, out_dir, nb):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf)
    c.set_source_rgb(*NAVY); c.paint()
    # meio-campo à direita: garrafão, linha de 3 pontos, círculo
    c.set_line_width(4); c.set_source_rgb(*LINE)
    bx = W - 40
    c.rectangle(bx - 300, H/2 - 150, 300, 300); c.stroke()
    c.arc(bx - 300, H/2, 120, math.pi/2, 3*math.pi/2); c.stroke()
    c.move_to(bx, 40); c.line_to(bx - 160, 40)
    c.arc_negative(bx - 160, H/2, H/2 - 40, -math.pi/2, math.pi/2); c.line_to(bx, H - 40); c.stroke()
    c.arc(bx - 60, H/2, 18, 0, 2*math.pi); c.stroke()
    # faixa de cor à esquerda
    c.set_source_rgb(*BOLA); c.rectangle(0, 0, 12, H); c.fill()
    # escudo
    img = cairo.ImageSurface.create_from_png(_escudo_png(out_dir, nb))
    s = 300 / img.get_height()
    c.save(); c.translate(W - 40 - img.get_width()*s - 60, H/2 - 150); c.scale(s, s)
    c.set_source_surface(img, 0, 0); c.paint_with_alpha(.95); c.restore()
    # texto: categoria grande, detalhe da etiqueta e data (o título fica no HTML, não na imagem)
    x, maxw = 72, 700
    partes = [t.strip() for t in etiqueta.split('·')]
    cat = categoria.upper()
    def limpa(t):
        tl = t.lower()
        for pre in (categoria.lower() + ' do ', categoria.lower() + ' da ', categoria.lower() + ' · '):
            if tl.startswith(pre):
                t = t[len(pre):]
                return t[:1].upper() + t[1:]
        return t
    det = ' · '.join(limpa(p) for p in partes if p.lower() != categoria.lower()) or partes[0]
    size = 150
    while True:
        c.select_font_face('Barlow Condensed ExtraBold'); c.set_font_size(size)
        if c.text_extents(cat)[4] <= maxw or size <= 80:
            break
        size -= 6
    c.set_source_rgb(1, 1, 1); c.move_to(x - 4, 250); c.show_text(cat)
    c.set_source_rgb(*BOLA); c.rectangle(x, 290, 72, 7); c.fill()
    c.set_source_rgb(*ICE)
    ls = _linhas(c, det.upper(), 'Barlow Condensed SemiBold', 46, maxw)[:3]
    y = 370
    for l in ls:
        c.move_to(x, y); c.show_text(l); y += 52
    c.set_source_rgb(1, 1, 1)
    c.select_font_face('Barlow Condensed SemiBold'); c.set_font_size(30)
    c.move_to(x, H - 60); c.show_text(f'NORTE BASKET  ·  {data_txt.upper()}')
    png = path[:-4] + '.png'
    surf.write_to_png(png)
    subprocess.run(['convert', png, '-quality', '86', '-strip', path], check=True)
    os.remove(png)


def capa_gerada(n, out_dir, nb, categoria):
    """Devolve o caminho web (sem extensão) da capa gerada para a notícia n, criando-a se faltar ou se o texto mudou."""
    d = os.path.join(out_dir, 'img', 'capas'); os.makedirs(d, exist_ok=True)
    h = hashlib.md5(('v3' + n['etiqueta'] + categoria + n['data_txt']).encode()).hexdigest()[:8]
    nome = f"{n['slug']}-{h}"
    p = os.path.join(d, nome + '.jpg')
    if not os.path.exists(p):
        for f in os.listdir(d):
            if f.startswith(n['slug'] + '-'):
                os.remove(os.path.join(d, f))
        desenhar(p, n['etiqueta'], categoria, n['data_txt'], d, nb)
    return f'/nortebasket/img/capas/{nome}'
