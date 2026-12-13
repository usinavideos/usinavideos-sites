#!/usr/bin/env python3
"""Páginas institucionais do usinavideos.pt: /perguntas-frequentes/, /sobre/ e /contacto/.

Reutiliza o CSS, o menu e o rodapé das páginas de serviço (_tools/servicos.py).
Regras (skill usinavideos-seo-ia): sem preços, sem números inventados, sem rua na morada,
sem clientes do Brasil, Amkor nunca aparece.

Uso: python3 _tools/paginas_base.py
Depois: python3 _tools/tracking.py perguntas-frequentes/index.html sobre/index.html contacto/index.html
"""
import importlib.util, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('servicos', os.path.join(HERE, 'servicos.py'))
sv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sv)
e, SITE, TEL, CAL, wa, ROOT = sv.e, sv.SITE, sv.TEL, sv.CAL, sv.wa, sv.ROOT

MAIL = 'freireneto@me.com'
WA_GERAL = wa('Olá Freire, gostaria de pedir um orçamento à Usina Vídeos.')
CIDADES = ('Porto', 'Matosinhos', 'Maia', 'Vila do Conde', 'Póvoa de Varzim', 'Vila Nova de Gaia')
SAME_AS = ['https://www.instagram.com/usina.videos', 'https://www.facebook.com/profile.php?id=61596609981238',
           'https://www.youtube.com/@DicasdoFreire/', 'https://motoreseacao.com', 'https://www.youtube.com/@motoreseacao']

EXTRA2 = """
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{background:#fff;border:1px solid var(--linha);border-radius:16px;padding:22px 22px 24px}
.card h3{font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:var(--cinza);margin:0 0 8px}
.card p{margin:0 0 14px;font-size:20px;line-height:1.35;font-weight:700;overflow-wrap:anywhere}
.card small{display:block;font-size:15px;color:var(--cinza);line-height:1.45;margin:0 0 14px}
.card .btn{font-size:15px}
.chk{list-style:none;padding:0;margin:0;display:grid;gap:10px;max-width:70ch}
.chk li{position:relative;padding-left:30px;font-size:17px;line-height:1.5}
.chk li:before{content:"";position:absolute;left:4px;top:5px;width:8px;height:14px;border:solid var(--carvao);border-width:0 3px 3px 0;transform:rotate(45deg)}
.toc{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:0 0 10px}
.toc a{display:inline-block;padding:9px 15px;border:1px solid var(--carvao);border-radius:999px;color:var(--carvao);text-decoration:none;font-weight:600;font-size:15px}
.faqg{scroll-margin-top:90px}.faqg+.faqg{margin-top:54px}
.faqg h2{margin-bottom:6px}.faqg .mais{margin:6px 0 0;font-size:16px}.faqg .mais a{color:var(--carvao);font-weight:700}
.people2{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px}
.people2 .p{display:flex;gap:18px;align-items:flex-start;background:#fff;border:1px solid var(--linha);border-radius:16px;padding:22px}
.people2 img,.people2 .ini{width:96px;height:96px;border-radius:50%;object-fit:cover;flex:none}
.people2 .ini{display:flex;align-items:center;justify-content:center;background:var(--carvao);color:#F4F4F1;font-weight:800;font-size:28px}
.people2 h3{margin:0 0 6px;font-size:21px}.people2 p{margin:0;font-size:16px;line-height:1.5}
.nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px}
.nums div{border-top:3px solid var(--carvao);padding-top:14px}.nums b{display:block;font-size:clamp(30px,3.4vw,44px);line-height:1}
.nums span{display:block;margin-top:8px;font-size:16px;line-height:1.4}
.faqg .gimg{width:100%;max-width:560px;aspect-ratio:16/7;object-fit:cover;border-radius:14px;display:block;margin:14px 0 4px}
.gal{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.gal figure{margin:0}.gal img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:14px;display:block}
.gal figcaption{font-size:14px;color:var(--cinza);margin-top:6px}
.mapa{border-radius:16px;overflow:hidden;border:1px solid var(--linha);aspect-ratio:16/9;background:var(--estudio)}
.mapa iframe{width:100%;height:100%;border:0;display:block}
@media(max-width:600px){.mapa{aspect-ratio:4/5}}
.txt p{font-size:18px;line-height:1.65;max-width:68ch;margin:0 0 16px}
"""

