#!/usr/bin/env python3
"""Web Stories do Norte Basket (AMP) → web-stories/nb-<slug>/index.html

Cada story: dict em STORIES com páginas (foto, tag, título, texto). Fotos em web-stories/nb-<slug>/img/.
Depois: python3 _tools/stories_strip.py && sitemap. Factos só de fonte confirmada (FPB, placar, ficha).
"""
import html, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_escudo import escudo, svg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://usinavideos.pt'
LOGO = BASE + '/nortebasket/img/nb-logo-512.png'
e = html.escape

STORIES = [
    dict(slug='nb-cdjr-naval-2026-11-29', data='2026-11-29',
         titulo='Naval vence o CD José Régio, 69-64, na Taça · Norte Basket',
         desc='O jogo da Taça em Vila do Conde contado em fotos: o Régio ainda esteve na frente no último período, mas o Naval venceu por 69-64.',
         poster='/cdjregio/img/taca-naval-16.jpg',
         paginas=[
             ('/cdjregio/img/taca-naval-16.jpg', 'TAÇA DE PORTUGAL · VILA DO CONDE · 29 NOV.', 'CD José Régio × <span class="ac">Naval</span>',
              'Domingo à tarde no Pavilhão de Desportos de Vila do Conde.'),
             ('/cdjregio/img/taca-naval-8.jpg', '1.º PERÍODO', 'Régio na frente, <span class="ac">18-16</span>',
              'A equipa da casa entrou melhor e ganhou o primeiro período.'),
             ('/cdjregio/img/taca-naval-19.jpg', '2.º PERÍODO', 'O Naval <span class="ac">vira</span> o jogo',
              'Parcial de 25-14 no 2.º período e o Naval chega ao intervalo a vencer por 41-32.'),
             ('/cdjregio/img/taca-naval-5.jpg', 'AO INTERVALO', 'Barbosa lidera com <span class="ac">16</span>',
              'Naval: Barbosa 16, Oriakhi 14, Montoya 6. Régio: Sousa 12, Lessa 9, Mendes 5. Números do placar do pavilhão ao intervalo.'),
             ('/cdjregio/img/taca-naval-20.jpg', '3.º PERÍODO', 'O Régio <span class="ac">aproxima-se</span>',
              'O 3.º período acaba 51-53 e, a abrir o último, um triplo de Azevedo põe o Régio na frente. A 6:02 do fim, 58-56.'),
             ('/cdjregio/img/taca-naval-24.jpg', 'RESULTADO FINAL', 'Naval 69, <span class="ac">Régio 64</span>',
              'O Naval volta à frente nos últimos três minutos e ganha as tabelas por 43-18. Barbosa 32 e Oriakhi 21; no Régio, Gonçalves 16, Sousa 14 e Lessa 13. Ficha oficial da FPB.'),
         ],
         cta=('Cobertura completa no <span class="ac">Norte Basket</span>', 'Fotos, resultados e vídeos do basquetebol do Norte.',
              BASE + '/nortebasket/#coberturas', 'Ver a cobertura')),
    dict(slug='nb-cn1-7-jornada-2026-11-29', data='2026-11-29',
         titulo='CN1: CBP–TEB sozinho no topo · 7.ª jornada · Norte Basket',
         desc='A 7.ª jornada da CN1 Masculina nas equipas do Norte e de Aveiro: o CBP–TEB ganhou o duelo de líderes, o Guifões venceu em Braga e o Juvemaia segue na frente da Série B.',
         poster='/cdjregio/img/taca-naval-11.jpg',
         paginas=[
             ('/cdjregio/img/taca-naval-11.jpg', 'CN1 MASCULINA · 7.ª JORNADA', 'O que mudou no <span class="ac">Norte</span>',
              'Resultados de 28 e 29 de novembro, com dados da FPB.'),
             (None, 'SÉRIE A', 'CBP–TEB ganha o <span class="ac">duelo de líderes</span>',
              'Venceu em São Pedro da Cova o Club 5Basket Gondomar por 98-88 e fica sozinho no 1.º lugar, com 13 pontos.'),
             (None, 'SÉRIE A', 'Guifões ganha em <span class="ac">Braga</span>',
              'O Guifões SC bateu o GDAS Basket / Forte Store por 81-78 e subiu ao 3.º lugar, com 11 pontos.'),
             (None, 'SÉRIE B', 'Juvemaia segura a <span class="ac">liderança</span>',
              'Venceu a AD Sanjoanense em São João da Madeira por 88-83. O FC Gaia fez 92-58 ao Gafanha e o Beira-Mar ganhou em Valbom, 91-74.'),
             (None, 'NÚMEROS DA ÉPOCA', 'Paul Johnson, <span class="ac">25,0</span> pontos por jogo',
              'O atleta do Gafanha Rascunhos Urbano é o melhor marcador da CN1. Gustavo Nunes (Guifões SC) leva 88 ressaltos.'),
             (None, 'SÁBADO, 5 DE DEZEMBRO', 'Juvemaia × <span class="ac">Beira-Mar</span>',
              '1.º contra 2.º da Série B, às 18:30, em Nogueira da Maia. O líder CBP–TEB joga em Braga às 21:00.'),
         ],
         cta=('Classificações e marcadores no <span class="ac">Norte Basket</span>', 'Tudo com dados oficiais da FPB.',
              BASE + '/nortebasket/#agenda', 'Ver classificações')),
]

FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;800&family=Barlow:wght@400;600&display=swap" rel="stylesheet">')
BOILER = ('<style amp-boilerplate>body{-webkit-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:-amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:-amp-start 8s steps(1,end) 0s 1 normal both;animation:-amp-start 8s steps(1,end) 0s 1 normal both}@-webkit-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes -amp-start{from{visibility:hidden}to{visibility:visible}}</style>'
          '<noscript><style amp-boilerplate>body{-webkit-animation:none;-moz-animation:none;-ms-animation:none;animation:none}</style></noscript>')
CSS = """.pg{position:absolute;inset:0;background:#081629;color:#fff;font-family:Barlow,Arial,sans-serif;overflow:hidden}
.ph{position:absolute;left:0;right:0;top:0;height:62%;display:block}
.gr{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,22,41,.55) 0%,rgba(8,22,41,0) 16%,rgba(8,22,41,0) 42%,#081629 64%)}
.lg{position:absolute;left:6%;top:4%;width:9vh;height:10.7vh;display:block}
.nb{position:absolute;right:6%;top:5.5%;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:2.4vh;letter-spacing:.08em}
.nb span,.ac{color:#A9D6F5}
.tx{position:absolute;left:7%;right:7%;bottom:9%;display:flex;flex-direction:column;gap:1.6vh}
.tx.c{top:22%;bottom:auto}
.tag{font-family:'Barlow Condensed',sans-serif;font-weight:600;font-size:2vh;letter-spacing:.12em;color:#E8772E}
h1,h2{font-family:'Barlow Condensed',sans-serif;font-weight:800;text-transform:uppercase;font-size:6.4vh;line-height:.95;margin:0;text-wrap:balance}
p{font-size:2.3vh;line-height:1.45;margin:0;color:#DCE6F2;text-wrap:pretty}
.rule{width:14%;height:.5vh;background:#A9D6F5}
.big{position:absolute;left:50%;top:13%;transform:translateX(-50%);width:30vh;height:35.6vh;display:block;opacity:.95}
.cr{position:absolute;left:0;right:0;bottom:3%;text-align:center;font-size:1.4vh;color:#8FA6C2;letter-spacing:.06em}
@media (prefers-reduced-motion:reduce){*{animation:none;transition:none}}"""


def page(i, foto, tag, tit, txt, logo_img):
    ph = (f'<div class="ph"><amp-img src="{foto}" alt="" layout="fill" object-fit="cover"></amp-img></div><div class="gr"></div>'
          if foto else f'<div class="big"><amp-img src="{logo_img}" alt="" layout="fill" object-fit="contain"></amp-img></div>')
    hx = 'h1' if i == 0 else 'h2'
    cls = 'tx' if foto else 'tx'
    return (f'<amp-story-page id="p{i}" auto-advance-after="7s"><amp-story-grid-layer template="fill"><div class="pg">{ph}'
            f'<div class="lg"><amp-img src="{logo_img}" alt="Norte Basket" layout="fill" object-fit="contain"></amp-img></div>'
            f'<div class="nb">NORTE <span>BASKET</span></div>'
            f'<div class="{cls}"><div class="tag">{e(tag)}</div><{hx}>{tit}</{hx}><div class="rule"></div><p>{e(txt)}</p></div>'
            f'<div class="cr">{"Foto: Usina Vídeos · " if foto else ""}Freire Neto · Norte Basket</div></div></amp-story-grid-layer></amp-story-page>')


