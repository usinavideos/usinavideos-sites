"""Bloco «Clientes» (capa e /sobre/). Só clientes reais indicados pelo Freire (13/12/2026).
Logótipos apenas das marcas da equipa e do CD José Régio; as restantes marcas aparecem pelo nome."""
CLIENTES = [
    ('https://motoreseacao.com/?utm_source=usinavideos&utm_medium=clientes', 'logo', '/img/servicos/logo-mea-escudo.png', 'Motores e Ação', 'Jornalismo automóvel desde 2002: site, YouTube, diretos e podcast.'),
    ('/cordiallevel/', 'logo', '/img/servicos/logo-cordial.png', 'Cordial Level', 'CENTURY 21 Arquitectos: site, páginas de imóveis, vídeo e redes.'),
    ('/blog/moradia-t3-folgosa-maia-condominio-piscina-tenis-spa/', 'nome', 'CENTURY 21', 'Consultores CENTURY 21 Core e CENTURY 21 Arquitectos', 'Vídeo-reportagens, fotografia e páginas especiais de imóveis.'),
    ('/nortebasket/', 'logo', '/img/servicos/logo-nb.png', 'Norte Basket', 'Site, highlights e histórias de jogadores do basquetebol do Norte.'),
    ('https://www.instagram.com/matchballbasketball/', 'nome', 'MatchBall', 'MatchBall Basketball', 'Coberturas de jogos e intercâmbios em Portugal, vídeos, perfis e highlights de atletas.'),
    ('/cdjregio/', 'logo', '/img/logo/cdjregio.png', 'CD José Régio', 'Cobertura de jogos, fotografia e comunicação em Vila do Conde.'),
    ('https://motoreseacao.com/?utm_source=usinavideos&utm_medium=clientes', 'nome', 'Fiat', 'Fiat Brasil', 'Parceira do Motores e Ação desde 2004, na TV, no jornal, na rádio e na internet.'),
]
CSS = """.cli{padding:80px 0;background:#fff}.cli .lead{margin-bottom:28px}
.clig{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.clig a{display:flex;flex-direction:column;gap:10px;padding:22px;border:1px solid var(--linha);border-radius:14px;color:var(--carvao);text-decoration:none;background:#fff;transition:border-color .2s}
.clig a:hover{border-color:var(--carvao)}
.clig .lg{height:64px;display:flex;align-items:center}.clig .lg img{max-height:64px;max-width:150px;object-fit:contain}
.clig .lg b{font-weight:900;font-stretch:115%;font-size:24px;letter-spacing:-.01em;line-height:1}
.clig h3{margin:0;font-size:18px}.clig p{margin:0;font-size:15px;line-height:1.45;color:var(--cinza)}"""


def bloco(h2='Clientes que confiam em nós.', lead='Marcas, consultores, clubes e meios com quem trabalhamos.', h2tag='h2 class="h2 wide"'):
    import html
    e = html.escape
    cards = ''
    for href, tipo, lg, nome, txt in CLIENTES:
        logo = f'<img src="{lg}" alt="{e(nome)}" loading="lazy">' if tipo == 'logo' else f'<b>{e(lg)}</b>'
        ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
        cards += f'<a href="{e(href)}"{ext}><span class="lg">{logo}</span><h3>{e(nome)}</h3><p>{e(txt)}</p></a>'
    tag = h2tag.split()[0]
    return f'<style>{CSS}</style><section class="cli" id="clientes"><div class="wrap"><{h2tag}>{e(h2)}</{tag}><p class="lead">{e(lead)}</p><div class="clig">{cards}</div></div></section>'