FAQ_GERAL = [
    ('Que zonas cobrem?', 'Trabalhamos em todo o Grande Porto e no Norte de Portugal: Porto, Matosinhos, Maia, Vila do Conde, Póvoa de Varzim, Vila Nova de Gaia e concelhos vizinhos. Fora desta zona também vamos, com a deslocação indicada no orçamento.'),
    ('Quanto custa?', 'Depende do serviço, da dimensão do trabalho e do local. Não publicamos preços fixos porque cada projeto é diferente: peça orçamento pelo WhatsApp, por telefone ou por e-mail e respondemos no mesmo dia, de segunda a sábado. Os preços indicados nos orçamentos têm IVA à parte.'),
    ('Quanto tempo demora a entrega?', 'As fotografias são entregues em 48 horas e os vídeos editados em 72 horas, a contar da gravação. Trabalhos maiores, como sites ou campanhas, têm o prazo indicado no orçamento.'),
    ('Em que línguas trabalham?', 'Em português, inglês e espanhol. Textos, legendas, páginas e apresentações podem ser entregues nas três línguas.'),
    ('Como se marca um trabalho?', 'Envie uma mensagem no WhatsApp, ligue para o +351 912 988 971 ou marque uma conversa na agenda online. Combinamos o que é preciso, a data e o local, e enviamos o orçamento por escrito.'),
    ('Usam inteligência artificial?', 'Só como ferramenta de apoio e sempre identificada. Imagens retocadas com IA levam a etiqueta «Editada com IA» e decorações virtuais levam «Simulação». A gravação, a edição e os textos são feitos por nós.'),
]


def shell(*, slug, title, desc, crumb, h1, ans, body, ld, og_img='/img/foz-drone.jpg'):
    """Monta uma página com o cabeçalho, o menu e o rodapé das páginas de serviço."""
    url = f'{SITE}/{slug}/'
    base = sv.page(dict(sv.PAGES[0], slug='x', title=title, desc=desc, nome=crumb), sv.home_css())
    base = base.replace(f'{SITE}/servicos/x/', url).replace(f'{SITE}{sv.PAGES[0]["video"][1]}', SITE + og_img)
    base = base.replace('</style>', EXTRA2 + '</style>', 1)
    base = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', base, flags=re.S)
    base = base.replace(sv.wa(sv.PAGES[0]['wa_msg']), WA_GERAL)
    hero = f'''<header class="sv-hero"><div class="wrap">
  <p class="crumbs"><a href="/">Início</a> › {e(crumb)}</p>
  <h1 class="wide">{e(h1)}</h1>
  <p class="ans">{e(ans)}</p>
  <div class="acts"><a class="btn btn-y" href="{WA_GERAL}">Pedir orçamento no WhatsApp</a><a class="btn btn-line" style="color:#F4F4F1;border-color:#F4F4F1" href="{CAL}">Marcar uma conversa</a></div>
  <p class="tel">Telefone: <a href="tel:+351912988971">{TEL}</a> (chamada para a rede móvel nacional)</p>
</div></header>
<main>{body}</main>'''
    base = re.sub(r'<header class="sv-hero">.*</main>', lambda m: hero, base, flags=re.S)
    if 'data-yt=' not in body:
        base = re.sub(r'<script>\(function\(\)\{var b=document.querySelector\(\'\.yt.*?</script>\n', '', base, flags=re.S)
    return base


def crumbs_ld(name, slug):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': name, 'item': f'{SITE}/{slug}/'}]}


def cta(h2, p):
    return f'''<section class="cta-end"><div class="wrap"><h2>{e(h2)}</h2><p>{e(p)}</p>
  <div class="acts"><a class="btn btn-dark" href="{WA_GERAL}">Falar no WhatsApp</a><a class="btn btn-line" href="{CAL}">Marcar uma conversa</a><a class="btn btn-line" href="tel:+351912988971">Ligar {TEL}</a></div></div></section>'''


