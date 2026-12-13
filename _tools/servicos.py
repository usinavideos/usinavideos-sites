#!/usr/bin/env python3
"""Páginas de serviço do usinavideos.pt (SEO + respostas de IA).

Segue a skill usinavideos-seo-ia: H1 com serviço e zona, resposta direta no início,
o que inclui, como funciona, exemplos reais, testemunhos reais, FAQ, CTA e JSON-LD
(Service + FAQPage + BreadcrumbList). Reutiliza o CSS da capa.

Uso: python3 _tools/servicos.py [--preview]
  --preview mostra caixas tracejadas onde faltam testemunhos reais (nunca publicar assim).
Depois: python3 _tools/tracking.py servicos/*/index.html
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://usinavideos.pt'
PREVIEW = '--preview' in sys.argv
TEL = '+351 912 988 971'
WA = 'https://wa.me/351912988971?text='
CAL = 'https://calendly.com/usinavideos/videoreport'
e = html.escape


def wa(msg):
    from urllib.parse import quote
    return WA + quote(msg)


def home_css():
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    return re.findall(r'<style[^>]*>(.*?)</style>', s, re.S)[0]


EXTRA = """
.nav{background:var(--carvao)}
.sv-hero{padding:150px 0 70px;background:var(--carvao);color:#F4F4F1}
.sv-hero .crumbs{font-size:14px;opacity:.75;margin:0 0 18px}.sv-hero .crumbs a{color:inherit}
.sv-hero h1{font-size:clamp(38px,5.4vw,72px);line-height:1.02;margin:0 0 22px;max-width:16ch}
.sv-hero .ans{font-size:clamp(18px,1.6vw,21px);line-height:1.55;max-width:62ch;margin:0 0 28px;color:#F4F4F1}
.sv-hero .acts{display:flex;flex-wrap:wrap;gap:12px}
.sv-hero .tel{margin:18px 0 0;font-size:15px;opacity:.85}.sv-hero .tel a{color:inherit}
.sv{padding:72px 0}.sv.alt{background:var(--estudio)}
.sv h2{font-size:clamp(28px,3.4vw,44px);line-height:1.08;margin:0 0 26px;max-width:22ch}
.inc{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;list-style:none;padding:0;margin:0}
.inc li{background:#fff;border:1px solid var(--linha);border-radius:14px;padding:20px 22px;font-size:17px;line-height:1.45}
.inc li b{display:block;font-size:19px;margin-bottom:4px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;counter-reset:s;list-style:none;padding:0;margin:0}
.steps li{counter-increment:s;border-top:3px solid var(--carvao);padding:18px 0 0;font-size:17px;line-height:1.5}
.steps li:before{content:counter(s,decimal-leading-zero);display:block;font-weight:800;font-size:15px;color:var(--cinza);margin-bottom:6px}
.steps li b{display:block;font-size:20px;margin-bottom:4px}
.ex{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}
.ex a{display:block;color:inherit;text-decoration:none;background:#fff;border-radius:16px;overflow:hidden;border:1px solid var(--linha)}
.ex img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}
.ex div{padding:16px 18px 20px}.ex h3{font-size:19px;margin:0 0 6px;line-height:1.25}.ex p{margin:0;font-size:15px;color:var(--cinza);line-height:1.45}
.yt{position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#000;margin:0 0 26px}
.yt iframe,.yt button{position:absolute;inset:0;width:100%;height:100%;border:0}
.yt button{padding:0;cursor:pointer;background:#000}.yt button img{width:100%;height:100%;object-fit:cover;display:block;opacity:.92}
.yt button span{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;background:var(--amarelo)}
.yt button span:after{content:"";position:absolute;left:34px;top:26px;border-left:24px solid var(--carvao);border-top:16px solid transparent;border-bottom:16px solid transparent}
.tst{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.tst blockquote{margin:0;background:#fff;border-radius:16px;padding:22px;border:1px solid var(--linha);font-size:17px;line-height:1.55}
.tst cite{display:block;margin-top:12px;font-style:normal;font-weight:700;font-size:15px}
.tst .falta{border:2px dashed var(--rec);color:var(--rec);background:#fff7f7}
.faq h3{font-size:20px;margin:28px 0 8px;line-height:1.3}.faq p{margin:0;font-size:17px;line-height:1.6;max-width:70ch}
.cta-end{padding:72px 0;background:var(--amarelo)}
.cta-end h2{font-size:clamp(28px,3.4vw,44px);margin:0 0 12px;max-width:22ch}
.cta-end p{font-size:18px;margin:0 0 24px;max-width:60ch}
.cta-end .acts{display:flex;flex-wrap:wrap;gap:12px}
.cta-end .btn-dark{background:var(--carvao);color:#F4F4F1;border-color:var(--carvao)}
footer .wrap>div{display:flex;flex-wrap:wrap;gap:8px 18px}footer .wrap>div a{margin-right:0}
.mostra{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:22px;align-items:start;margin:0}
.mostra figure{margin:0}.mostra img{width:100%;display:block;border-radius:14px;border:1px solid var(--linha);background:#fff}
.mostra.phone img{border-radius:26px;border:8px solid var(--carvao);aspect-ratio:390/760;object-fit:cover;object-position:top}
.mostra.wide{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.mostra figcaption{font-size:15px;line-height:1.45;margin-top:10px;color:var(--cinza)}.mostra figcaption b{display:block;color:var(--carvao);font-size:17px}
.mapa{border-radius:16px;overflow:hidden;border:1px solid var(--linha);aspect-ratio:16/9;background:var(--estudio);margin-top:26px}
.mapa iframe{width:100%;height:100%;border:0;display:block}
@media(max-width:600px){.mapa{aspect-ratio:4/5}}
.rel{display:flex;flex-wrap:wrap;gap:10px;margin:0;padding:0;list-style:none}
.rel a{display:inline-block;padding:10px 16px;border:1px solid var(--carvao);border-radius:999px;color:var(--carvao);text-decoration:none;font-weight:600}
"""

PAGES = [dict(
    slug='video-fotografia-imoveis-porto',
    nome='Vídeo e fotografia de imóveis',
    title='Vídeo e fotografia de imóveis no Grande Porto · Usina Vídeos',
    desc='Fotografia, vídeo-reportagem, drone e página própria para imóveis no Grande Porto. Para consultores e imobiliárias. Fotos em 48 h, vídeo em 72 h. Peça orçamento.',
    h1='Vídeo e fotografia de imóveis no Grande Porto',
    resposta=('A Usina Vídeos faz fotografia, vídeo-reportagem, drone e uma página própria para cada imóvel, '
              'para consultores e imobiliárias do Grande Porto: Porto, Matosinhos, Leça, Maia, Vila do Conde, '
              'Póvoa de Varzim e Gaia. Entregamos as fotografias em 48 horas e o vídeo editado em 72 horas, '
              'prontos para os portais e as redes sociais.'),
    wa_msg='Olá Freire, gostaria de pedir orçamento para vídeo e fotografia de um imóvel.',
    inclui=[('Fotografia tratada', 'Cor e luz corrigidas, divisão a divisão, em alta resolução para os portais.'),
            ('Vídeo-reportagem', 'A casa contada piso a piso, em horizontal para o YouTube e os portais.'),
            ('Reel vertical', 'Versão curta para Instagram, Facebook, TikTok e Shorts.'),
            ('Drone', 'Planos aéreos da envolvente, quando o local e as regras de voo o permitem.'),
            ('Página especial do imóvel', 'Um endereço próprio com fotos, vídeo, localização, serviços próximos e os contactos do consultor.'),
            ('Decoração virtual', 'Sugestões para casas vazias, sempre identificadas como simulação.')],
    passos=[('Pedido', 'Fala connosco por WhatsApp ou pela agenda online. Respondemos no mesmo dia.'),
            ('Marcação', 'Combinamos o dia e a hora com melhor luz e o que preparar no imóvel.'),
            ('Gravação', 'Fotografia, vídeo e drone na mesma visita.'),
            ('Entrega', 'Fotografias em 48 horas e vídeo editado em 72 horas, com os textos para publicar.')],
    video=('MqBnFBVqqEM', '/img/blog/folgosa-fachada.jpg', 'Vídeo-reportagem: moradia T3 em Folgosa, Maia'),
    exemplos=[('/blog/moradia-t3-folgosa-maia-condominio-piscina-tenis-spa/', '/img/blog/folgosa-sala.jpg',
               'Moradia T3 em Folgosa, Maia', 'Fotografia, vídeo, Reel e decoração virtual para a CENTURY 21 Core.'),
              ('/cordiallevel/t3leca/', '/cordiallevel/t3leca/img/leca-35.jpg',
               'T3 em Leça da Palmeira', 'Vídeo-reportagem e página do imóvel para a Cordial Level.'),
              ('/cordiallevel/casaraofoz/', '/cordiallevel/casaraofoz/img/foz-f52.jpg',
               'Moradia na Foz do Douro, Porto', 'Fotografia, drone e página do imóvel para a Cordial Level.'),
              ('/cordiallevel/foco/', '/cordiallevel/foco/img/fc-00.jpg',
               'T3 para arrendar no Foco, Porto', 'Fotografia, carrossel e Reel para um arrendamento.')],
    testemunhos=[],  # só testemunhos reais e autorizados: (texto, nome, função)
    faltam=['Celso Faria · CENTURY 21 Core', 'Francisco Medeiros ou Casemiro Ramos · Cordial Level',
            'Tiago Branquinha · CENTURY 21'],
    faq=[('Quanto tempo demora a entrega?',
          'As fotografias ficam prontas em 48 horas e o vídeo editado em 72 horas, contadas a partir da gravação. Se precisar de uma fotografia para o anúncio no próprio dia, diga-nos ao marcar.'),
         ('Que zonas cobrem?',
          'Trabalhamos em todo o Grande Porto: Porto, Matosinhos, Leça da Palmeira, Maia, Vila do Conde, Póvoa de Varzim e Vila Nova de Gaia. No resto do Norte de Portugal, por marcação.'),
         ('Fazem fotografia e vídeo com drone?',
          'Sim. Fazemos planos aéreos da casa e da envolvente sempre que o local e as regras de voo o permitem. Perto do aeroporto e de outras zonas restritas, confirmamos antes da gravação.'),
         ('Quanto custa?',
          'Depende da tipologia, da área e do que quer incluir (fotografia, vídeo, drone, página do imóvel). Peça orçamento por WhatsApp: respondemos no mesmo dia, com uma proposta clara.'),
         ('Posso usar as fotografias e os vídeos nos portais e nas redes sociais?',
          'Sim. Entregamos o vídeo em horizontal para os portais e o YouTube e em vertical para Reels, Shorts e TikTok, prontos para divulgar o imóvel.'),
         ('Como se marca uma gravação?',
          'Por WhatsApp, por telefone ou pela agenda online. Combinamos o dia, a hora com melhor luz e o que arrumar antes, para a casa aparecer no seu melhor.'),
         ('Fazem decoração virtual ou edição com IA?',
          'Fazemos sugestões de decoração virtual para casas vazias, sempre identificadas como simulação. As fotografias reais nunca são alteradas sem essa indicação.'),
         ('Em que línguas entregam os textos?',
          'Em português, inglês e espanhol, para chegar também a compradores e investidores estrangeiros.')],
    rel=[('/servicos/sites-landing-pages/', 'Páginas por imóvel'), ('/servicos/campanhas-anuncios/', 'Campanhas e anúncios'), ('/portefolio/', 'Ver o portefólio')],
    tst_h2='O que dizem os consultores',
    cta_h2='Tem um imóvel para apresentar?',
    cta_p='Diga-nos a tipologia, a zona e quando o imóvel está disponível. Respondemos no mesmo dia, de segunda a sábado.',
)]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'servicos_dados.py'), encoding='utf-8').read())


def jsonld(p, url):
    g = [
        {'@type': 'Service', '@id': url + '#servico', 'name': p['h1'], 'serviceType': p['nome'],
         'description': p['resposta'], 'url': url,
         'provider': {'@type': ['Organization', 'ProfessionalService'], '@id': SITE + '/#usina', 'name': 'Usina Vídeos',
                      'url': SITE + '/', 'telephone': '+351912988971'},
         'areaServed': [{'@type': 'City', 'name': c} for c in
                        ('Porto', 'Matosinhos', 'Maia', 'Vila do Conde', 'Póvoa de Varzim', 'Vila Nova de Gaia')]
                       + [{'@type': 'AdministrativeArea', 'name': 'Norte de Portugal'}],
         'availableLanguage': ['pt-PT', 'en', 'es']},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q,
                                             'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Serviços', 'item': SITE + '/servicos/'},
            {'@type': 'ListItem', 'position': 3, 'name': p['nome'], 'item': url}]},
    ]
    return json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False)


def page(p, css):
    url = f"{SITE}/servicos/{p['slug']}/"
    wam = wa(p['wa_msg'])
    vid, poster, vtit = p.get('video') or (None, p['exemplos'][0][1], '')
    inc = ''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a, b in p['inclui'])
    steps = ''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a, b in p['passos'])
    ex = ''.join(f'<a href="{h}"><img src="{img}" alt="{e(t)}" loading="lazy"><div><h3>{e(t)}</h3><p>{e(d)}</p></div></a>'
                 for h, img, t, d in p['exemplos'])
    ytb = (f'<div class="yt"><button type="button" data-yt="{vid}" aria-label="Ver o vídeo: {e(vtit)}"><img src="{poster}" alt="{e(vtit)}" loading="lazy"><span></span></button></div>' if vid else '')
    tst = ''.join(f'<blockquote>«{e(t)}»<cite>{e(n)} · {e(f)}</cite></blockquote>' for t, n, f in p['testemunhos'])
    if not tst and PREVIEW:
        tst = ''.join(f'<blockquote class="falta">Testemunho por recolher<cite>{e(n)}</cite></blockquote>' for n in p['faltam'])
    tst_sec = (f'<section class="sv"><div class="wrap"><h2>{e(p.get('tst_h2','O que dizem os clientes'))}</h2><div class="tst">{tst}</div></div></section>'
               if tst else '<!-- testemunhos: aguardam textos reais e autorizados -->')
    faq = ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in p['faq'])
    rel = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in p['rel'])
    mostra = ''
    if p.get('mostra'):
        mh, mk, items = p['mostra']
        figs = ''.join(f'<figure><img src="{i}" alt="{e(t)}" loading="lazy"><figcaption><b>{e(t)}</b>{e(d)}</figcaption></figure>' for i, t, d in items)
        mapa = ''
        if p.get('mapa'):
            q, leg = p['mapa']
            from urllib.parse import quote
            mapa = f'<div class="mapa"><iframe src="https://www.google.com/maps?q={quote(q)}&amp;z=13&amp;output=embed" title="{e(leg)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div><p class="mais" style="font-size:15px;color:var(--cinza);margin:10px 0 0">{e(leg)}</p>'
        mostra = f'<section class="sv alt"><div class="wrap"><h2>{e(mh)}</h2><div class="mostra {mk}">{figs}</div>{mapa}</div></section>'

    return f'''<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(p['title'])}"><meta property="og:description" content="{e(p['desc'])}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{poster if poster.startswith("http") else SITE + poster}"><meta property="og:locale" content="pt_PT">
<link rel="icon" href="/img/logo/usina-simbolo.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/logo/usina-simbolo-180.png">
<meta name="theme-color" content="#211E1F">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&display=swap" rel="stylesheet">
<style>{css}{EXTRA}</style>
<script type="application/ld+json">{jsonld(p, url)}</script>
</head>
<body>
<nav class="nav solid" id="nav" aria-label="Menu">
  <a class="logo" href="/" aria-label="Usina Vídeos, início"><img class="light" src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos"><img class="dark" src="/img/logo/usina-horizontal.svg" alt="Usina Vídeos"></a>
  <div class="links"><a href="/servicos/">Serviços</a><a href="/portefolio/">Portefólio</a><a href="/sobre/">Sobre</a><a href="/blog/">Blog</a><a href="/contacto/">Contacto</a></div>
  <a class="btn btn-y" href="{wam}">Peça orçamento</a>
</nav>
<header class="sv-hero"><div class="wrap">
  <p class="crumbs"><a href="/">Início</a> › <a href="/servicos/">Serviços</a> › {e(p['nome'])}</p>
  <h1 class="wide">{e(p['h1'])}</h1>
  <p class="ans">{e(p['resposta'])}</p>
  <div class="acts"><a class="btn btn-y" href="{wam}">Pedir orçamento no WhatsApp</a><a class="btn btn-line" style="color:#F4F4F1;border-color:#F4F4F1" href="{CAL}">Marcar uma conversa</a></div>
  <p class="tel">Telefone: <a href="tel:+351912988971">{TEL}</a> (chamada para a rede móvel nacional)</p>
</div></header>
<main>
<section class="sv"><div class="wrap"><h2>O que inclui</h2><ul class="inc">{inc}</ul></div></section>
{mostra}
<section class="sv{' alt' if not mostra else ''}"><div class="wrap"><h2>Como funciona</h2><ol class="steps">{steps}</ol></div></section>
<section class="sv"><div class="wrap"><h2>Trabalhos reais</h2>
  {ytb}
  <div class="ex">{ex}</div></div></section>
{tst_sec}
<section class="sv alt faq"><div class="wrap"><h2>Perguntas frequentes</h2>{faq}</div></section>
<section class="cta-end"><div class="wrap"><h2>{e(p['cta_h2'])}</h2>
  <p>{e(p['cta_p'])}</p>
  <div class="acts"><a class="btn btn-dark" href="{wam}">Falar no WhatsApp</a><a class="btn btn-line" href="{CAL}">Marcar uma conversa</a><a class="btn btn-line" href="tel:+351912988971">Ligar {TEL}</a></div></div></section>
<section class="sv"><div class="wrap"><h2>Veja também</h2><ul class="rel">{rel}</ul></div></section>
</main>
<footer><div class="wrap">
  <img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos" style="height:28px">
  <div><a href="/servicos/">Serviços</a><a href="/sobre/">Sobre</a><a href="/perguntas-frequentes/">Perguntas frequentes</a><a href="/contacto/">Contacto</a><a href="https://www.instagram.com/usina.videos/">Instagram</a><a href="https://www.youtube.com/@DicasdoFreire/">YouTube</a><a href="/cookies/">Cookies</a></div>
  <span>© 2002–2026 Usina Vídeos · Vila do Conde, Porto</span>
</div></footer>
<script>(function(){{var b=document.querySelector('.yt button[data-yt]');if(!b)return;b.addEventListener('click',function(){{var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.getAttribute('data-yt')+'?autoplay=1&rel=0';f.title=b.getAttribute('aria-label');f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;b.parentNode.replaceChild(f,b);}});}})();</script>
</body>
</html>
'''


RESUMO = {
    'video-fotografia-imoveis-porto': 'Fotografia, vídeo, drone e página própria para cada imóvel.',
    'pagina-especial-imovel': 'Uma página só para o seu imóvel, com vídeo, mapa e os seus contactos.',
    'video-stands-concessionarios': 'Reviews, ofertas, diretos e podcast no stand, com o Motores e Ação.',
    'video-empresas-comercio': 'Institucionais, reportagens e fotografia para lojas, stands e restauração.',
    'desporto-highlights-basquetebol': 'Perfis, entrevistas, highlights, fotos, reportagens e blogue para equipas.',
    'marketing-clubes-eventos-desportivos': 'Plano, patrocinadores, imprensa e cobertura de clubes e eventos.',
    'redes-sociais': 'Criação de páginas, canais e perfis, Reels, carrosséis e gestão das redes.',
    'sites-landing-pages': 'Sites para empreendimentos, projetos, propostas e ideias.',
    'identidade-visual-marca': 'Logótipo, cores, ilustrações, manual de uso e aplicações da marca.',
    'podcasts-diretos': 'Podcasts, entrevistas e transmissões ao vivo, com cortes para as redes.',
    'campanhas-anuncios': 'Anúncios no Facebook e no Instagram, com os contactos direto para si.',
}


def index_page(css):
    url = SITE + '/servicos/'
    cards = ''.join(
        f'<a href="/servicos/{p["slug"]}/"><img src="{(p.get("video") or (0, p["exemplos"][0][1]))[1]}" alt="{e(p["nome"])}" loading="lazy">'
        f'<div><h3>{e(p["nome"])}</h3><p>{e(RESUMO[p["slug"]])}</p></div></a>' for p in PAGES)
    ld = json.dumps({'@context': 'https://schema.org', '@graph': [
        {'@type': 'ItemList', 'name': 'Serviços da Usina Vídeos', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': p['nome'], 'url': f"{SITE}/servicos/{p['slug']}/"} for i, p in enumerate(PAGES)]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Serviços', 'item': url}]}]}, ensure_ascii=False)
    p0 = dict(PAGES[0])
    p0.update(slug='', nome='Serviços', title='Serviços: vídeo, fotografia, redes sociais e sites · Usina Vídeos',
              desc='Vídeo e fotografia de imóveis, vídeo para empresas, desporto, redes sociais, sites e campanhas no Grande Porto e no Norte de Portugal. Peça orçamento.')
    h = page(p0, css)
    h = h.replace(f"{SITE}/servicos//", url)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', f'<script type="application/ld+json">{ld}</script>', h, flags=re.S)
    h = re.sub(r'<header class="sv-hero">.*</main>', f'''<header class="sv-hero"><div class="wrap">
  <p class="crumbs"><a href="/">Início</a> › Serviços</p>
  <h1 class="wide">Serviços da Usina Vídeos</h1>
  <p class="ans">Vídeo, fotografia, drone, redes sociais, sites e campanhas para consultores imobiliários, empresas e clubes do Grande Porto e do Norte de Portugal. Cada serviço pode ser contratado sozinho ou em conjunto, com fotografias em 48 horas e vídeos em 72 horas.</p>
  <div class="acts"><a class="btn btn-y" href="{wa("Olá Freire, gostaria de pedir um orçamento à Usina Vídeos.")}">Pedir orçamento no WhatsApp</a><a class="btn btn-line" style="color:#F4F4F1;border-color:#F4F4F1" href="{CAL}">Marcar uma conversa</a></div>
  <p class="tel">Telefone: <a href="tel:+351912988971">{TEL}</a> (chamada para a rede móvel nacional)</p>
</div></header>
<main><section class="sv"><div class="wrap"><h2>Escolha o serviço</h2><div class="ex">{cards}</div></div></section>
<section class="sv alt"><div class="wrap"><h2>Veja também</h2><ul class="rel"><li><a href="/portefolio/">Portefólio</a></li><li><a href="/perguntas-frequentes/">Perguntas frequentes</a></li><li><a href="/sobre/">Sobre</a></li><li><a href="/contacto/">Contacto</a></li></ul></div></section>
</main>''', h, flags=re.S)
    return h


def main():
    css = home_css()
    for p in PAGES:
        d = os.path.join(ROOT, 'servicos', p['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(p, css))
        print('servicos/' + p['slug'] + '/', '(preview)' if PREVIEW else '')
    open(os.path.join(ROOT, 'servicos', 'index.html'), 'w', encoding='utf-8').write(index_page(css))
    print('servicos/')


if __name__ == '__main__':
    main()