def build(st):
    d = os.path.join(ROOT, 'web-stories', st['slug'])
    os.makedirs(os.path.join(d, 'img'), exist_ok=True)
    url = f'{BASE}/web-stories/{st["slug"]}/'
    # poster 3:4 sem texto
    src = os.path.join(ROOT, st['poster'].lstrip('/'))
    subprocess.run(['convert', src, '-resize', '720x960^', '-gravity', 'center', '-extent', '720x960', '-strip', '-quality', '80',
                    os.path.join(d, 'img', 'poster.jpg')], check=True)
    logo_img = '/nortebasket/img/nb-logo-512.png'
    pages = ''.join(page(i, *p, logo_img) for i, p in enumerate(st['paginas']))
    ct, cp, cu, cl = st['cta']
    pages += (f'<amp-story-page id="cta"><amp-story-grid-layer template="fill"><div class="pg">'
              f'<div class="big"><amp-img src="{logo_img}" alt="Norte Basket" layout="fill" object-fit="contain"></amp-img></div>'
              f'<div class="tx"><div class="tag">USINAVIDEOS.PT/NORTEBASKET</div><h2>{ct}</h2><div class="rule"></div><p>{e(cp)}</p></div>'
              f'<div class="cr">Produção Usina Vídeos · @nortebasket</div></div></amp-story-grid-layer>'
              f'<amp-story-page-outlink layout="nodisplay"><a href="{cu}">{e(cl)}</a></amp-story-page-outlink></amp-story-page>')
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": st['titulo'], "image": [url + 'img/poster.jpg'],
          "datePublished": st['data'], "author": {"@type": "Person", "name": "Freire Neto"},
          "publisher": {"@type": "Organization", "name": "Norte Basket", "logo": {"@type": "ImageObject", "url": LOGO}},
          "mainEntityOfPage": url}
    doc = f"""<!doctype html>
<html amp lang="pt-PT">
<head>
<meta charset="utf-8">
<title>{e(st['titulo'])}</title>
<link rel="canonical" href="{url}">
<meta name="viewport" content="width=device-width,minimum-scale=1,initial-scale=1">
<meta name="description" content="{e(st['desc'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:title" content="{e(st['titulo'])}"><meta property="og:description" content="{e(st['desc'])}">
<meta property="og:image" content="{url}img/poster.jpg"><meta property="og:url" content="{url}"><meta property="og:type" content="article">
<meta name="twitter:card" content="summary_large_image">
{FONTS}
<script async src="https://cdn.ampproject.org/v0.js"></script>
<script async custom-element="amp-story" src="https://cdn.ampproject.org/v0/amp-story-1.0.js"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{BOILER}
<style amp-custom>{CSS}</style>
</head>
<body>
<amp-story standalone title="{e(st['titulo'])}" publisher="Norte Basket" publisher-logo-src="{LOGO}" poster-portrait-src="{url}img/poster.jpg">
{pages}
</amp-story>
</body>
</html>
"""
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(doc)
    print('ok', st['slug'])


def logo():
    p = os.path.join(ROOT, 'nortebasket', 'img', 'nb-logo-512.png')
    tmp = '/tmp/nb-logo.svg'
    open(tmp, 'w').write(svg('<rect width="600" height="640" fill="#081629"></rect>' + escudo('lg'), '0 0 600 640', 600, 640))
    subprocess.run(['rsvg-convert', tmp, '-w', '480', '-o', '/tmp/nb-logo.png'], check=True)
    subprocess.run(['convert', '/tmp/nb-logo.png', '-background', '#081629', '-gravity', 'center', '-extent', '512x512', p], check=True)


if __name__ == '__main__':
    logo()
    for st in STORIES:
        build(st)