def org_ld():
    return {'@type': ['Organization', 'ProfessionalService'], '@id': SITE + '/#usina', 'name': 'Usina Vídeos',
            'url': SITE + '/', 'logo': SITE + '/img/logo/usina-horizontal-1200.png', 'image': SITE + '/img/foz-drone.jpg',
            'description': 'Produtora de vídeo, fotografia e comunicação digital em Vila do Conde, no Grande Porto: imóveis, empresas, desporto, redes sociais, sites e campanhas.',
            'telephone': '+351912988971', 'email': MAIL,
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Vila do Conde', 'addressRegion': 'Porto', 'addressCountry': 'PT'},
            'areaServed': [{'@type': 'City', 'name': c} for c in CIDADES] + [{'@type': 'AdministrativeArea', 'name': 'Norte de Portugal'}],
            'openingHours': 'Mo-Sa', 'knowsLanguage': ['pt-PT', 'en', 'es'], 'foundingDate': '2002',
            'founder': [{'@type': 'Person', 'name': 'Freire Neto', 'jobTitle': 'Jornalista e produtor audiovisual'},
                        {'@type': 'Person', 'name': 'Sandra Freire', 'jobTitle': 'Edição, produção e administração'}],
            'contactPoint': {'@type': 'ContactPoint', 'telephone': '+351912988971', 'email': MAIL, 'contactType': 'customer service',
                             'availableLanguage': ['Portuguese', 'English', 'Spanish']},
            'sameAs': SAME_AS}


# ---------- /perguntas-frequentes/ ----------
def faq_page():
    gerais = {q for q, _ in FAQ_GERAL}
    grupos = [('gerais', 'Perguntas gerais', None, FAQ_GERAL)]
    IMG = {'gerais': '/img/foz-drone.jpg'}
    for p in sv.PAGES:
        grupos.append((p['slug'], p['nome'], f"/servicos/{p['slug']}/", [(q, a) for q, a in p['faq'] if q not in gerais]))
        IMG[p['slug']] = (p.get('mostra') or (0, 0, [[p['exemplos'][0][1]]]))[2][0][0] if p['slug'] in ('identidade-visual-marca', 'podcasts-diretos') else p['exemplos'][0][1]
    toc = ''.join(f'<li><a href="#{g}">{e(n)}</a></li>' for g, n, _, _ in grupos)
    secs = ''
    todas = []
    for g, n, href, faqs in grupos:
        mais = f'<p class="mais"><a href="{href}">Ver a página de {e(n[0].lower() + n[1:])} ›</a></p>' if href else ''
        secs += f'<div class="faqg" id="{g}"><h2>{e(n)}</h2>{mais}<img class="gimg" src="{IMG[g]}" alt="{e(n)}" loading="lazy">' + ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in faqs) + '</div>'
        todas += [(q if not href else f'{q} ({n})', a) for q, a in faqs]
    body = f'''<section class="sv"><div class="wrap"><ul class="toc">{toc}</ul></div></section>
<section class="sv alt faq" style="padding-top:40px"><div class="wrap">{secs}</div></section>
{cta('Não encontrou a resposta?', 'Pergunte diretamente. Respondemos no mesmo dia, de segunda a sábado.')}'''
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in todas]},
        crumbs_ld('Perguntas frequentes', 'perguntas-frequentes')]}
    return shell(slug='perguntas-frequentes', title='Perguntas frequentes: vídeo, fotografia, redes e sites · Usina Vídeos',
                 desc='Prazos, zonas, orçamentos, drone, línguas e uso de IA: as respostas às perguntas mais comuns sobre os serviços da Usina Vídeos no Grande Porto.',
                 crumb='Perguntas frequentes', h1='Perguntas frequentes',
                 ans='Fotografias em 48 horas, vídeos em 72 horas, trabalho em todo o Grande Porto e no Norte, e orçamento sem compromisso com resposta no mesmo dia. Aqui estão as respostas às perguntas que mais nos fazem, agrupadas por serviço.',
                 body=body, ld=ld)


