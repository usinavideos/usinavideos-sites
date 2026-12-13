"""Destaque «Os nossos sites» (Motores e Ação, Cordial Level, Norte Basket).
Lateral fixa em ecrãs ≥1600 px; faixa antes do rodapé nos restantes."""
SITES = [
    ('https://motoreseacao.com/?utm_source=usinavideos&utm_medium=lateral&utm_campaign=nossos_sites', '/img/servicos/logo-mea-escudo-branco.png', 'Motores e Ação', 'Jornalismo automóvel desde 2002', '#0A1A33'),
    ('/cordiallevel/?utm_source=usinavideos&utm_medium=lateral&utm_campaign=nossos_sites', '/img/servicos/logo-cordial.png', 'Cordial Level', 'Imóveis · CENTURY 21 Arquitectos', '#F7F5F0'),
    ('/nortebasket/?utm_source=usinavideos&utm_medium=lateral&utm_campaign=nossos_sites', '/img/servicos/logo-nb.png', 'Norte Basket', 'Basquetebol do Norte', '#081629'),
]
CSS = """.ns{background:var(--estudio);padding:36px 0}.ns .wrap>b{display:block;font-size:13px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:14px;color:var(--cinza)}
.nsg{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
.nsg a{display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:14px;text-decoration:none;color:#F4F4F1;transition:transform .2s}
.nsg a:hover{transform:translateY(-2px)}.nsg a.cl{color:#1B3A6B;border:1px solid #E3DED2}
.nsg img{width:52px;height:52px;object-fit:contain;flex:none}.nsg span{display:flex;flex-direction:column;line-height:1.25}
.nsg strong{font-size:17px}.nsg small{font-size:13px;opacity:.85}
@media(min-width:1600px){.ns{position:fixed;right:18px;top:50%;transform:translateY(-50%);z-index:40;padding:0;background:none;width:190px}
.ns .wrap{padding:0;max-width:none}.ns .wrap>b{font-size:11px;margin-bottom:8px;text-align:right}
.nsg{grid-template-columns:1fr;gap:10px}.nsg a{flex-direction:column;align-items:flex-start;gap:8px;padding:14px;box-shadow:0 6px 18px rgba(0,0,0,.12)}
.nsg img{width:44px;height:44px}}
@media(prefers-reduced-motion:reduce){.nsg a{transition:none}.nsg a:hover{transform:none}}"""


def bloco():
    cards = ''.join(f'<a href="{h}"{" class=\"cl\"" if n == "Cordial Level" else ""} style="background:{bg}"{" target=\"_blank\" rel=\"noopener\"" if h.startswith("http") else ""}>'
                    f'<img src="{lg}" alt="" loading="lazy"><span><strong>{n}</strong><small>{d}</small></span></a>' for h, lg, n, d, bg in SITES)
    return f'<style>{CSS}</style><aside class="ns" aria-label="Os nossos sites"><div class="wrap"><b>Os nossos sites</b><div class="nsg">{cards}</div></div></aside>'