# ---------- /sobre/ ----------
def sobre_page():
    body = f'''<section class="sv"><div class="wrap txt"><h2>Olhar de jornalista, ao serviço da sua marca</h2>
<p>Tratamos cada trabalho como uma reportagem. Primeiro percebemos o que torna o imóvel, a empresa ou o atleta diferente. Depois captamos isso com rigor e contamo-lo com clareza, em vídeo, fotografia e texto.</p>
<p>Freire Neto é jornalista credenciado desde 1997 e fundou em 2002 o Motores e Ação, um meio de jornalismo automóvel com site, canal de YouTube e emissões em direto. Essa experiência de redação e de reportagem é a base de tudo o que a Usina faz: textos claros, imagens que mostram o essencial e prazos cumpridos.</p>
</div></section>
<section class="sv"><div class="wrap"><h2>Trabalho recente</h2>
<div class="yt"><button type="button" data-yt="MqBnFBVqqEM" aria-label="Ver o vídeo: moradia T3 em Folgosa, Maia"><img src="/img/blog/folgosa-fachada.jpg" alt="Moradia T3 em Folgosa, Maia" loading="lazy"><span></span></button></div>
<div class="gal">
  <figure><img src="/img/blog/folgosa-sala.jpg" alt="Sala de moradia em Folgosa" loading="lazy"><figcaption>Fotografia de imóveis · Folgosa, Maia</figcaption></figure>
  <figure><img src="/img/foz-drone.jpg" alt="Drone na Foz do Douro" loading="lazy"><figcaption>Drone · Foz do Douro, Porto</figcaption></figure>
  <figure><img src="/cdjregio/img/taca-naval-39.jpg" alt="Jogo de basquetebol do CD José Régio" loading="lazy"><figcaption>Desporto · CD José Régio, Vila do Conde</figcaption></figure>
  <figure><img src="/img/mea-toro.jpg" alt="Ensaio do Motores e Ação" loading="lazy"><figcaption>Jornalismo automóvel · Motores e Ação</figcaption></figure>
</div></div></section>
''' + __import__('clientes').bloco(h2tag='h2') + f'''<section class="sv alt"><div class="wrap"><h2>Quem somos</h2><div class="people2">
  <div class="p"><img src="/img/equipa/freire-neto-quadrado.jpg" alt="Freire Neto" loading="lazy"><div><h3>Freire Neto</h3><p>Direção, reportagem e imagem. Jornalista desde 1997, fundador do Motores e Ação.</p></div></div>
  <div class="p"><span class="ini" aria-hidden="true">SF</span><div><h3>Sandra Freire</h3><p>Edição, produção e administração. 20 anos de televisão e produtoras.</p></div></div>
</div></div></section>
<section class="sv"><div class="wrap"><h2>Como trabalhamos</h2><div class="nums">
  <div><b>48 h</b><span>para entregar as fotografias</span></div>
  <div><b>72 h</b><span>para entregar os vídeos editados</span></div>
  <div><b>3 línguas</b><span>português, inglês e espanhol</span></div>
  <div><b>Desde 2002</b><span>a produzir vídeo e conteúdo</span></div>
</div></div></section>
<section class="sv alt"><div class="wrap"><h2>O que fazemos</h2><ul class="rel">{''.join(f'<li><a href="/servicos/{p["slug"]}/">{e(p["nome"])}</a></li>' for p in sv.PAGES)}</ul></div></section>
<section class="sv"><div class="wrap txt"><h2>Onde estamos</h2>
<p>Estamos em Vila do Conde e trabalhamos em todo o Grande Porto e no Norte de Portugal: Porto, Matosinhos, Maia, Vila do Conde, Póvoa de Varzim e Vila Nova de Gaia. Também temos meios próprios: o <a href="https://motoreseacao.com">Motores e Ação</a>, o canal <a href="https://www.youtube.com/@DicasdoFreire/">Dicas do Freire</a> e o <a href="/nortebasket/">Norte Basket</a>.</p>
</div></section>
{cta('Vamos contar a sua história?', 'Diga-nos o que quer comunicar, onde e para quem. Respondemos com uma proposta clara, sem compromisso.')}'''
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'AboutPage', 'url': SITE + '/sobre/', 'name': 'Sobre a Usina Vídeos', 'inLanguage': 'pt-PT', 'about': {'@id': SITE + '/#usina'}},
        org_ld(), crumbs_ld('Sobre', 'sobre')]}
    return shell(slug='sobre', title='Sobre a Usina Vídeos · Produtora de vídeo em Vila do Conde, Porto',
                 desc='A Usina Vídeos é uma produtora de vídeo, fotografia e comunicação digital em Vila do Conde, fundada em 2002 e dirigida por Freire Neto e Sandra Freire.',
                 crumb='Sobre', h1='Sobre a Usina Vídeos',
                 ans='A Usina Vídeos é uma produtora de vídeo, fotografia e comunicação digital com base em Vila do Conde, no Grande Porto. Nasceu em 2002 e é dirigida por Freire Neto, jornalista desde 1997, e por Sandra Freire, com 20 anos de televisão e produtoras.',
                 body=body, ld=ld, og_img='/img/equipa/freire-neto-quadrado.jpg')


# ---------- /contacto/ ----------
def contacto_page():
    mailto = 'mailto:' + MAIL + '?subject=Pe%C3%A7a%20or%C3%A7amento%20%C2%B7%20Usina%20V%C3%ADdeos'
    body = f'''<section class="sv"><div class="wrap"><h2>Fale connosco</h2><div class="cards">
  <div class="card"><h3>Telefone</h3><p>{TEL}</p><small>Chamada para a rede móvel nacional.</small><a class="btn btn-line" href="tel:+351912988971">Ligar</a></div>
  <div class="card"><h3>WhatsApp</h3><p>{TEL}</p><small>A forma mais rápida de pedir orçamento.</small><a class="btn btn-y" href="{WA_GERAL}">Abrir o WhatsApp</a></div>
  <div class="card"><h3>E-mail</h3><p>{MAIL}</p><small>Para enviar plantas, fichas ou briefings.</small><a class="btn btn-line" href="{mailto}">Enviar e-mail</a></div>
  <div class="card"><h3>Agenda</h3><p>Marcação online</p><small>Escolha o dia e a hora que lhe dão jeito.</small><a class="btn btn-line" href="{CAL}">Marcar</a></div>
</div></div></section>
<section class="sv alt"><div class="wrap"><h2>Horário e zona</h2><div class="cards">
  <div class="card"><h3>Horário</h3><p>Segunda a sábado</p><small>Respondemos no mesmo dia. As gravações são marcadas consigo.</small></div>
  <div class="card"><h3>Onde estamos</h3><p>Vila do Conde, Porto</p><small>Vamos ter consigo: não há atendimento ao público em loja.</small></div>
  <div class="card"><h3>Zonas</h3><p>Grande Porto e Norte</p><small>{', '.join(CIDADES)}. Outras zonas por orçamento.</small></div>
</div></div></section>
<section class="sv"><div class="wrap"><h2>Onde trabalhamos</h2>
<div class="mapa"><iframe src="https://www.google.com/maps?q=Vila%20do%20Conde%2C%20Portugal&amp;z=10&amp;output=embed" title="Mapa: Vila do Conde e o Grande Porto" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p style="font-size:15px;color:var(--cinza);margin:10px 0 0">Estamos em Vila do Conde e vamos ter consigo em todo o Grande Porto e no Norte.</p></div></section>
<section class="sv alt"><div class="wrap"><h2>Para um orçamento rápido, diga-nos</h2><ul class="chk">
  <li>Que serviço procura (fotografia, vídeo, drone, redes, site ou campanha).</li>
  <li>A zona ou o concelho onde é o trabalho.</li>
  <li>No caso de um imóvel: tipologia, área e se tem exterior ou jardim.</li>
  <li>A data que tem em mente.</li>
  <li>Onde vai usar os conteúdos (portais, redes, site, anúncios).</li>
</ul></div></section>
<section class="sv"><div class="wrap"><h2>Redes</h2><ul class="rel">
  <li><a href="https://www.instagram.com/usina.videos/">Instagram @usina.videos</a></li><li><a href="https://www.facebook.com/profile.php?id=61596609981238">Facebook</a></li>
  <li><a href="https://www.youtube.com/@DicasdoFreire/">YouTube Dicas do Freire</a></li><li><a href="/perguntas-frequentes/">Perguntas frequentes</a></li>
</ul></div></section>'''
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'ContactPage', 'url': SITE + '/contacto/', 'name': 'Contacto da Usina Vídeos', 'inLanguage': 'pt-PT', 'about': {'@id': SITE + '/#usina'}},
        org_ld(), crumbs_ld('Contacto', 'contacto')]}
    return shell(slug='contacto', title='Contacto · Usina Vídeos, Vila do Conde, Porto · +351 912 988 971',
                 desc='Contacte a Usina Vídeos: telefone e WhatsApp +351 912 988 971, e-mail e agenda online. Vila do Conde, Grande Porto. Respondemos no mesmo dia.',
                 crumb='Contacto', h1='Contacto',
                 ans='Fale com a Usina Vídeos pelo telefone ou WhatsApp +351 912 988 971, por e-mail ou pela agenda online. Estamos em Vila do Conde e trabalhamos em todo o Grande Porto e no Norte. Respondemos no mesmo dia, de segunda a sábado.',
                 body=body, ld=ld)


CT = {
 'en': dict(slug='en/contact', title='Contact · Usina Vídeos, Vila do Conde, Porto · +351 912 988 971',
   desc='Contact Usina Vídeos: phone and WhatsApp +351 912 988 971, email and online booking. Vila do Conde, Greater Porto. We reply the same day.',
   crumb='Contact', h1='Contact', wa='Hello Freire, I would like a quote from Usina Vídeos.',
   ans='Talk to Usina Vídeos by phone or WhatsApp on +351 912 988 971, by email or through online booking. We are based in Vila do Conde and work across Greater Porto and Northern Portugal. We reply the same day, Monday to Saturday, in English, Portuguese or Spanish.',
   h_fale='Get in touch', tel='Phone', tel_s='Call to a Portuguese mobile number.', ligar='Call', wa_s='The quickest way to ask for a quote.', wa_b='Open WhatsApp',
   mail_s='To send floor plans, listings or briefs.', mail_b='Send email', ag='Booking', ag_p='Online booking', ag_s='Choose the day and time that suit you.', ag_b='Book',
   h_hor='Hours and area', hor='Hours', hor_p='Monday to Saturday', hor_s='We reply the same day. Shoots are booked with you.',
   onde='Where we are', onde_s='We come to you: there is no shop or walk-in office.', zonas='Areas', zonas_p='Greater Porto and the North', zonas_s='Other areas on request.',
   h_map='Where we work', map_s='We are in Vila do Conde and come to you across Greater Porto and Northern Portugal.',
   h_orc='For a quick quote, tell us', orc=['Which service you need (photos, video, drone, social media, website or campaign).', 'The area or town where the work is.', 'For a property: type, size and whether it has outdoor space.', 'The date you have in mind.', 'Where you will use the content (portals, social media, website, ads).'],
   h_red='Social media', svc='All services', alt_pt='/contacto/'),
 'es': dict(slug='es/contacto', title='Contacto · Usina Vídeos, Vila do Conde, Oporto · +351 912 988 971',
   desc='Contacte con Usina Vídeos: teléfono y WhatsApp +351 912 988 971, correo y reserva online. Vila do Conde, Gran Oporto. Respondemos el mismo día.',
   crumb='Contacto', h1='Contacto', wa='Hola Freire, me gustaría pedir un presupuesto a Usina Vídeos.',
   ans='Hable con Usina Vídeos por teléfono o WhatsApp en el +351 912 988 971, por correo o con la reserva online. Estamos en Vila do Conde y trabajamos en todo el Gran Oporto y el Norte de Portugal. Respondemos el mismo día, de lunes a sábado, en español, portugués o inglés.',
   h_fale='Hable con nosotros', tel='Teléfono', tel_s='Llamada a un móvil de Portugal.', ligar='Llamar', wa_s='La forma más rápida de pedir presupuesto.', wa_b='Abrir WhatsApp',
   mail_s='Para enviar planos, fichas o briefings.', mail_b='Enviar correo', ag='Agenda', ag_p='Reserva online', ag_s='Elija el día y la hora que le vengan bien.', ag_b='Reservar',
   h_hor='Horario y zona', hor='Horario', hor_p='De lunes a sábado', hor_s='Respondemos el mismo día. Las grabaciones se reservan con usted.',
   onde='Dónde estamos', onde_s='Vamos a su encuentro: no hay tienda ni atención al público.', zonas='Zonas', zonas_p='Gran Oporto y Norte', zonas_s='Otras zonas, bajo presupuesto.',
   h_map='Dónde trabajamos', map_s='Estamos en Vila do Conde y vamos a su encuentro en todo el Gran Oporto y el Norte de Portugal.',
   h_orc='Para un presupuesto rápido, díganos', orc=['Qué servicio busca (fotos, vídeo, dron, redes, web o campaña).', 'La zona o el municipio del trabajo.', 'Si es un inmueble: tipología, superficie y si tiene exterior.', 'La fecha que tiene en mente.', 'Dónde usará los contenidos (portales, redes, web, anuncios).'],
   h_red='Redes', svc='Todos los servicios', alt_pt='/contacto/'),
}


def contacto_i18n(lang):
    t = CT[lang]
    U = sv.UI[lang]
    w = wa(t['wa'])
    mailto = 'mailto:' + MAIL
    url = f"{SITE}/{t['slug']}/"
    cards = lambda items: ''.join(f'<div class="card"><h3>{e(h)}</h3><p>{e(pp)}</p><small>{e(sm)}</small>{b}</div>' for h, pp, sm, b in items)
    body = f'''<section class="sv"><div class="wrap"><h2>{e(t['h_fale'])}</h2><div class="cards">{cards([
        (t['tel'], TEL, t['tel_s'], f'<a class="btn btn-line" href="tel:+351912988971">{e(t["ligar"])}</a>'),
        ('WhatsApp', TEL, t['wa_s'], f'<a class="btn btn-y" href="{w}">{e(t["wa_b"])}</a>'),
        ('E-mail', MAIL, t['mail_s'], f'<a class="btn btn-line" href="{mailto}">{e(t["mail_b"])}</a>'),
        (t['ag'], t['ag_p'], t['ag_s'], f'<a class="btn btn-line" href="{CAL}">{e(t["ag_b"])}</a>')])}</div></div></section>
<section class="sv alt"><div class="wrap"><h2>{e(t['h_hor'])}</h2><div class="cards">{cards([
        (t['hor'], t['hor_p'], t['hor_s'], ''), (t['onde'], 'Vila do Conde, Porto', t['onde_s'], ''),
        (t['zonas'], t['zonas_p'], ', '.join(CIDADES) + '. ' + t['zonas_s'], '')])}</div></div></section>
<section class="sv"><div class="wrap"><h2>{e(t['h_map'])}</h2>
<div class="mapa"><iframe src="https://www.google.com/maps?q=Vila%20do%20Conde%2C%20Portugal&amp;z=10&amp;hl={lang}&amp;output=embed" title="Vila do Conde, Porto" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p style="font-size:15px;color:var(--cinza);margin:10px 0 0">{e(t['map_s'])}</p></div></section>
<section class="sv alt"><div class="wrap"><h2>{e(t['h_orc'])}</h2><ul class="chk">{''.join(f'<li>{e(x)}</li>' for x in t['orc'])}</ul></div></section>
<section class="sv"><div class="wrap"><h2>{e(t['h_red'])}</h2><ul class="rel">
  <li><a href="https://www.instagram.com/usina.videos/">Instagram @usina.videos</a></li><li><a href="https://www.facebook.com/profile.php?id=61596609981238">Facebook</a></li>
  <li><a href="https://www.youtube.com/@DicasdoFreire/">YouTube</a></li><li><a href="{U['svc_path']}">{e(t['svc'])}</a></li></ul></div></section>'''
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'ContactPage', 'url': url, 'name': t['title'], 'inLanguage': U['lang'], 'about': {'@id': SITE + '/#usina'}}, org_ld(),
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': U['inicio'], 'item': SITE + U['home']},
                                                         {'@type': 'ListItem', 'position': 2, 'name': t['crumb'], 'item': url}]}]}
    p0 = sv.loc(sv.PAGES[0], lang)
    p0.update(slug='', title=t['title'], desc=t['desc'], nome=t['crumb'])
    base = sv.page(p0, sv.home_css())
    base = base.replace(SITE + U['svc_path'], url)
    base = re.sub(r'<link rel="alternate"[^>]*>', '', base)
    alts = {'pt-PT': SITE + '/contacto/', 'en': SITE + '/en/contact/', 'es': SITE + '/es/contacto/'}
    base = base.replace(f'<link rel="canonical" href="{url}">', f'<link rel="canonical" href="{url}">' + ''.join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k, v in alts.items()) + f'<link rel="alternate" hreflang="x-default" href="{alts["pt-PT"]}">')
    base = re.sub(r'<div class="lang">.*?</div>', '<div class="lang"><a href="/contacto/">PT</a><a href="/en/contact/"' + (' aria-current="page"' if lang == 'en' else '') + '>EN</a><a href="/es/contacto/"' + (' aria-current="page"' if lang == 'es' else '') + '>ES</a></div>', base, flags=re.S)
    base = base.replace('</style>', EXTRA2 + '</style>', 1)
    base = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', base, flags=re.S)
    base = base.replace(sv.wa(p0['wa_msg']), w)
    hero = f'''<header class="sv-hero"><div class="wrap">
  <p class="crumbs"><a href="{U['home']}">{U['inicio']}</a> › {e(t['crumb'])}</p>
  <h1 class="wide">{e(t['h1'])}</h1>
  <p class="ans">{e(t['ans'])}</p>
  <div class="acts"><a class="btn btn-y" href="{w}">{U['pedir_wa']}</a><a class="btn btn-line" style="color:#F4F4F1;border-color:#F4F4F1" href="{CAL}">{U['marcar']}</a></div>
  <p class="tel">{U['tel']} <a href="tel:+351912988971">{TEL}</a> {U['tel_nota']}</p>
</div></header>
<main>{body}</main>'''
    base = re.sub(r'<header class="sv-hero">.*</main>', lambda m: hero, base, flags=re.S)
    base = re.sub(r"<script>\(function\(\)\{var b=document.querySelector\('\.yt.*?</script>\n", '', base, flags=re.S)
    return base


def main():
    for slug, fn in (('perguntas-frequentes', faq_page), ('sobre', sobre_page), ('contacto', contacto_page)):
        d = os.path.join(ROOT, slug)
        os.makedirs(d, exist_ok=True)
        h = fn()
        if slug == 'contacto' and not sv.SO_PT:
            h = h.replace(f'<link rel="canonical" href="{SITE}/contacto/">', f'<link rel="canonical" href="{SITE}/contacto/"><link rel="alternate" hreflang="pt-PT" href="{SITE}/contacto/"><link rel="alternate" hreflang="en" href="{SITE}/en/contact/"><link rel="alternate" hreflang="es" href="{SITE}/es/contacto/"><link rel="alternate" hreflang="x-default" href="{SITE}/contacto/">')
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h)
        print(slug + '/')
    for lang in (() if sv.SO_PT else ('en', 'es')):
        d = os.path.join(ROOT, CT[lang]['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(contacto_i18n(lang))
        print(CT[lang]['slug'] + '/')


if __name__ == '__main__':
    main()
