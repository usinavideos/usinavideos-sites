#!/usr/bin/env python3
"""Gera apresentações de imóvel Cordial Level (uma página estática por imóvel).

Uso: python3 _tools/imovel.py            -> escreve t3leca/index.html e casaraofoz/index.html
Os dados de cada imóvel estão em IMOVEIS, no fim deste ficheiro.
"""
import html
import sys as _s, os as _o
_s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
from social_banner import social_banner, SOCIAL_CSS
import html, os, urllib.parse as up

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CRAMOS = 'https://century21.pt/consultores/cramos'
USINA_WA = 'https://wa.me/351912988971?text='

DIRETORES = [
    dict(nome='Casemiro Ramos', curto='Casemiro', num='351935101667', tel='+351 935 101 667',
         mail='cramos@century21.pt', site='https://century21.pt/consultores/cramos', site_txt='century21.pt/consultores/cramos'),
    dict(nome='Francisco Medeiros', curto='Francisco', num='351912706395', tel='+351 912 706 395',
         mail='franciscomedeiros@century21.pt', site='https://franciscomedeiros.century21.pt', site_txt='franciscomedeiros.century21.pt'),
]

WA_ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/><path d="M9 9.5c.3 1.8 1.8 3.6 3.6 4.4l1.2-1.1 2 .9-.4 1.6c-3.2.3-6.9-3.2-6.8-6.6l1.6-.4.9 2z"/></svg>'
TEL_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
PLAY = '<span class="play" aria-hidden="true"><svg width="40%" height="40%" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#1B3A6B"/></svg></span>'

e = html.escape


IMG_V = '20261201d'  # muda quando as fotos mudam, para o browser não mostrar as antigas


def img(name, w=None):
    return (f'img/{name}-t.jpg' if w and w <= 900 else f'img/{name}.jpg') + '?v=' + IMG_V


def simb(p, n):
    if n in p.get('sim_lbl', {}):
        return (' data-sim="1"', f'<span class="sim">{p["sim_lbl"][n]}</span>')
    return (' data-sim="1"', f'<span class="sim">{p.get("sim_txt", "Simulação")}</span>') if n in p.get('sim', ()) else ('', '')


def wa(num, txt):
    return f'https://wa.me/{num}?text=' + up.quote(txt)


CREDITO = """<section id="credito" class="credito">
  <div class="wrap cr">
    <div><span class="eyebrow" style="color:var(--gold-l)">Crédito habitação</span>
      <h2 class="h2" style="color:#fff">Ajudamos também no crédito.</h2>
      <p class="lead" style="color:#D9D3C6">A CENTURY 21 Arquitectos apoia na intermediação de crédito habitação: compara propostas de vários bancos, procura as melhores condições e oportunidades para o seu perfil e acompanha todo o processo até à escritura.</p>
      <p class="lead" style="color:#fff;font-weight:700">Fale diretamente connosco e saiba todos os detalhes e dicas.</p></div>
    <div class="crb"><a class="b wa" href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20gostava%20de%20saber%20mais%20sobre%20o%20apoio%20no%20cr%C3%A9dito%20habita%C3%A7%C3%A3o." target="_blank" rel="noopener">Falar sobre crédito · Casemiro</a>
      <a class="b wa" href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20gostava%20de%20saber%20mais%20sobre%20o%20apoio%20no%20cr%C3%A9dito%20habita%C3%A7%C3%A3o." target="_blank" rel="noopener">Falar sobre crédito · Francisco</a>
      <a class="b line" style="border-color:var(--gold-l);color:var(--gold-l)" href="https://century21.pt/credito-habitacao" target="_blank" rel="noopener">Simulador CENTURY 21 ↗</a>
      <small>Cordial Level | CENTURY 21 Arquitectos · AMI 11414. Sujeito a aprovação das instituições de crédito.</small></div>
  </div>
</section>
"""
def credito_ag(ag, curto):
    t = wa(ag['num'], f"Olá {ag['curto']}, gostava de saber mais sobre o apoio no crédito habitação.")
    return f"""<section id="credito" class="credito">
  <div class="wrap cr">
    <div><span class="eyebrow" style="color:var(--gold-l)">Crédito habitação</span>
      <h2 class="h2" style="color:#fff">{e(ag.get('cred_h2', 'Ajudamos também no crédito.'))}</h2>
      <p class="lead" style="color:#D9D3C6">A {ag.get('agencia', 'CENTURY 21 Arquitectos III')} apoia na intermediação de crédito habitação: compara propostas de vários bancos, procura as melhores condições para o seu perfil e acompanha todo o processo até à escritura.</p>
      <p class="lead" style="color:#fff;font-weight:700">Fale diretamente com o {e(ag['nome'])} e saiba todos os detalhes.</p></div>
    <div class="crb"><a class="b wa" href="{t}" target="_blank" rel="noopener">Falar sobre crédito · {e(ag['curto'])}</a>
      <a class="b line" style="border-color:var(--gold-l);color:var(--gold-l)" href="https://century21.pt/credito-habitacao" target="_blank" rel="noopener">Simulador CENTURY 21 ↗</a>
      <small>{e(ag['assin'])}. Sujeito a aprovação das instituições de crédito.</small></div>
  </div>
</section>
"""


HERO_STACK = ".hero{min-height:0!important;display:block}.hero>img{position:relative;inset:auto;display:block;width:100%;height:auto;aspect-ratio:16/9;max-height:80vh;object-fit:cover}@media(min-width:900px){.hero>img{max-height:58vh}}"
AG_CSS = ".dir .foto{width:96px;height:96px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:3px solid var(--gold-l);margin-bottom:12px;background:#fff}:root{--navy:#252526;--navy-d:#19191A;--gold:#A8986A;--gold-l:#CDBF96}.hero .band{background:rgba(25,25,26,.86)}.bar{background:rgba(25,25,26,.97)}.credito{background:#19191A}.media,.map{background:#19191A}.dirs{max-width:620px}.dirs{grid-template-columns:1fr!important}"


CREDITO_CSS = ".credito{background:#0F2438;border-top:5px solid var(--gold)}.cr{display:grid;gap:28px;align-items:center}@media(min-width:900px){.cr{grid-template-columns:1.4fr 1fr}}.crb{display:grid;gap:12px}.crb .b{text-align:center;justify-content:center}.crb small{color:#B9B3A6;font-size:13px;line-height:1.5}"


def angariacao(curto, ag=None, masc=False):
    if ag:
        n, c = ag['num'], ag['curto']
        a1 = wa(n, f'Olá {c}, tenho um imóvel e gostava de pedir uma avaliação gratuita.')
        a2 = wa(n, f'Olá {c}, tenho um imóvel para vender ou arrendar e gostava de saber como pode ajudar.')
        return f'''<section id="vender" class="ang">
  <div class="wrap">
    <span class="eyebrow">Tem um imóvel para vender ou arrendar?</span>
    <h2 class="h2">Quanto vale a sua casa? A avaliação é gratuita.</h2>
    <p class="lead">{'Este' if masc else 'Esta'} {e(curto)} foi {'apresentado' if masc else 'apresentada'} com fotografia profissional, imagens de drone e vídeo-reportagem. O {e(ag['nome'])} faz o mesmo pelo seu imóvel em {e(ag.get('zonas', 'Matosinhos, Leça da Palmeira, Maia e Gondomar'))}, do preço certo à escritura.</p>
    <div class="angs">
      <div class="angc"><b>1. Avaliação gratuita</b><p>Estudo de mercado da sua zona e preço de venda ou de renda ajustado à realidade, sem custos.</p></div>
      <div class="angc"><b>2. Apresentação profissional</b><p>Fotografia, drone e vídeo-reportagem, divulgados no site, nas redes sociais e nos portais.</p></div>
      <div class="angc"><b>3. Acompanhamento total</b><p>Visitas, negociação, crédito do comprador e documentação até à escritura.</p></div>
    </div>
    <div class="btns" style="margin-top:22px">
      <a class="b wa" href="{a1}" target="_blank" rel="noopener">{WA_ICON}Pedir avaliação gratuita · {e(c)}</a>
      <a class="b line" href="{a2}" target="_blank" rel="noopener">Quero vender ou arrendar</a>
    </div>
  </div>
</section>
'''
    m = lambda who, txt: wa(who, txt)
    c1 = m('351935101667', 'Olá Casemiro, tenho um imóvel e gostava de pedir uma avaliação gratuita.')
    f1 = m('351912706395', 'Olá Francisco, tenho um imóvel e gostava de pedir uma avaliação gratuita.')
    c2 = m('351935101667', 'Olá Casemiro, tenho um imóvel para vender ou arrendar e gostava de saber como podem ajudar.')
    return f'''<section id="vender" class="ang">
  <div class="wrap">
    <span class="eyebrow">Tem um imóvel para vender ou arrendar?</span>
    <h2 class="h2">Avaliação gratuita e uma apresentação como esta.</h2>
    <p class="lead">Este {e(curto)} foi apresentado com fotografia profissional, vídeo com o consultor e visita virtual 3D. Fazemos o mesmo pelo seu imóvel, do preço certo à escritura.</p>
    <div class="angs">
      <div class="angc"><b>1. Avaliação gratuita</b><p>Estudo de mercado da sua zona e preço de venda ou de renda ajustado à realidade, sem custos.</p></div>
      <div class="angc"><b>2. Apresentação premium</b><p>Fotografia, vídeo-reportagem e visita 3D, divulgados no site, nas redes sociais e nos portais.</p></div>
      <div class="angc"><b>3. Acompanhamento total</b><p>Visitas, negociação, crédito do comprador e documentação até à escritura.</p></div>
    </div>
    <div class="btns" style="margin-top:22px">
      <a class="b wa" href="{c1}" target="_blank" rel="noopener">{WA_ICON}Avaliação gratuita · Casemiro</a>
      <a class="b wa" href="{f1}" target="_blank" rel="noopener">{WA_ICON}Avaliação gratuita · Francisco</a>
      <a class="b line" href="{c2}" target="_blank" rel="noopener">Quero vender ou arrendar</a>
    </div>
  </div>
</section>
'''


def leads(p, ref):
    r = f' (ref. {ref})' if ref else ''
    ag = p.get('ag')
    if ag:
        n, c = ag['num'], ag['curto']
        cards = [(wa(n, f"Olá {c}, gostava de marcar uma visita {'ao' if p.get('masc') else 'à'} {p['curto']}{r}."), 'Ver ao vivo', 'Marcar visita', f'WhatsApp {c} →'),
                 (wa(n, f"Olá {c}, pode enviar-me a ficha completa {'do' if p.get('masc') else 'da'} {p['curto']}{r}?"), 'Áreas, cadernetas e documentos', 'Receber a ficha completa', 'WhatsApp →'),
                 ((wa(n, f"Olá {c}, gostava de saber as condições de arrendamento do {p['curto']}{r}."), p.get('prest', 'Condições'), 'Pedir as condições', 'WhatsApp →') if p.get('rent') else (wa(n, f"Olá {c}, gostava de simular o crédito para {'o' if p.get('masc') else 'a'} {p['curto']}{r}."), p.get('prest', 'Prestação estimada'), 'Simular o crédito', 'WhatsApp →')),
                 (f"tel:+{n}", 'Prefere falar já?', f"Ligar ao {c}", ag['tel'] + ' →')]
        return '<section id="interesse" style="padding-top:0"><div class="wrap">\n  <div class="lcards">' + ''.join(
            f'<a class="lc" href="{h}"{"" if h.startswith("tel:") else " target=\"_blank\" rel=\"noopener\""}><small>{e(a)}</small><b>{e(b)}</b><span>{e(d)}</span></a>' for h, a, b, d in cards) + '</div></div></section>'
    cv = wa('351935101667', f"Olá Casemiro, gostava de marcar uma visita ao {p['curto']}{r}.")
    fv = wa('351912706395', f"Olá Francisco, gostava de marcar uma visita ao {p['curto']}{r}.")
    ff = wa('351935101667', f"Olá Casemiro, pode enviar-me a ficha completa do {p['curto']}{r}?")
    fc = wa('351912706395', f"Olá Francisco, gostava de simular o crédito para o {p['curto']}{r}.")
    if p.get('rent'):
        fc = wa('351912706395', f"Olá Francisco, gostava de saber as condições de arrendamento do {p['curto']}{r}.")
    return f'''<section id="interesse" style="padding-top:0"><div class="wrap">
  <div class="lcards">
    <a class="lc" href="{cv}" target="_blank" rel="noopener"><small>Ver ao vivo</small><b>Marcar visita</b><span>WhatsApp Casemiro →</span></a>
    <a class="lc" href="{fv}" target="_blank" rel="noopener"><small>Com o consultor do vídeo</small><b>Visita com o Francisco</b><span>WhatsApp Francisco →</span></a>
    <a class="lc" href="{ff}" target="_blank" rel="noopener"><small>Áreas, planta e documentos</small><b>Receber a ficha completa</b><span>WhatsApp →</span></a>
    <a class="lc" href="{fc}" target="_blank" rel="noopener"><small>{e(p.get('prest', 'Prestação estimada'))}</small><b>{'Pedir as condições' if p.get('rent') else 'Simular o crédito'}</b><span>WhatsApp →</span></a>
  </div></div></section>'''


ANG_CSS = ".ang{background:var(--cream);border-top:5px solid var(--gold)}.angs{display:grid;gap:14px;margin-top:22px}@media(min-width:900px){.angs{grid-template-columns:repeat(3,1fr)}}.angc{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px}.angc b{color:var(--navy);font-size:18px}.angc p{margin:8px 0 0;color:var(--muted)}.lcards{display:grid;gap:12px;grid-template-columns:1fr 1fr}@media(min-width:900px){.lcards{grid-template-columns:repeat(4,1fr)}}.lc{display:flex;flex-direction:column;gap:4px;padding:16px;border-radius:14px;background:var(--navy);color:var(--cream);text-decoration:none;border-bottom:4px solid var(--gold)}.lc small{color:var(--gold-l);font-size:12px;text-transform:uppercase;letter-spacing:.06em}.lc b{font-size:18px;line-height:1.2}.lc span{font-size:13px;color:#C9D2DE;margin-top:auto}"


CSS = r"""
:root{--navy:#1B3A6B;--navy-d:#12284B;--gold:#B8962E;--gold-l:#D4B562;--cream:#F7F5F0;--ink:#1E2328;--muted:#5E6873;--line:#E3DED2;
--serif:'Cormorant Garamond',Georgia,serif;--sans:'Mulish',system-ui,-apple-system,sans-serif;--max:1120px}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.65;padding-bottom:100px;font-variant-numeric:lining-nums}
@media(min-width:900px){body{padding-bottom:0}}
img{max-width:100%;display:block}h1,h2,h3{font-family:var(--serif);font-weight:500;line-height:1.1;margin:0;text-wrap:balance}p{margin:0}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}section{padding:80px 0;scroll-margin-top:56px}
.eyebrow{font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);font-weight:700}
.h2{font-size:clamp(30px,4.6vw,46px);color:var(--navy);margin:10px 0 14px}
.lead{color:var(--muted);font-size:17px;max-width:680px}
.nav{position:sticky;top:0;z-index:20;background:var(--navy);border-bottom:1px solid var(--gold)}
.nav .wrap{display:flex;align-items:center;gap:22px;min-height:56px;overflow-x:auto;white-space:nowrap;font-size:13px;letter-spacing:.08em}
.nav .brand{font-family:var(--serif);font-size:21px;color:var(--cream);text-decoration:none;margin-right:auto;letter-spacing:.03em}
.nav .brand b{color:var(--gold-l);font-weight:600}
.nav a{color:var(--cream);text-decoration:none}.nav a:hover{color:var(--gold-l)}
.hero{position:relative;min-height:88vh;min-height:88svh;display:flex;align-items:flex-end;padding:0;background:var(--navy);overflow:hidden}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero .band{position:relative;width:100%;background:rgba(18,40,75,.88);border-top:1px solid var(--gold)}
.hero .band .wrap{padding-top:30px;padding-bottom:34px;color:var(--cream);display:flex;flex-direction:column;gap:8px}
.hero .loc{font-size:12px;letter-spacing:.24em;color:var(--gold-l);text-transform:uppercase;font-weight:700}
.hero h1{font-size:clamp(40px,7.4vw,80px);line-height:1.02}
.hero .sub{font-size:18px}
.hero .price{font-family:var(--serif);font-size:clamp(30px,4vw,40px);color:var(--gold-l);font-weight:600;margin-top:4px}
.hero .by{font-size:13px;color:#C9D2DE}
.quote{max-width:860px;margin:0 auto;padding:84px 20px 64px;text-align:center;display:flex;flex-direction:column;gap:26px}
.quote p.q{font-family:var(--serif);font-style:italic;font-size:clamp(26px,4vw,38px);line-height:1.3;color:var(--navy);text-wrap:balance}
.quote .rule{width:64px;height:1px;background:var(--gold);margin:0 auto}
.quote p.t{font-size:17px;text-wrap:pretty}
.facts{display:grid;grid-template-columns:repeat(2,1fr);gap:1px;background:var(--line);border:1px solid var(--line);margin-top:28px}
@media(min-width:760px){.facts{grid-template-columns:repeat(4,1fr)}}
.facts div{background:#fff;padding:18px 16px}
.facts b{display:block;font-family:var(--serif);font-size:30px;color:var(--navy);font-weight:600;line-height:1.05}
.facts span{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.feat{display:grid;gap:10px 28px;margin:28px 0 0;padding:0;list-style:none}
@media(min-width:760px){.feat{grid-template-columns:1fr 1fr}}
.feat li{padding-left:18px;position:relative}.feat li::before{content:"";position:absolute;left:0;top:.75em;width:9px;height:1px;background:var(--gold)}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}.chips span{border:1px solid var(--gold);padding:8px 16px;border-radius:999px;font-weight:700;font-size:15px;color:var(--navy);background:#fff}
.dark .chips span{background:transparent;color:var(--cream)}
.lprice{font-family:var(--serif);font-size:clamp(30px,4vw,38px);color:var(--gold);font-weight:600;margin-top:10px;font-variant-numeric:lining-nums}.lprice small{font-family:var(--sans,inherit);font-size:14px;font-weight:600;color:var(--muted);margin-left:10px;letter-spacing:.04em}.dark .lprice{color:var(--gold-l)}.dark .lprice small{color:#C9D2DE}
.rooms{width:100%;border-collapse:collapse;margin-top:24px;font-size:15px;background:#fff;border:1px solid var(--line)}
.rooms td{padding:11px 16px;border-bottom:1px solid var(--line)}.rooms td:last-child{text-align:right;font-weight:700;color:var(--navy);white-space:nowrap}
.dark{background:var(--navy);color:var(--cream)}.dark .h2{color:var(--cream)}.dark .lead{color:#C9D2DE}
.media{position:relative;width:100%;aspect-ratio:16/9;margin-top:24px;border:1px solid var(--gold);overflow:hidden;background:#0F2438}
.media button,.media a.tour{position:absolute;inset:0;width:100%;height:100%;padding:0;border:0;background:#0F2438;cursor:pointer;display:block}
.media.vert{aspect-ratio:9/16;max-width:420px;margin-left:auto;margin-right:auto}
.media img{width:100%;height:100%;object-fit:cover;opacity:.9}
.media iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:clamp(64px,9vw,100px);height:clamp(64px,9vw,100px);border-radius:50%;background:rgba(212,181,98,.96);box-shadow:0 10px 30px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center}
.tourlabel{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:var(--gold-l);color:var(--navy);font-weight:700;padding:14px 22px;letter-spacing:.06em;white-space:nowrap}
.strip{display:grid;gap:8px;margin-top:28px;grid-template-columns:1fr}
@media(min-width:640px){.strip.n2{grid-template-columns:1fr 1fr}.strip.n3{grid-template-columns:2fr 1fr}.strip.n3 button:first-child{grid-row:span 2}}
.strip button{padding:0;border:0;background:#E9E4D8;cursor:zoom-in;overflow:hidden;aspect-ratio:4/3}
.strip.n1 button{aspect-ratio:16/9}
@media(min-width:640px){.strip.n3 button:first-child{aspect-ratio:auto}}
.strip img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
.strip button,.gal button{position:relative}
.sim{position:absolute;left:8px;bottom:8px;background:rgba(18,40,75,.86);color:#F7F5F0;font-size:11px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;padding:4px 8px;pointer-events:none}
.hero.plain{min-height:62vh;min-height:62svh;background:linear-gradient(160deg,#1B3A6B 0%,#12284B 100%)}
.hero.plain .logo{position:absolute;top:28px;left:50%;transform:translateX(-50%);width:min(220px,46vw);height:auto;opacity:.95}.strip button:hover img{transform:scale(1.03)}
.gal{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:28px}
@media(min-width:900px){.gal{grid-template-columns:repeat(4,1fr);gap:10px}.gal button:nth-child(5n+1){grid-column:span 2;grid-row:span 2}}
.gal button{padding:0;border:0;background:#E9E4D8;cursor:zoom-in;aspect-ratio:4/3;overflow:hidden}
.gal img{width:100%;height:100%;object-fit:cover;transition:transform .4s}.gal button:hover img{transform:scale(1.03)}
.more{margin-top:16px;font-size:14px;color:var(--muted)}
.lb{position:fixed;inset:0;z-index:60;background:rgba(8,16,30,.95);display:none;align-items:center;justify-content:center}
.lb.on{display:flex}.lb img{max-width:94vw;max-height:84vh;object-fit:contain}
.lb button{position:absolute;background:none;border:0;color:#fff;font-size:34px;cursor:pointer;padding:12px 18px}
.lb .x{top:8px;right:8px}.lb .p{left:4px;top:50%;transform:translateY(-50%)}.lb .n{right:4px;top:50%;transform:translateY(-50%)}
.lb .c{position:absolute;bottom:14px;left:0;right:0;text-align:center;color:#C9D2DE;font-size:13px}
.map{position:relative;width:100%;aspect-ratio:16/9;margin-top:24px;border:1px solid var(--gold);overflow:hidden;background:#0F2438}
@media(max-width:640px){.map{aspect-ratio:4/5}}
.map iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.maplink{display:inline-block;margin-top:20px;color:var(--navy);font-weight:700}
.dirs{display:grid;gap:16px;margin-top:28px}@media(min-width:800px){.dirs{grid-template-columns:1fr 1fr}}
.dir{background:#fff;border:1px solid var(--line);padding:26px 24px;display:flex;flex-direction:column;gap:12px}
.dir h3{font-size:32px;color:var(--navy)}.dir .role{font-size:13px;color:var(--muted);margin-top:-6px}
.btns{display:grid;gap:10px}
.b{display:flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:8px 16px;border-radius:999px;text-decoration:none;font-weight:700;font-size:15px;text-align:center}
.b.wa{background:#1E9E4A;color:#fff}.b.navy{background:var(--navy);color:var(--cream)}.b.line{border:1px solid var(--navy);color:var(--navy)}
.b small{font-weight:400;font-size:12px;display:block}
.b:hover{filter:brightness(1.08)}
.cta-lbl{font-family:var(--serif);font-style:italic;font-size:24px;color:var(--gold);margin:4px 0 -4px}
.bar-lbl{grid-column:1/-1;margin:0 0 -2px;text-align:center;font-family:var(--serif);font-style:italic;font-size:19px;color:var(--gold-l);line-height:1.1}
.mail{font-size:14px;color:var(--muted)}.mail a{color:var(--navy)}
.allprops{margin-top:28px;display:flex;flex-wrap:wrap;gap:10px 24px;justify-content:space-between;align-items:center;padding:20px 24px;background:var(--navy);color:var(--cream);text-decoration:none;border-left:4px solid var(--gold)}
.allprops span{font-family:var(--serif);font-size:clamp(20px,3.2vw,26px);word-break:break-word}
.allprops small{display:block;font-family:var(--sans);font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold-l);font-weight:700}
.allprops b{color:var(--gold-l);font-size:15px}
.sig{margin-top:36px;text-align:center;font-family:var(--serif);font-style:italic;font-size:clamp(22px,3.6vw,30px);color:var(--navy)}
footer{background:var(--navy-d);color:#C9D2DE;font-size:13px}
footer .wrap{padding-top:32px;padding-bottom:32px;display:flex;flex-wrap:wrap;gap:20px;justify-content:space-between;align-items:center}
footer .usina{display:flex;align-items:center;gap:12px;color:inherit;text-decoration:none}footer .usina img{height:36px;width:auto}
footer a{color:inherit}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:40;display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(18,40,75,.97);border-top:1px solid var(--gold)}
.bar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;border-radius:999px;background:#1E9E4A;color:#fff;text-decoration:none;font-weight:700;font-size:14px}
.bar:has(.tel){grid-template-columns:1fr auto 1fr auto}.bar a.tel{background:transparent;border:1px solid var(--gold-l);padding:0 14px}.bar a.tel span{display:none}
@media(max-width:440px){.bar:has(.tel){gap:6px;padding-left:8px;padding-right:8px}.bar:has(.tel) a{gap:6px;font-size:13px;min-width:0}.bar:has(.tel) a img{display:none}.bar a.tel{padding:0 12px}}
@media(min-width:900px){.bar:has(.tel){grid-template-columns:auto auto auto auto}.bar a.tel span{display:inline}}
@media(min-width:900px){.bar{left:auto;right:18px;bottom:18px;grid-template-columns:auto auto;border:1px solid var(--gold);border-radius:22px;padding:10px 10px 10px}.bar a{padding:0 18px}}
"""

JS = r"""
(function(){
var g=[].slice.call(document.querySelectorAll('.strip button,.gal button')),lb=document.querySelector('.lb'),li=lb.querySelector('img'),lc=lb.querySelector('.c'),i=0;
function show(k){i=(k+g.length)%g.length;li.src=g[i].dataset.full;li.alt=g[i].querySelector('img').alt;lc.textContent=(i+1)+' / '+g.length+(g[i].dataset.sim?' · Simulação, imagem gerada digitalmente':'');}
g.forEach(function(b,k){b.addEventListener('click',function(){show(k);lb.classList.add('on');lb.querySelector('.x').focus();});});
lb.querySelector('.x').onclick=function(){lb.classList.remove('on');};
lb.querySelector('.p').onclick=function(){show(i-1);};lb.querySelector('.n').onclick=function(){show(i+1);};
lb.addEventListener('click',function(ev){if(ev.target===lb)lb.classList.remove('on');});
document.addEventListener('keydown',function(ev){if(!lb.classList.contains('on'))return;if(ev.key==='Escape')lb.classList.remove('on');if(ev.key==='ArrowLeft')show(i-1);if(ev.key==='ArrowRight')show(i+1);});
var v=document.querySelector('.media button[data-yt]');
if(v)v.addEventListener('click',function(){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+v.dataset.yt+'?autoplay=1&rel=0';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title='Vídeo do imóvel';v.replaceWith(f);},{once:true});
})();
"""


def _build(p):
    ref = p['ref']
    ficha = f'https://century21.pt/comprar/{ref}'
    msg = lambda nome: f"Olá {nome}, vi a apresentação do imóvel {p['curto']}{f' (ref. {ref})' if ref else ''} e gostaria de mais informações."
    navs = p.get('navs') or [('ficha', 'O imóvel'), ('galeria', 'Fotografias')]
    if not p.get('navs'):
        if p.get('video') or p.get('video_file'): navs.insert(1, ('video', 'Vídeo'))
        if p.get('tour'): navs.insert(2 if p.get('video') else 1, ('tour', 'Visita 3D'))
    if not p['gallery']: navs = [n for n in navs if n[0] != 'galeria']
    navs = navs + [('localizacao', 'Localização'), ('contacto', 'Contacto')]
    nav = ''.join(f'<a href="#{a}">{b}</a>' for a, b in navs)

    facts = ''.join(f'<div><b>{e(v)}</b><span>{e(k)}</span></div>' for k, v in p['facts'])
    feat = ''.join(f'<li>{e(x)}</li>' for x in p['features'])
    rooms = ''
    if p.get('rooms'):
        rooms = '<table class="rooms"><tbody>' + ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in p['rooms']) + '</tbody></table>'

    caps = dict(p['gallery'])
    def strip(names):
        if not names: return ''
        bt = ''.join(f'<button data-full="{img(n)}"{simb(p, n)[0]} aria-label="Ampliar: {e(caps.get(n, p["alt"]))}"><img src="{img(n, 900)}" alt="{e(caps.get(n, p["alt"]))}" loading="lazy">{simb(p, n)[1]}</button>' for n in names)
        return f'<div class="strip n{len(names)}">{bt}</div>'

    def sec(x):
        paras = ''.join(f'<p class="lead" style="margin-top:12px">{e(t)}</p>' for t in x.get('paras', []))
        chips = ('<div class="chips">' + ''.join(f'<span>{e(c)}</span>' for c in x['chips']) + '</div>') if x.get('chips') else ''
        cls = ' class="dark"' if x.get('dark') else ''
        return f'''<section id="{x['id']}"{cls}>
  <div class="wrap">
    <span class="eyebrow">{e(x['eb'])}</span>
    <h2 class="h2">{e(x['h2'])}</h2>{paras}{chips}{strip(x.get('photos'))}
  </div>
</section>'''
    extras = ''.join(sec(x) for x in p.get('extras', []))

    def lote(x):
        lf = ''.join(f'<div><b>{e(v)}</b><span>{e(k)}</span></div>' for k, v in x['facts'])
        paras = ''.join(f'<p class="lead" style="margin-top:12px">{e(t)}</p>' for t in x.get('paras', []))
        chips = ('<div class="chips">' + ''.join(f'<span>{e(c)}</span>' for c in x['chips']) + '</div>') if x.get('chips') else ''
        la, lo = x['geo']
        strips = ''.join(strip(g) for g in x['photos'])
        cls = ' class="dark"' if x.get('dark') else ''
        lk = 'var(--gold-l)' if x.get('dark') else 'var(--navy)'
        return f'''<section id="{x['id']}"{cls}>
  <div class="wrap">
    <span class="eyebrow">{e(x['eb'])}</span>
    <h2 class="h2">{e(x['h2'])}</h2>
    <p class="lprice">{e(x['price'])} <small>Ref. {x['ref']}</small></p>{paras}{strips}
    <div class="facts">{lf}</div>{chips}
    <p class="more" style="margin-top:18px"><a href="https://www.google.com/maps/dir/?api=1&destination={la},{lo}" target="_blank" rel="noopener" style="color:{lk}">Localização no Google Maps ↗</a> · <a href="https://century21.pt/comprar/{x['ref']}" target="_blank" rel="noopener" style="color:{lk}">Ficha CENTURY 21 (ref. {x['ref']}) ↗</a></p>
  </div>
</section>'''
    lotes = ''.join(lote(x) for x in p.get('lotes', []))
    closing = sec(p['closing']) if p.get('closing') else ''
    ficha_lead = ''.join(f'<p class="lead" style="margin-top:12px">{e(t)}</p>' for t in p.get('ficha_lead', []))
    feat_h = f'<h3 style="margin-top:36px;font-size:28px;color:var(--navy)">{e(p["feat_h3"])}</h3>' if p.get('feat_h3') else ''
    rooms_h = f'<h3 style="margin-top:36px;font-size:28px;color:var(--navy)">{e(p["rooms_h3"])}</h3>' if p.get('rooms_h3') else ''

    if p.get('geo'):
        la, lo = p['geo']
        maplink = f'https://www.google.com/maps/dir/?api=1&destination={la},{lo}'
        mapframe = f'<div class="map"><iframe title="Localização aproximada do imóvel" src="https://maps.google.com/maps?q={la},{lo}&z=16&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
    else:
        maplink = 'https://www.google.com/maps/search/?api=1&query=' + up.quote(p['maps']); mapframe = ''

    video = ''
    if p.get('video_file'):
        video = f'''<section id="video" class="dark">
  <div class="wrap">
    <span class="eyebrow">O vídeo</span>
    <h2 class="h2">{e(p.get('video_h2', 'Conheça o imóvel em vídeo'))}</h2>
    <div class="media" style="aspect-ratio:16/9"><video controls playsinline preload="none" poster="{img(p.get('video_img', p.get('hero')))}" style="width:100%;height:100%;display:block;background:#000"><source src="{p['video_file']}" type="video/mp4"></video></div>
  </div>
</section>'''
    elif p.get('video'):
        video = f'''<section id="video" class="dark">
  <div class="wrap">
    <span class="eyebrow">O vídeo</span>
    <h2 class="h2">{e(p.get('video_h2', 'Conheça o imóvel em vídeo'))}</h2>
    <div class="media{' vert' if p.get('video_vertical') else ''}"><button data-yt="{p['video']}" aria-label="Ver o vídeo do imóvel"><img src="{img(p.get('video_img', p.get('hero')))}" alt="" loading="lazy">{PLAY}</button></div>
  </div>
</section>'''
    tour = ''
    if p.get('tour'):
        tour = f'''<section id="tour" style="padding-bottom:0">
  <div class="wrap">
    <span class="eyebrow">Visita virtual 3D</span>
    <h2 class="h2">Percorra a casa ao seu ritmo</h2>
    <p class="lead">Visita navegável a 360°, em ecrã inteiro, no telemóvel ou no computador.</p>
    <div class="media"><a class="tour" href="{p['tour']}" target="_blank" rel="noopener"><img src="{img(p['tour_img'])}" alt="" loading="lazy"><span class="tourlabel">Abrir a visita 3D ↗</span></a></div>
  </div>
</section>'''

    gal = ''.join(
        f'<button data-full="{img(g)}"{simb(p, g)[0]} aria-label="Ampliar: {e(a)}"><img src="{img(g, 900)}" alt="{e(a)}" loading="lazy">{simb(p, g)[1]}</button>'
        for g, a in p['gallery'])

    def dir_card(d):
        return f'''<article class="dir">
        {f'<img class="foto" src="{d["foto"]}" alt="{e(d["nome"])}" width="96" height="96">' if d.get('foto') else ''}<h3>{d['nome']}</h3>
        <p class="role">{d.get('role', 'Consultor · Cordial Level | CENTURY 21 Arquitectos · AMI 11414')}</p>
        <p class="cta-lbl">Fale comigo!</p>
        <div class="btns">
          <a class="b wa" href="{wa(d['num'], msg(d['curto']))}" target="_blank" rel="noopener">{WA_ICON}WhatsApp {d['curto']}</a>
          <a class="b line" href="tel:+{d['num']}">{TEL_ICON}Ligar · {d['tel']}</a>
          <small style="display:block;text-align:center;font-size:12px;color:#77716E;margin-top:-4px">Chamada para a rede móvel nacional</small>
          <a class="b line" href="{d['site']}" target="_blank" rel="noopener">Site CENTURY 21</a>
        </div>
        <p class="mail">E-mail: <a href="mailto:{d['mail']}?subject={up.quote(('Ref. ' + ref + ' · ' if ref else '') + p['curto'])}">{d['mail']}</a></p>
      </article>'''

    ag = p.get('ag')
    dirs = [ag] if ag else DIRETORES
    base = ag['base'] if ag else 'cordiallevel'
    assin = ag['assin'] if ag else 'Cordial Level | CENTURY 21 Arquitectos · AMI 11414'
    bar = ''.join(f'<a href="{wa(d["num"], msg(d["curto"]))}" target="_blank" rel="noopener" aria-label="Fale comigo: WhatsApp {d["nome"]}">{WA_ICON}{d["curto"]}</a>' for d in dirs)
    if ag: bar += f'<a href="tel:+{ag["num"]}" aria-label="Ligar a {ag["nome"]}" style="background:transparent;border:1px solid var(--gold-l)">{TEL_ICON}Ligar</a>'
    if not ag and p.get('bar_tel'):
        bar = ''.join(f'<a href="{wa(d["num"], msg(d["curto"]))}" target="_blank" rel="noopener" aria-label="Fale comigo: WhatsApp {d["nome"]}">{WA_ICON}{d["curto"]}</a>'
                      f'<a class="tel" href="tel:+{d["num"]}" aria-label="Ligar a {d["nome"]}, {d["tel"]}">{TEL_ICON}<span>Ligar</span></a>' for d in dirs)
    usina = USINA_WA + up.quote(f"Olá Freire, vi a apresentação do imóvel {p['curto']} e gostaria de saber mais sobre os serviços da Usina Vídeos.")

    return f'''<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:image" content="{f"https://usinavideos.pt/{base}/{p['slug']}/img/{p['hero']}.jpg" if p.get('hero') else 'https://usinavideos.pt/cordiallevel/img/capa-logo.jpg'}">
<meta name="theme-color" content="{'#252526' if ag else '#1B3A6B'}">
<link rel="icon" href="/img/logo/usina-simbolo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Mulish:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}{CREDITO_CSS}{SOCIAL_CSS}{ANG_CSS if p.get('angariacao', True) else ''}{AG_CSS if ag else ''}{HERO_STACK if p.get('hero_stack') else ''}</style>
</head>
<body>
<nav class="nav" aria-label="Secções"><div class="wrap"><a class="brand" href="{'#inicio' if ag else '../'}">{ag['brand'] if ag else 'Cordial <b>Level</b>'}</a>{nav}</div></nav>

<header id="inicio" class="hero{'' if p.get('hero') else ' plain'}">
  {f'<img src="{img(p["hero"], 2200)}" srcset="{img(p["hero"], 900)} 900w, {img(p["hero"], 2200)} 1920w" sizes="100vw" alt="{e(p["hero_alt"])}" fetchpriority="high"' + (f' style="object-position:{p["hero_pos"]}"' if p.get("hero_pos") else '') + '>' if p.get('hero') else ('' if ag else '<img class="logo" src="../img/logo-cordial-level-claro.png" alt="Cordial Level">')}
  <div class="band"><div class="wrap">
    <div class="loc">{e(p['loc'])}</div>
    <h1>{e(p['h1'])}</h1>
    <p class="sub">{e(p['sub'])}</p>
    <div class="price">{e(p['price'])}</div>
    <p class="by">{e(assin)}{f" · Ref. {ref}" if ref else ""}</p>
  </div></div>
</header>
{video if p.get('video_top') else ''}
<div class="quote">
  <p class="q">“{e(p['quote'])}”</p>
  <div class="rule"></div>
  <p class="t">{e(p['intro'])}</p>
</div>
{('<div class="wrap" style="margin-top:-24px;margin-bottom:56px">' + strip(p['photos_intro']) + '</div>') if p.get('photos_intro') else ''}
{leads(p, ref) if p.get('angariacao', True) else ''}

{lotes}{'' if p.get('lotes') else f'''<section id="ficha" style="padding-top:0">
  <div class="wrap">
    <span class="eyebrow">O imóvel</span>
    <h2 class="h2">{e(p['ficha_h2'])}</h2>{ficha_lead}{strip(p.get('photos_ficha'))}
    <div class="facts">{facts}</div>
    {rooms_h}{rooms}{strip(p.get('photos_rooms'))}
    {feat_h}<ul class="feat">{feat}</ul>
  </div>
</section>'''}
{extras}

{'' if p.get('video_top') else video}
{tour}

{'' if not p['gallery'] else f'''<section id="galeria">
  <div class="wrap">
    <span class="eyebrow">Fotografias</span>
    <h2 class="h2">{e(p.get('gal_h2', ''))}</h2>
    <div class="gal">{gal}</div>
    <p class="more">Toque numa fotografia para ampliar. {e(p.get('gal_note', ''))}</p>
  </div>
</section>'''}

<section id="localizacao" class="dark">
  <div class="wrap">
    <span class="eyebrow">Localização</span>
    <h2 class="h2">{e(p['loc_h2'])}</h2>
    <p class="lead">{e(p['loc_txt'])}</p>
    {mapframe}
    <a class="maplink" style="color:var(--gold-l)" href="{maplink}" target="_blank" rel="noopener">Abrir no Google Maps · obter direções ↗</a>
  </div>
</section>

{closing}
{'' if (p.get('rent') and not p.get('credito')) else (credito_ag(ag, p['curto']) if ag else CREDITO)}{angariacao(p['curto'], ag, p.get('masc')) if p.get('angariacao', True) else ''}<section id="contacto">
  <div class="wrap">
    <span class="eyebrow">Contacto</span>
    <h2 class="h2">Marque a sua visita</h2>
    <p class="lead">{f"Fale diretamente com o consultor {e(ag['nome'])}." if ag else 'Fale diretamente com um dos consultores da Cordial Level.'}</p>
    <div class="dirs">{''.join(dir_card(d) for d in dirs)}</div>
    <a class="allprops" href="{ag['site'] if ag else CRAMOS}" target="_blank" rel="noopener"><span><small>{f"Todos os imóveis do {e(ag['nome'])}" if ag else 'Todos os imóveis da Cordial Level'}</small>{ag['site_txt'] if ag else 'century21.pt/consultores/cramos'}</span><b>Ver a carteira completa →</b></a>
    <p class="more" style="margin-top:14px">{(f'<a href="{p["ficha_url"]}" target="_blank" rel="noopener" style="color:var(--navy)">Ver o anúncio no site CENTURY 21 (ref. {ref}) ↗</a>' if p.get('ficha_url') else '') or ' · '.join(f'<a href="https://century21.pt/comprar/{r}" target="_blank" rel="noopener" style="color:var(--navy)">Ficha CENTURY 21 (ref. {r}) ↗</a>' for r in p.get('refs', [ref]))}</p>
    <p class="sig">{e(ag['sig']) if ag else 'A sua exigência, a nossa assinatura.'}</p>
  </div>
</section>

{'' if ag else '<section id="redes" style="padding-top:0"><div class="wrap">' + social_banner('cl') + '</div></section>'}

<footer><div class="wrap">
  <span><b style="color:#F7F5F0;font-weight:700">{e(assin)}</b> · {(f'<a href="{ag["ig"]}">Instagram {ag.get("ig_txt", "@josembacelar")}</a>{f' · <a href="{ag["fb"]}">Facebook</a>' if ag.get("fb") else ''}{f' · <a href="{ag["li"]}">LinkedIn</a>' if ag.get("li") else ''} · <a href="{ag["site"]}">{ag["site_txt"]}</a>' if ag else '<a href="https://www.instagram.com/cordiallevel/">Instagram</a> · <a href="https://www.facebook.com/cordiallevel/">Facebook</a> · <a href="https://www.youtube.com/@CordialLevelPT">YouTube</a>')}<br>{e(p['legal'])} Cada agência CENTURY 21 é jurídica e financeiramente independente.</span>
  <a class="usina" href="{usina}" target="_blank" rel="noopener" aria-label="Usina Vídeos — WhatsApp"><span>Produção audiovisual</span><img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos" width="1367" height="298"></a>
</div></footer>

<nav class="bar" aria-label="Contacto rápido por WhatsApp"><p class="bar-lbl">Fale diretamente connosco</p>{bar}{"<small style=\"grid-column:1/-1;text-align:center;font-size:11px;color:#C9C2B0;margin-top:-2px\">Chamada para a rede móvel nacional</small>" if p.get("bar_tel") else ""}</nav>

<div class="lb" role="dialog" aria-modal="true" aria-label="Fotografia ampliada"><img alt=""><button class="x" aria-label="Fechar">×</button><button class="p" aria-label="Anterior">‹</button><button class="n" aria-label="Seguinte">›</button><div class="c"></div></div>
<script>{JS}</script>
</body>
</html>
'''


LECA_G = [
    ('leca-37', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-38', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-40', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-44', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-43', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-45', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-46', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-39', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-41', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-42', 'O edifício e o mar de Leça, vistos de drone'),
    ('leca-34', 'Fachada do edifício'),
    ('leca-35', 'Fachada do edifício'),
    ('leca-36', 'Fachada do edifício'),
    ('leca-1', 'Sala com 41,91 m²'),
    ('leca-2', 'Sala com 41,91 m²'),
    ('leca-3', 'Sala com 41,91 m²'),
    ('leca-5', 'Sala com 41,91 m²'),
    ('leca-7', 'Sala com 41,91 m²'),
    ('leca-8', 'Sala com 41,91 m²'),
    ('leca-4', 'Zona de refeições'),
    ('leca-6', 'Zona de refeições'),
    ('leca-11', 'Cozinha'),
    ('leca-10', 'Cozinha'),
    ('leca-9', 'Cozinha'),
    ('leca-12', 'Lavandaria'),
    ('leca-13', 'Lavandaria'),
    ('leca-21', 'Suíte'),
    ('leca-22', 'Suíte'),
    ('leca-23', 'Suíte'),
    ('leca-18', 'Casa de banho da suíte'),
    ('leca-19', 'Casa de banho da suíte'),
    ('leca-20', 'Casa de banho da suíte'),
    ('leca-24', 'Quarto'),
    ('leca-25', 'Quarto'),
    ('leca-14', 'Quarto'),
    ('leca-15', 'Quarto'),
    ('leca-16', 'Quarto'),
    ('leca-27', 'Casa de banho comum'),
    ('leca-28', 'Casa de banho comum'),
    ('leca-29', 'Casa de banho comum'),
    ('leca-30', 'Vestíbulo dos quartos e arrumação'),
    ('leca-17', 'Vestíbulo dos quartos e arrumação'),
    ('leca-31', 'Garagem com 2 lugares'),
    ('leca-32', 'Garagem com 2 lugares'),
    ('leca-33', 'Garagem com 2 lugares'),
]

FOZ_G = [
    ('foz-f52', 'A fachada da casa'), ('foz-f79', 'A rua vista da varanda'), ('foz-f80', 'A rua Senhora da Luz'),
    ('foz-f43', 'Vista sobre os telhados até ao mar'), ('foz-f45', 'Luz natural no último piso'),
    ('foz-f2', 'Sala com tetos trabalhados'), ('foz-f3', 'Sala'), ('foz-f94', 'Sala com móveis de época'), ('foz-f67', 'Sala de estar'),
    ('foz-f6', 'Escritório'), ('foz-f90', 'Sala de jantar'), ('foz-f91', 'Sala de jantar'), ('foz-f81', 'Cozinha'),
    ('foz-f84', 'Cozinha'), ('foz-f14', 'Entrada e corredor'), ('foz-f11', 'Hall e escadas'), ('foz-f87', 'Casa de banho'),
    ('foz-f15', 'Escadaria com claraboia'), ('foz-f100', 'Claraboia'), ('foz-f40', 'Quarto principal'), ('foz-f41', 'Quarto principal'),
    ('foz-f42', 'Janela com vista'), ('foz-f31', 'Quarto'), ('foz-f21', 'Quarto com varanda'), ('foz-f24', 'Quarto'),
    ('foz-f18', 'Quarto no sótão'), ('foz-f70', 'Quarto'), ('foz-f97', 'Casa de banho'),
    ('foz-f58', 'A rua e os telhados, vistos de drone'), ('foz-f59', 'A casa vista de drone'), ('foz-f61', 'A fachada vista de drone'),
    ('foz-f54', 'Os telhados da Foz'),
]

IMOVEIS = {
    't3leca': dict(
        ficha_url='https://century21.pt/ref/C0393-01659', prest='Simulação personalizada', bar_tel=True,
        ref='C0393-01659', curto='T3 Leça da Palmeira',
        title='T3 com 2 lugares de garagem em Leça da Palmeira · Cordial Level',
        desc='T3 com 138 m², sala de 41,91 m², suíte, orientação Norte/Sul e 2 lugares de garagem em Leça da Palmeira. 550 000 €.',
        hero='leca-37', hero_alt='T3 em Leça da Palmeira, junto ao mar',
        loc='Rua Francisco Sá Carneiro · Leça da Palmeira · Matosinhos', h1='T3 em Leça da Palmeira',
        sub='138 m², suíte, orientação Norte/Sul e 2 lugares de garagem, perto do mar.',
        price='550 000 €',
        quote='Viver em um apartamento onde o espaço não é um luxo, é realidade.',
        intro='Este magnífico T3 em Leça da Palmeira, com 138 m² de área, distingue-se pelas suas áreas generosas, excelente organização dos espaços, orientação Norte/Sul e pela comodidade de dispor de 2 lugares de garagem. Uma solução ideal para quem procura uma habitação familiar com dimensão, conforto e funcionalidade, numa das zonas mais procuradas do concelho de Matosinhos.',
        photos_intro=['leca-1', 'leca-21', 'leca-11'],
        photos_ficha=['leca-3', 'leca-4'],
        photos_rooms=['leca-18', 'leca-24', 'leca-12'],
        ficha_h2='Um T3 onde as áreas fazem a diferença',
        ficha_lead=['A zona social é marcada por uma ampla sala com 41,91 m², um espaço generoso e versátil, com capacidade para criar distintas áreas de estar e jantar, perfeito para receber família e amigos.',
                    'A cozinha, com 9,53 m², é complementada por uma prática lavandaria de 3,36 m², proporcionando maior funcionalidade no dia a dia. Na zona privada, uma distribuição pensada para garantir conforto e privacidade.'],
        facts=[('Área útil', '138 m²'), ('Sala', '41,91 m²'), ('Quartos', '3 · 1 suíte'), ('Casas de banho', '2'),
               ('Garagem', '2 lugares'), ('Arrumação', '5,32 m²'), ('Orientação', 'Norte / Sul'), ('Certificado energético', 'C')],
        rooms_h3='Áreas por divisão',
        rooms=[('Sala', '41,91 m²'), ('Suíte', '18,78 m²'), ('Casa de banho da suíte', '5,18 m²'), ('Quarto', '13,37 m²'),
               ('Quarto', '11,12 m²'), ('Cozinha', '9,53 m²'), ('Vestíbulo dos quartos', '5,45 m²'), ('Arrumação', '5,32 m²'),
               ('Casa de banho comum', '4,00 m²'), ('Vestíbulo de entrada', '3,55 m²'), ('Vestíbulo', '3,50 m²'), ('Lavandaria', '3,36 m²'),
               ('2 lugares de garagem', '27,95 m²')],
        feat_h3='Conforto e equipamento',
        features=['Pavimento em soalho de afizélia com piso radiante', 'Teto falso em gesso cartonado', 'Porta de segurança',
                  'Recuperador de calor', 'Banheiras', 'Termoacumulador', 'Exaustor', 'Videoporteiro',
                  'Caixilharia com vidro duplo', 'Orientação Norte/Sul'],
        extras=[
            dict(id='garagem', eb='Estacionamento', h2='2 lugares de garagem', dark=True,
                 photos=['leca-32', 'leca-31'],
                 paras=['A propriedade dispõe ainda de 2 lugares de estacionamento, com uma área indicada de 27,95 m², proporcionando uma importante comodidade para quem valoriza estacionamento privativo e espaço adicional.']),
            dict(id='destaque', eb='Em destaque', h2='O essencial deste T3', photos=['leca-5', 'leca-27', 'leca-30'],
                 chips=['T3 com suíte', 'Sala de 41,91 m²', '2 lugares de garagem', 'Orientação Norte/Sul', 'Soalho em afizélia',
                        'Recuperador de calor', 'Caixilharia com vidro duplo', 'Porta de segurança', 'Videoporteiro', 'Arrumos de 5,32 m²']),
        ],
        closing=dict(id='espaco', eb='Para quem valoriza espaço', h2='Um apartamento para quem valoriza espaço', photos=['leca-7'],
                     paras=['Mais do que um simples T3, este é um apartamento pensado para quem procura áreas generosas, conforto e uma verdadeira sensação de espaço.',
                            'A combinação entre a dimensão da habitação, a sala de quase 42 m², a suíte, os dois lugares de garagem e a localização em Leça da Palmeira faz desta uma solução particularmente interessante para famílias que não querem abdicar de espaço e qualidade de vida.',
                            'Venha conhecer e descubra o espaço que este T3 tem para oferecer.']),
        gallery=LECA_G, alt='T3 em Leça da Palmeira', gal_h2='Por dentro e por fora',
        loc_h2='Leça da Palmeira: qualidade de vida perto de tudo',
        loc_txt='A localização na Rua Francisco Sá Carneiro permite conjugar a tranquilidade de uma zona residencial com a proximidade a comércio, serviços, escolas, restauração e acessibilidades. O mar, as praias de Leça da Palmeira e a marginal estão por perto, com excelentes ligações a Matosinhos, Porto, Maia, aeroporto e principais vias rodoviárias.',
        maps='Rua Francisco Sá Carneiro, Leça da Palmeira', geo=(41.1937336, -8.7060774),
        legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21.',
        video='vU0bXm_uhGk', video_vertical=True, video_img='leca-40',
        video_h2='Leça da Palmeira, junto às Piscinas das Marés', tour=None,
    ),
    'casaraofoz': dict(
        ficha_url='https://century21.pt/ref/C0393-01661', prest='Simulação personalizada', bar_tel=True,
        ref='C0393-01661', curto='Moradia T4 Foz do Douro',
        title='Moradia T4 com vista de mar na Foz do Douro · Cordial Level',
        desc='Moradia T4 com vista de mar na Foz do Douro, para renovar. Rua Senhora da Luz, Porto. 875 000 €.',
        hero='foz-f52', hero_alt='Moradia T4 com vista de mar na Foz do Douro',
        loc='Rua Senhora da Luz · Foz do Douro · Porto', h1='Moradia T4 com vista de mar',
        sub='Uma casa para renovar na Foz tradicional, a poucos passos da marginal e do Passeio Alegre.',
        price='875 000 €',
        quote='Na Foz velha, as casas com vista de mar raramente mudam de mãos. Quando mudam, são para quem sabe ver o que podem vir a ser.',
        intro='Moradia T4 de 1990 com 165 m² úteis, pés-direitos altos, muita luz natural e vista de mar. Para renovar ao seu gosto — para habitação própria ou investimento — e dispensada de licença de utilização.',
        ficha_h2='Uma moradia para renovar, com vista de mar',
        facts=[('Área útil', '165 m²'), ('Área bruta', '169 m²'), ('Quartos', '4'), ('Casas de banho', '2'),
               ('Construção', '1990'), ('Certificado energético', 'E'), ('Estado', 'Para renovar'), ('Tipologia', 'Moradia T4')],
        features=['Vista de mar', 'Boa exposição solar e muita luz natural', 'Pés-direitos altos',
                  'Isenta de licença de utilização', 'Potencial de valorização após obras',
                  'Zona tradicional da Foz do Douro, junto à marginal'],
        rooms=None,
        gallery=FOZ_G, alt='Moradia T4 na Foz do Douro', gal_h2='A casa, a rua e o mar',
        loc_h2='Foz do Douro, entre o rio e o mar',
        loc_txt='Rua Senhora da Luz, no coração da Foz tradicional. Praias, marginal e Passeio Alegre a poucos minutos a pé, com comércio, restauração, escolas, banco e mercado na zona — tranquilidade residencial com acesso rápido ao centro do Porto.',
        maps='Rua Senhora da Luz, Foz do Douro, Porto', geo=(41.1512834, -8.6767872),
        legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21.',
        video='zno11IhgXtE', tour='https://realsee.ai/xGWWkzlx', tour_img='foz-f2', video_img='foz-f79',
    ),
    'bosquepicua': dict(
        ficha_url='https://century21.pt/ref/C0393-01555', prest='Simulação personalizada', bar_tel=True,
        ref='C0393-01555', curto='T2+1 Bosque da Pícua',
        title='T2+1 com terraço e box no Bosque da Pícua · Cordial Level',
        desc='T2+1 em construção no Bosque, Parque da Pícua, Águas Santas, com entrega prevista em 2028: 92,30 m², terraço de 26,65 m², box de 33 m² para 2 carros e certificado energético A.',
        hero=None, hero_alt='',
        loc='Bosque · Parque da Pícua · Águas Santas · Maia', h1='T2+1 no Bosque da Pícua',
        sub='Em construção, com entrega prevista em 2028. Terraço privativo de 26,65 m², box de 33 m² para dois carros e jardins à porta.',
        price='Preço sob consulta',
        quote='Viver dentro de um parque, a oito minutos do centro do Porto.',
        intro='Um T2+1 com áreas generosas e acabamentos de alta gama no Bosque, o empreendimento do Parque da Pícua, em Águas Santas, em construção e com entrega prevista em 2028. Suite com closet, um espaço extra para escritório, sala e cozinha em open space com 33,50 m² e um deck privativo de 26,65 m² para refeições ao ar livre. No piso -2, uma garagem em box com 33 m², com lugar para dois carros.',
        photos_intro=['bp-fachada', 'bp-lagos', 'bp-esquina'],
        ficha_h2='Um T2+1 pensado para viver dentro e fora',
        ficha_lead=['A zona social junta sala e cozinha num só espaço com 33,50 m², amplo e luminoso, com ligação ao terraço. A suite tem 19,65 m² e closet; o segundo quarto tem 11,60 m².',
                    'O espaço +1, com 5,20 m², serve de escritório para teletrabalho ou de quarto de apoio. Duas casas de banho completas.'],
        facts=[('Área útil', '92,30 m²'), ('Área bruta', '118,95 m²'), ('Terraço', '26,65 m²'), ('Quartos', '2 + escritório'),
               ('Casas de banho', '2'), ('Garagem', 'Box 33 m²'), ('Certificado energético', 'A'), ('Entrega prevista', '2028')],
        rooms_h3='Áreas por divisão',
        rooms=[('Sala e cozinha', '33,50 m²'), ('Suite com closet', '19,65 m²'), ('Quarto', '11,60 m²'), ('Espaço +1 (escritório)', '5,20 m²'),
               ('Terraço / deck privativo', '26,65 m²'), ('Garagem em box, piso -2 (2 lugares)', '33 m²')],
        feat_h3='Acabamentos e conforto',
        features=['Cozinha equipada Bosch: placa de indução, forno, micro-ondas, combinado e máquina de lavar loiça', 'Exaustor',
                  'Pré-instalação de ar condicionado', 'Bomba de calor de alta eficiência para águas sanitárias',
                  'Caixilharia em alumínio com corte térmico e vidros duplos', 'Pavimento melamínico de alta durabilidade',
                  'Aspiração central', 'Certificado energético A'],
        extras=[
            dict(id='garagem', eb='Estacionamento', h2='Uma box de 33 m² para dois carros', dark=True,
                 paras=['A fração inclui uma garagem em box fechada no piso -2, com uns invulgares 33 m²: espaço para dois carros e para arrumação.']),
            dict(id='empreendimento', eb='O empreendimento', h2='Bosque, no Parque da Pícua', photos=['bp-logradouro', 'bp-jardim'],
                 paras=['O Bosque é um projeto de construção anti-sísmica e sustentável, com 1,5 hectares dedicados a espaços verdes, jardins e lagos, e espaços comuns como ginásio, salas de lazer e coworking.',
                        'O edifício está em construção, com entrega prevista em 2028. As imagens nesta página são simulações do edifício concluído, criadas a partir de fotografias da obra.'],
                 chips=['Entrega prevista em 2028', 'Terraço de 26,65 m²', 'Box de 33 m² · 2 lugares', 'Suite com closet', 'Escritório', 'Certificado A', 'Cozinha Bosch', 'Aspiração central']),
        ],
        gallery=[('bp-fachada', 'Simulação: fachada principal com terraços ajardinados'), ('bp-lagos', 'Simulação: vista aérea com jardins e lagos'),
                 ('bp-esquina', 'Simulação: esquina do edifício e arruamento arborizado'), ('bp-logradouro', 'Simulação: logradouro com jardins privativos'),
                 ('bp-cobertura', 'Simulação: coberturas ajardinadas'), ('bp-jardim', 'Simulação: jardim com oliveiras e espelhos de água'),
                 ('bp-parque', 'Simulação: o edifício, os lagos e o relvado')],
        sim={'bp-fachada', 'bp-lagos', 'bp-esquina', 'bp-logradouro', 'bp-cobertura', 'bp-jardim', 'bp-parque'},
        alt='Bosque, Parque da Pícua', gal_h2='O Bosque, depois de concluído',
        gal_note='As imagens são simulações geradas digitalmente a partir de fotografias da obra e não são vinculativas.',
        loc_h2='Pícua, Águas Santas: sossego a minutos do Porto',
        loc_txt='Junto ao Jardim da Pícua e ao Parque Urbano dos Moutidos, com a A4, A3, A41, VCI e Circunvalação a poucos minutos. Hospital de São João e Polo Universitário a 6 minutos e centro do Porto a 8 minutos, segundo a ficha do imóvel.',
        maps='Pícua, Águas Santas, Maia', geo=(41.2037790756507, -8.56774606227663),
        legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21. Imagens do empreendimento: simulações, não vinculativas.',
        video=None, tour=None,
    ),

    'anteroquental': dict(
        ficha_url='https://century21.pt/ref/C0393-01689', prest='Simulação personalizada', bar_tel=True,
        ref='C0393-01689', curto='T2 Antero de Quental',
        title='T2 remodelado na Rua Antero de Quental, Porto · Cordial Level',
        desc='T2 com 77,30 m², totalmente remodelado e com cozinha equipada, na Rua Antero de Quental, no Porto. Pronto a habitar. 349 000 €.',
        hero='aq-lapa', hero_pos='78% 30%', hero_alt='A Igreja da Lapa e a Rua Antero de Quental, no Porto, vistas de drone',
        loc='Rua Antero de Quental · Porto', h1='T2 remodelado na Antero de Quental',
        sub='77,30 m², cozinha equipada e casa de banho nova, numa zona central e consolidada do Porto.',
        price='349 000 €',
        quote='Pronto a habitar, no coração do Porto.',
        intro='Apartamento T2 com 77,30 m², totalmente remodelado, na Rua Antero de Quental. Uma solução funcional e atual, pronta a habitar, adequada tanto para habitação própria como para investimento, perto de comércio, serviços, restauração e transportes públicos.',
        photos_intro=['aq-21', 'aq-1', 'aq-3'],
        ficha_h2='Remodelado, equipado e pronto a habitar',
        ficha_lead=['A sala junta zona de estar e de refeições, com muita luz natural e vista desafogada sobre o verde. A cozinha, remodelada e equipada, tem espaço para uma mesa de apoio.',
                    'Dois quartos amplos, uma casa de banho completamente renovada com base de duche e um corredor de distribuição que separa a zona social da zona privada.'],
        photos_ficha=['aq-14', 'aq-19'],
        facts=[('Área útil', '77,30 m²'), ('Área bruta', '78,43 m²'), ('Quartos', '2'), ('Casas de banho', '1'),
               ('Estado', 'Remodelado'), ('Cozinha', 'Equipada'), ('Certificado energético', 'D'), ('Tipologia', 'T2')],
        photos_rooms=['aq-4', 'aq-11', 'aq-6'],
        feat_h3='Equipamento e documentação',
        features=['Cozinha equipada com placa e exaustor', 'Frigorífico', 'Máquina de lavar loiça', 'Máquina de lavar roupa',
                  'Casa de banho renovada, com base de duche', 'Pavimento flutuante em todo o apartamento',
                  'Certificado energético D', 'Licença de utilização n.º 423/1983'],
        extras=[
            dict(id='lapa', eb='A rua', h2='Junto à Igreja da Lapa', photos=['aq-lapa', 'aq-rua'],
                 paras=['A Rua Antero de Quental parte do Largo da Lapa, ao lado da igreja barroca que é uma das imagens do Porto. Uma zona consolidada e central, com comércio, serviços e transportes à porta.']),
            dict(id='vista', eb='Luz e vista', h2='Janelas abertas sobre o verde', dark=True, photos=['aq-27', 'aq-28'],
                 paras=['As janelas da sala e dos quartos abrem para um interior de quarteirão arborizado: luz natural, sossego e uma vista desafogada, no centro da cidade.']),
            dict(id='destaque', eb='Em destaque', h2='O essencial deste T2', photos=['aq-24', 'aq-5', 'aq-18'],
                 chips=['T2 com 77,30 m²', 'Totalmente remodelado', 'Pronto a habitar', 'Cozinha equipada', 'Casa de banho nova',
                        'Zona central do Porto', 'Habitação ou investimento']),
        ],
        closing=dict(id='versatil', eb='Uma solução versátil', h2='Para viver ou para investir', photos=['aq-30'],
                     paras=['Pelas suas características, localização e estado de conservação, este T2 é uma opção interessante para quem procura casa no Porto ou para quem pretende investir no mercado imobiliário.',
                            'Marque a sua visita e venha conhecer este apartamento.']),
        gallery=[('aq-20', 'Sala'), ('aq-22', 'Sala'), ('aq-23', 'Sala'), ('aq-24', 'Sala com vista'), ('aq-21', 'Zona de refeições'),
                 ('aq-26', 'Zona de refeições'), ('aq-1', 'Cozinha equipada'), ('aq-14', 'Cozinha equipada'), ('aq-16', 'Cozinha'),
                 ('aq-17', 'Cozinha'), ('aq-19', 'Cozinha com zona de refeições'), ('aq-18', 'Zona de lavandaria'),
                 ('aq-11', 'Casa de banho renovada'), ('aq-12', 'Casa de banho renovada'), ('aq-3', 'Quarto'), ('aq-4', 'Quarto'),
                 ('aq-5', 'Quarto'), ('aq-6', 'Quarto'), ('aq-8', 'Quarto'), ('aq-9', 'Quarto'), ('aq-13', 'Entrada'), ('aq-15', 'Corredor'),
                 ('aq-27', 'Vista da janela'), ('aq-28', 'Vista da janela'), ('aq-30', 'O edifício'), ('aq-31', 'A rua e o edifício'),
                 ('aq-lapa', 'A Igreja da Lapa e a Rua Antero de Quental, vistas de drone'), ('aq-rua', 'A Rua Antero de Quental, vista de drone')],
        alt='T2 na Rua Antero de Quental, Porto', gal_h2='Por dentro e por fora',
        loc_h2='Antero de Quental: centralidade e mobilidade',
        loc_txt='Situado na Rua Antero de Quental, numa zona consolidada da cidade do Porto, o apartamento beneficia da proximidade a comércio, serviços, restauração, transportes públicos e equipamentos do dia a dia, com acesso rápido a diferentes zonas da cidade.',
        maps='Rua Antero de Quental, Porto', geo=(41.1602049, -8.6116069),
        legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21.',
        video=None, tour='https://realsee.ai/bbEEVDWB', tour_img='aq-22',
    ),
    'cedofeita': dict(
        ficha_url='https://century21.pt/ref/C0393-01583', prest='Simulação personalizada', bar_tel=True,
        ref='C0393-01583', curto='T1 duplex Cedofeita',
        title='T1 duplex quase novo em Cedofeita, Porto · Cordial Level',
        desc='T1 duplex de 2022 em Cedofeita, no centro do Porto, com garagem, elevador e ar condicionado. 59 m² úteis. 289 000 €.',
        hero='cf-drone-patio', hero_alt='O condomínio em Cedofeita visto de drone: fachada amarela, casas e pátio interior ajardinado',
        loc='Cedofeita · Porto', h1='T1 duplex em Cedofeita',
        sub='Num condomínio de 2022 com pátio ajardinado, garagem e elevador, no centro do Porto.',
        price='289 000 €',
        quote='O charme do Porto antigo, com o conforto de uma casa nova.',
        intro='Apartamento T1 duplex com 59 m² úteis, praticamente novo, num condomínio de 2022 em Cedofeita, com pátio interior ajardinado. Sala com escada para o piso superior, quarto, casa de banho moderna, cozinha equipada, garagem e elevador. Para viver no centro ou para investir.',
        photos_intro=['cf-sala', 'cf-cozinha', 'cf-quarto'],
        ficha_h2='Duplex, quase novo e pronto a habitar',
        ficha_lead=['Distribuído por dois pisos, com a zona social separada do quarto. Paredes pintadas, pavimento em madeira e muita luz natural.',
                    'Cozinha equipada com eletrodomésticos de qualidade, casa de banho moderna e ar condicionado. Elevador e lugar de garagem no edifício.'],
        photos_ficha=['cf-sala', 'cf-cozinha'],
        facts=[('Área útil', '59 m²'), ('Área bruta', '60 m²'), ('Tipologia', 'T1 duplex'), ('Casas de banho', '1'),
               ('Ano', '2022'), ('Estado', 'Quase novo'), ('Garagem', 'Sim'), ('Certificado energético', 'C')],
        photos_rooms=['cf-quarto', 'cf-patio', 'cf-garagem'],
        feat_h3='Equipamento e documentação',
        features=['Cozinha equipada', 'Ar condicionado', 'Pavimento em madeira', 'Elevador', 'Garagem no edifício',
                  'Construção de 2022', 'Certificado energético C', 'Licença de utilização NUD/549132/2022/CMP'],
        extras=[
            dict(id='condominio', eb='O condomínio', h2='Um pátio ajardinado no centro do Porto', photos=['cf-drone-casas', 'cf-patio', 'cf-condominio'],
                 paras=['Atrás da fachada de azulejo amarelo, um condomínio de 2022 com casas em torno de um pátio interior ajardinado, calçada e escadaria. Sossego e privacidade a poucos minutos da Baixa.']),
            dict(id='edificio', eb='O edifício', h2='Fachada clássica, interior novo', photos=['cf-fachada', 'cf-drone-rua'],
                 paras=['O edifício da frente, de azulejo amarelo e cantaria, foi recuperado com um piso recuado em zinco. A traça tradicional do Porto por fora, construção nova por dentro.']),
            dict(id='garagem', eb='Garagem', h2='Estacionamento no próprio edifício', dark=True, photos=['cf-garagem', 'cf-elevadores'],
                 paras=['Garagem coberta no edifício, com elevadores. No centro do Porto, onde estacionar é difícil, é uma vantagem rara.']),
            dict(id='destaque', eb='Em destaque', h2='O essencial deste T1', photos=['cf-porta', 'cf-escadas', 'cf-telhados'],
                 chips=['T1 duplex', '59 m² úteis', 'Construção de 2022', 'Pátio ajardinado', 'Garagem', 'Elevador', 'Ar condicionado', 'Centro do Porto', 'Habitação ou investimento']),
        ],
        closing=dict(id='versatil', eb='Uma solução versátil', h2='Para viver ou para investir', photos=['cf-drone-cidade'],
                     paras=['Pelo estado, pela localização e pela garagem, este T1 duplex é uma boa opção para quem quer viver no centro do Porto ou investir em arrendamento.',
                            'Marque a sua visita e venha conhecer este apartamento.']),
        gallery=[('cf-sala', 'Sala com escada para o piso superior'), ('cf-cozinha', 'Cozinha equipada'), ('cf-quarto', 'Quarto'),
                 ('cf-drone-patio', 'O condomínio visto de drone'), ('cf-drone-casas', 'Casas e pátio interior'), ('cf-patio', 'Pátio ajardinado'),
                 ('cf-escadas', 'Escadaria do pátio'), ('cf-condominio', 'O condomínio'), ('cf-porta', 'Entrada'), ('cf-entrada', 'Entrada'),
                 ('cf-telhados', 'Casas do condomínio'), ('cf-fachada', 'Fachada do edifício'), ('cf-frente', 'O edifício visto da rua'),
                 ('cf-drone-rua', 'A rua vista de drone'), ('cf-avenida', 'A rua'), ('cf-drone-cidade', 'Cedofeita vista de drone'),
                 ('cf-garagem', 'Garagem'), ('cf-elevadores', 'Elevadores de acesso à garagem')],
        alt='T1 duplex em Cedofeita, Porto', gal_h2='Por dentro e por fora',
        gal_note='Imagens do interior retiradas do vídeo da Usina Vídeos; fotografias aéreas CENTURY 21 Arquitectos.',
        loc_h2='Cedofeita: o centro do Porto à porta',
        loc_txt='Em Cedofeita, uma das zonas mais procuradas do Porto, com bancos, farmácias, restaurantes, comércio e espaços verdes por perto, e a Baixa a poucos minutos.',
        maps='Cedofeita, Porto', geo=(41.1532354, -8.6211018),
        legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21.',
        video='07GUVT6ILno', video_img='cf-sala', tour=None,
    ),
    'moncao': dict(
        bar_tel=True,
        ref='C0393-01441 · C0393-01442', refs=['C0393-01441', 'C0393-01442'], curto='Terrenos em Monção',
        title='Dois terrenos junto ao Rio Minho, em Monção · Cordial Level',
        desc='Dois terrenos de cultura e vinha em São Bento (Bela), Monção, na Região Demarcada do Alvarinho, perto do Rio Minho e das Termas: 3600 m² por 75 000 € e 1350 m² por 35 000 €.',
        hero='mc-rio-muralhas', hero_alt='O Rio Minho e as muralhas de Monção, vistos de drone',
        loc='São Bento (Bela) · Monção · Alto Minho', h1='Dois terrenos junto ao Rio Minho',
        sub='3600 m² e 1350 m² de terreno de cultura e vinha, na terra do Alvarinho, a minutos do rio, das Termas e do centro histórico.',
        price='75 000 € · 35 000 €',
        quote='Onde o coração do Alvarinho encontra a serenidade do Rio Minho.',
        intro='Dois terrenos rústicos de cultura e vinha na freguesia de São Bento (Bela), em Monção, na Região Demarcada do Vinho Alvarinho. Solo fértil para vinha, sossego total e o Rio Minho, as Termas e o centro histórico a poucos minutos. Para um projeto de vida, uma exploração agrícola ou um investimento a estudar.',
        photos_intro=['mc-muralhas', 'mc-rio', 't1-igreja'],
        navs=[('terreno1', 'Terreno 3600 m²'), ('terreno2', 'Terreno 1350 m²'), ('projetos', 'Projetos'), ('video', 'Vídeo'), ('galeria', 'Fotografias')],
        lotes=[
            dict(id='terreno1', ref='C0393-01441', eb='Terreno 1 · Panasqueira, junto ao Recanto de São Bento',
                 h2='Terreno com 3600 m²', price='75 000 €', geo=(42.072910104535, -8.43833682762678),
                 paras=['Situado imediatamente ao lado do Recanto de São Bento, o terreno tem duas frentes, confrontando com caminhos a Norte e a Sul, o que garante boa acessibilidade e versatilidade para qualquer projeto.',
                        'Terreno rústico de cultura e vinha, com solo fértil e árvores de fruto. O Rio Minho fica a cerca de 2 minutos, as Termas de Monção a 2 km e o centro histórico a cerca de 5 minutos.'],
                 photos=[['t1-area'], ['t1-d4', 't1-d1'], ['t1-3', 't1-1', 't1-acesso']],
                 facts=[('Área do terreno', '3600 m²'), ('Preço por m²', '20,83 €'), ('Frentes', '2 · Norte e Sul'), ('Classificação', 'Rústico')],
                 chips=['Vinha · Região do Alvarinho', 'Árvores de fruto', 'Acesso por estrada', 'Duas frentes', 'Rio Minho a ~2 min', 'Termas a 2 km']),
            dict(id='terreno2', ref='C0393-01442', eb='Terreno 2 · Codeçais', dark=True,
                 h2='Terreno com 1350 m²', price='35 000 €', geo=(42.065256, -8.4206685),
                 paras=['No lugar de Codeçais, também em São Bento (Bela), um terreno rústico de cultura e vinha com 1350 m², boa exposição solar e vista sobre a vila.',
                        'O Rio Minho fica a cerca de 5 minutos, as Termas de Monção a cerca de 8 minutos e o centro histórico a cerca de 5 minutos.'],
                 photos=[['t2-area'], ['t2-d1', 't2-d2'], ['t2-d4', 't2-acesso', 't2-portao']],
                 facts=[('Área do terreno', '1350 m²'), ('Preço por m²', '25,93 €'), ('Exposição', 'Boa exposição solar'), ('Classificação', 'Rústico')],
                 chips=['Vinha · Região do Alvarinho', 'Árvores de fruto', 'Vista sobre a vila', 'Perto da igreja', 'Rio Minho a ~5 min']),
        ],
        extras=[
            dict(id='potencial', eb='O potencial', h2='Vinha, turismo ou um refúgio seu',
                 paras=['A região é conhecida pelo Alvarinho, pelas Termas e pelo turismo de natureza. Estes terrenos servem para vinha e cultura e podem ser o ponto de partida para um projeto turístico ou de habitação.',
                        'Importante: são terrenos classificados como rústicos. A possibilidade de construir — casa, alojamento local, glamping ou outro equipamento — depende do Plano Diretor Municipal de Monção e de licenciamento pela Câmara Municipal, não estando garantida. Antes de comprar com esse objetivo, recomendamos um pedido de informação prévia à Câmara.'],
                 photos=['mc-rio-muralhas', 't1-placa', 't2-d3']),
            dict(id='projetos', eb='Projetos possíveis', h2='O Terreno 1 hoje, e três ideias para o seu futuro', dark=True,
                 paras=['Primeiro, o terreno de 3600 m² como está hoje. Depois, três simulações: uma adega boutique para enoturismo, uma moradia térrea com piscina no meio da vinha e um pequeno núcleo de glamping em madeira.',
                        'Imagens ilustrativas, geradas digitalmente. Não são projetos aprovados: qualquer construção depende do PDM de Monção e de licenciamento pela Câmara Municipal.'],
                 photos=['mc-t1-hoje', 'mc-sim-adega', 'mc-sim-casa', 'mc-sim-glamping']),
            dict(id='projetos2', eb='Projetos possíveis · Terreno 2', h2='Uma casa em granito ou cabanas nos socalcos',
                 paras=['O terreno de 1350 m² hoje e três simulações: uma casa de campo minhota em granito com alpendre virado para a vista, uma pequena casa no socalco mais alto ou duas cabanas de madeira para turismo rural.',
                        'Imagens ilustrativas, geradas digitalmente. Não são projetos aprovados: qualquer construção depende do PDM de Monção e de licenciamento pela Câmara Municipal.'],
                 photos=['mc-t2-hoje', 'mc-sim-t2-granito', 'mc-sim-t2-casa', 'mc-sim-t2-cabanas']),
        ],
        facts=[], features=[],
        gallery=[('t1-area', 'Terreno 1: limites aproximados dos 3600 m²'),
                 ('t1-d4', 'Terreno 1 visto de drone'), ('t1-d1', 'Terreno 1 visto de drone'), ('t1-d2', 'Terreno 1 e o Recanto de São Bento'),
                 ('t1-d3', 'Terreno 1 e a serra'), ('t1-d5', 'Terreno 1 visto de drone'), ('t1-d6', 'Terreno 1 visto de drone'),
                 ('t1-d7', 'Terreno 1 visto de drone'), ('t1-1', 'Terreno 1'), ('t1-2', 'Terreno 1'), ('t1-3', 'Terreno 1: árvores'),
                 ('t1-4', 'Terreno 1: muro e caminho'), ('t1-5', 'Terreno 1: caminho de acesso'), ('t1-6', 'Terreno 1'),
                 ('t1-7', 'Terreno 1: frente para o caminho'), ('t1-acesso', 'Acesso pelo Recanto de São Bento'),
                 ('t1-placa', 'Recanto de São Bento'), ('t1-igreja', 'Igreja de São Bento'),
                 ('t2-area', 'Terreno 2: limites aproximados dos 1350 m²'),
                 ('t2-d1', 'Terreno 2 visto de drone'), ('t2-d2', 'Terreno 2 visto de drone'), ('t2-d3', 'Terreno 2 visto de drone'),
                 ('t2-d4', 'Terreno 2 e a paisagem'), ('t2-acesso', 'Terreno 2: acesso'), ('t2-placa', 'Terreno 2'), ('t2-portao', 'Terreno 2: entrada'),
                 ('mc-rio', 'O Rio Minho em Monção'), ('mc-rio-muralhas', 'O Rio Minho e as muralhas'), ('mc-muralhas', 'As muralhas e o centro de Monção'),
                 ('mc-sim-adega', 'Simulação em IA: adega boutique de enoturismo (Terreno 1)'), ('mc-sim-casa', 'Simulação: moradia com piscina no meio da vinha (Terreno 1)'), ('mc-sim-glamping', 'Simulação: núcleo de glamping em madeira (Terreno 1)'),
                 ('mc-sim-t2-granito', 'Simulação em IA: casa de campo em granito (Terreno 2)'), ('mc-sim-t2-casa', 'Simulação: casa no topo dos socalcos (Terreno 2)'), ('mc-sim-t2-cabanas', 'Simulação: duas cabanas de madeira nos socalcos (Terreno 2)')],
        sim={'mc-sim-adega', 'mc-sim-t2-granito', 'mc-sim-casa', 'mc-sim-glamping', 'mc-sim-t2-casa', 'mc-sim-t2-cabanas'}, sim_lbl={'mc-sim-adega': 'Simulação em IA', 'mc-sim-t2-granito': 'Simulação em IA'},
        alt='Terrenos em Monção', gal_h2='Os terrenos, o rio e a vila',
        gal_note='Os limites desenhados nas fotografias são aproximados e servem apenas de orientação.',
        loc_h2='São Bento (Bela), Monção',
        loc_txt='Os dois terrenos ficam na freguesia de São Bento (Bela), a poucos minutos do Rio Minho, das Termas de Monção e do centro histórico, com as suas muralhas, gastronomia, comércio e serviços. O mapa mostra o Terreno 1; a localização de cada terreno está na respetiva secção.',
        maps='São Bento, Bela, Monção', geo=(42.072910104535, -8.43833682762678),
        legal='Informação sujeita a confirmação; áreas e características segundo as fichas CENTURY 21. Terrenos rústicos: a edificabilidade depende do PDM de Monção e de licenciamento municipal.',
        video='yo7RN7u6JJY', video_img='t1-d4', video_h2='Monção: dois terrenos entre o Minho e a Galiza', tour=None,
    ),
    'perafita': dict(
        bar_tel=True,
        ref='C0393-01754', curto='T2 em Perafita', ficha_url='https://century21.pt/ref/C0393-01754', prest='Cerca de 716 €/mês*',
        title='T2 remodelado em Perafita, com garagem e arrumos · 258 000 € · Cordial Level',
        desc='T2 remodelado em Perafita, Matosinhos: 83 m² úteis, cozinha remodelada, lugar de garagem grande e arrumos, junto à A28. 258 000 €. Vídeo e visita virtual 3D.',
        hero='pfn-38b', hero_pos='60% 55%', hero_alt='Fachada do edifício do T2 em Perafita, em tijolo e betão, sob céu azul',
        loc='Perafita · Matosinhos · Ref. C0393-01754', h1='T2 remodelado em Perafita, com garagem e arrumos',
        sub='83 m² úteis, cozinha remodelada, lugar de garagem grande e arrumos, ao lado da A28.',
        price='258 000 €',
        quote='Uma excelente oportunidade, numa localização estratégica.',
        intro='Apartamento T2 remodelado em Perafita, no concelho de Matosinhos, ao lado da A28, com escolas e transportes públicos por perto. Tem 83 m² úteis, cozinha remodelada, pavimento flutuante, caixilharia com vidro duplo, um lugar de garagem grande e espaço de arrumos. Para habitação própria ou investimento, por 258 000 €. Conheça-o em vídeo com o consultor Francisco Medeiros e percorra-o na visita virtual 3D.',
        photos_intro=['pfn-01', 'pfn-05', 'pfn-14'],
        ficha_h2='Remodelado e pronto a habitar',
        ficha_lead=['83 m² úteis e 100,6 m² de área bruta, com dois quartos, uma casa de banho e uma sala com zona de estar e de refeições. A cozinha foi remodelada, o pavimento é flutuante e a caixilharia é dupla, com vidro duplo.',
                    'O edifício, de 2003, tem isolamento exterior em capoto (ETICS). O apartamento inclui um lugar de garagem grande e espaço de arrumos. Licença de utilização emitida pela Câmara Municipal de Matosinhos; certificado energético D.'],
        photos_ficha=['pfn-15', 'pfn-31', 'pfn-28'],
        facts=[('Preço', '258 000 €'), ('Tipologia', 'T2 · 1 WC'), ('Área útil', '83 m²'), ('Área bruta', '100,6 m²'), ('Ano', '2003'),
               ('Garagem', 'Lugar grande'), ('Arrumos', 'Sim'), ('Cert. energético', 'D'), ('Localização', 'Perafita, Matosinhos'), ('Ref.', 'C0393-01754')],
        photos_rooms=['pfn-41', 'pfn-44', 'pfn-19'],
        feat_h3='Destaques',
        features=['Remodelado, pronto a habitar', 'Cozinha remodelada', 'Pavimento flutuante', 'Caixilharia dupla com vidro duplo',
                  'Isolamento exterior em capoto (ETICS)', 'Lugar de garagem grande', 'Espaço de arrumos', 'Ao lado da A28', 'Escolas e transportes por perto', 'Visita virtual 3D'],
        extras=[
            dict(id='edificio', eb='O edifício', h2='Arquitetura em tijolo e betão, com muito verde', photos=['pfn-39', 'pfn-40', 'pfn-36'],
                 paras=['Um conjunto residencial com fachadas em tijolo e betão, varandas corridas e uma ampla zona relvada com árvores, em Perafita.']),
            dict(id='mobilidade', eb='Mobilidade', h2='A A28 e os transportes à porta', dark=True, photos=['pf-transportes', 'pf-rua'],
                 paras=['Ao lado da A28, com ligação rápida ao Porto, a Matosinhos, ao aeroporto e a Vila do Conde. Paragem de autocarro e escolas por perto.']),
            dict(id='destaque', eb='Em destaque', h2='O essencial deste T2', photos=['pfn-03', 'pfn-34', 'pfn-42'],
                 chips=['T2 · 83 m²', '258 000 €', 'Remodelado', 'Garagem grande', 'Arrumos', 'Ao lado da A28', 'Visita 3D']),
        ],
        closing=dict(id='versatil', eb='Uma oportunidade especial', h2='Para viver ou para investir', photos=['pfn-38b'],
                     paras=['Remodelado, com garagem e arrumos, ao lado da A28 e por 258 000 €: uma boa opção para quem procura casa em Matosinhos ou quer investir.',
                            'Marque a sua visita e venha conhecer este apartamento.']),
        gallery=[('pfn-01', 'Sala'), ('pfn-02', 'Sala'), ('pfn-03', 'Sala'), ('pfn-04', 'Sala'), ('pfn-05', 'Sala'), ('pfn-06', 'Sala'), ('pfn-07', 'Sala'), ('pfn-08', 'Hall de entrada'), ('pfn-09', 'Hall de entrada'), ('pfn-10', 'Hall de entrada'), ('pfn-11', 'Cozinha remodelada'), ('pfn-12', 'Cozinha remodelada'), ('pfn-13', 'Cozinha remodelada'), ('pfn-14', 'Cozinha remodelada'), ('pfn-15', 'Cozinha remodelada'), ('pfn-16', 'Cozinha remodelada'), ('pfn-17', 'Cozinha remodelada'), ('pfn-18', 'Zona de lavandaria'), ('pfn-19', 'Zona de lavandaria'), ('pfn-20', 'Zona de lavandaria'), ('pfn-21', 'Corredor'), ('pfn-22', 'Corredor'), ('pfn-23', 'Quarto'), ('pfn-24', 'Quarto'), ('pfn-25', 'Quarto'), ('pfn-26', 'Quarto'), ('pfn-27', 'Quarto'), ('pfn-28', 'Casa de banho'), ('pfn-29', 'Casa de banho'), ('pfn-30', 'Casa de banho'), ('pfn-31', 'Quarto'), ('pfn-32', 'Quarto'), ('pfn-33', 'Quarto'), ('pfn-34', 'Quarto'), ('pfn-35', 'Quarto'), ('pfn-36', 'Hall do prédio'), ('pfn-37', 'Hall do prédio'), ('pfn-38b', 'Fachada do edifício'), ('pfn-39', 'O edifício e a zona verde'), ('pfn-40', 'O edifício e a zona verde'), ('pfn-41', 'Garagem coletiva'), ('pfn-42', 'Garagem coletiva'), ('pfn-43', 'Garagem coletiva'), ('pfn-44', 'Arrumo'), ('pf-transportes', 'Paragem de autocarro em frente'), ('pf-rua', 'A rua e o edifício')],
        alt='T2 em Perafita, Matosinhos', gal_h2='Por dentro e por fora',
        gal_note='Fotografias Usina Vídeos, tratadas digitalmente para cor e luz.',
        loc_h2='Perafita: a A28 à porta',
        loc_txt='Em Perafita, no concelho de Matosinhos, ao lado da A28, com escolas, transportes públicos e comércio por perto, e ligação rápida ao Porto, a Matosinhos e ao aeroporto.',
        maps='Perafita, Matosinhos', geo=(41.2299, -8.6937),
        legal='Informação sujeita a confirmação. *Prestação indicativa do simulador CENTURY 21, sujeita a aprovação bancária. Certificado energético D. Licença de utilização n.º 446, CM Matosinhos.',
        video='shp7XDfpkHM', video_img='pfn-01', video_vertical=True, video_h2='O Francisco Medeiros apresenta o T2', tour='https://realsee.ai/JVLLgJmB', tour_img='pfn-03',
    ),
    'foco': dict(
        bar_tel=True,
        ref='C0393-01634', curto='T3 mobilado no Foco', ficha_url='https://century21.pt/ref/C0393-01634', prest='2 rendas + 1 caução + fiador', rent=True,
        title='T3 mobilado para arrendar no Foco, Porto · 1 400 €/mês · Cordial Level',
        desc='T3 mobilado para arrendamento na Rua Professor Damião Peres, zona do Foco e do Bessa, no Porto: 120 m² úteis, 2 casas de banho remodeladas, cozinha equipada, lugar de garagem, prédio com 3 elevadores. 1 400 €/mês, a 450 m da Avenida da Boavista.',
        hero='fc-00', hero_pos='50% 60%', hero_alt='Sala mobilada e luminosa do T3 para arrendar no Foco, Porto',
        loc='Foco · Ramalde · Porto · Ref. C0393-01634', h1='T3 mobilado para arrendar no Foco, a 450 m da Boavista',
        sub='120 m² úteis, mobilado e equipado, com lugar de garagem e vista sobre a cidade. É trazer as malas.',
        price='1 400 €/mês',
        quote='Uma casa pronta a viver, num dos pontos mais bem servidos do Porto.',
        intro='T3 remodelado e mobilado para arrendamento na Rua Professor Damião Peres, na zona do Foco e do Bessa, em Ramalde. Tem 120 m² úteis, sala com vista sobre a cidade, cozinha equipada com lavandaria, três quartos mobilados e duas casas de banho completas e remodeladas. O prédio tem três elevadores e o apartamento tem lugar de garagem. Fica a cerca de 450 m da Avenida da Boavista e a cerca de 1 km do metro.',
        photos_intro=['fc-02', 'fc-04', 'fc-08'],
        ficha_h2='Remodelado, mobilado e equipado',
        ficha_lead=['120 m² úteis e 149 m² de área bruta: sala, cozinha com zona de refeições e lavandaria, três quartos e duas casas de banho, com um corredor de muita arrumação.',
                    'A cozinha, a sala e todos os quartos estão mobilados; dois quartos têm camas e colchões novos. Vidros duplos em todas as janelas, pavimento flutuante e as duas casas de banho remodeladas.'],
        photos_ficha=['fc-05', 'fc-13', 'fc-09'],
        facts=[('Renda', '1 400 €/mês'), ('Tipologia', 'T3 · 2 WC'), ('Área útil', '120 m²'), ('Área bruta', '149 m²'), ('Estado', 'Remodelado e mobilado'),
               ('Garagem', '1 lugar'), ('Prédio', '3 elevadores'), ('Ano', '1980'), ('Ref.', 'C0393-01634')],
        rooms_h3='Condições de arrendamento',
        rooms=[('Renda mensal', '1 400 €'), ('À entrada', '2 rendas + caução'), ('Garantia', 'fiador'), ('Rendimentos', 'comprovativo'), ('Contrato', 'longa duração')],
        photos_rooms=['fc-06', 'fc-07', 'fc-14'],
        feat_h3='Destaques',
        features=['Mobilado: sala, cozinha e os três quartos', 'Dois quartos com camas e colchões novos', 'Cozinha equipada: frigorífico, placa, forno, exaustor, máquina de lavar loiça e micro-ondas',
                  'Lavandaria com máquina de lavar roupa e termoacumulador', 'Duas casas de banho completas e remodeladas', 'Vidros duplos em todas as janelas',
                  'Lugar de garagem', 'Prédio com 3 elevadores', 'Vista sobre a cidade', 'A cerca de 450 m da Avenida da Boavista e 1 km do metro'],
        extras=[
            dict(id='sala', eb='A casa', h2='Sala com luz natural e vista sobre a cidade', photos=['fc-01', 'fc-03', 'fc-15'],
                 paras=['Sala mobilada com sofá, poltrona e mesa de refeições para quatro, pavimento flutuante e porta de correr para o corredor. Da janela vê-se a cidade e a zona da Boavista.']),
            dict(id='quartos', eb='Três quartos', h2='Três quartos mobilados, dois com camas novas', photos=['fc-10', 'fc-11', 'fc-12'],
                 paras=['Todos os quartos têm cama, mesas de cabeceira e cortinados, e janelas com vidro duplo e estores. No corredor, roupeiros embutidos dão arrumação para toda a casa.']),
            dict(id='destaque', eb='Em destaque', h2='O essencial deste T3', photos=['fc-04', 'fc-13', 'fc-16'],
                 chips=['T3 · 120 m²', '1 400 €/mês', 'Mobilado e equipado', '2 WC remodeladas', 'Lugar de garagem', '3 elevadores', 'Boavista a 450 m']),
        ],
        closing=dict(id='versatil', eb='Pronto a viver', h2='Mude-se já para o Foco', photos=['fc-02'],
                     paras=['Um T3 mobilado, equipado e com garagem, a poucos minutos da Boavista. Ideal para famílias ou profissionais que procuram contrato de longa duração.',
                            'Fale com o Casemiro Ramos ou com o Francisco Medeiros para conhecer as condições e marcar a visita.']),
        gallery=[('fc-01', 'Sala'), ('fc-02', 'Sala'), ('fc-03', 'Sala e porta de correr'), ('fc-04', 'Cozinha'), ('fc-05', 'Cozinha equipada'), ('fc-06', 'Cozinha'),
                 ('fc-07', 'Lavandaria'), ('fc-08', 'Quarto com cama nova'), ('fc-09', 'Quarto com cama nova'), ('fc-10', 'Quarto com cama nova'), ('fc-11', 'Quarto'), ('fc-12', 'Quarto'),
                 ('fc-13', 'Casa de banho'), ('fc-14', 'Casa de banho'), ('fc-15', 'Vista da janela'), ('fc-16', 'Planta')],
        alt='T3 mobilado para arrendar no Foco, Porto', gal_h2='Por dentro',
        gal_note='Fotografias do anúncio CENTURY 21. O mobiliário pode variar.',
        loc_h2='Foco e Bessa: perto de tudo',
        loc_txt='Na Rua Professor Damião Peres, em Ramalde, junto ao Estádio do Bessa: a cerca de 450 m da Avenida da Boavista e a cerca de 1 km da estação de metro de Francos. Supermercado, farmácia, padaria e autocarros nas imediações; Shopping Cidade do Porto, Casa da Música e Rotunda da Boavista a poucos minutos; acesso rápido à VCI e daí à A28, A3 e A4.',
        maps='Rua Professor Damião Peres, Porto', geo=(41.1625, -8.6420),
        legal='Informação sujeita a confirmação; dados segundo a ficha CENTURY 21. Arrendamento: 2 rendas adiantadas + 1 mês de caução, fiador e comprovativo de rendimentos; preferência por contratos de longa duração. Licença de utilização 51/80 CMP. Certificado energético a confirmar.',
        video=None, tour=None,
    ),
    'joaoxxi': dict(
        bar_tel=True,
        ref='C0393-01727', curto='T3 na Av. João XXI', ficha_url='https://century21.pt/ref/C0393-01727', prest='Simulação personalizada',
        title='T3 em nua-propriedade na Av. João XXI, Areeiro, Lisboa · 540 000 € · Cordial Level',
        desc='T3 com terraço privado de cerca de 80 m² na Av. João XXI, Areeiro, Lisboa, vendido em nua-propriedade com usufruto reservado por 10 anos: 540 000 € (valor pleno 750 000 €). 110 m² úteis, 6.º andar com 2 elevadores, metro a 150 m.',
        hero='jx-07', hero_pos='50% 55%', hero_alt='Sala de estar ampla e luminosa do T3 na Av. João XXI, em Lisboa',
        loc='Areeiro · Lisboa · Ref. C0393-01727', h1='T3 com terraço na Av. João XXI, para investir',
        sub='Nua-propriedade com usufruto reservado por 10 anos: 540 000 € por um imóvel com valor pleno de 750 000 €.',
        price='540 000 €',
        quote='Uma oportunidade de investimento numa das zonas mais centrais e valorizadas de Lisboa.',
        intro='T3 no 6.º andar de um prédio nobre com dois elevadores, na Av. João XXI, no Areeiro, com terraço privado de cerca de 80 m². É vendido em nua-propriedade: a atual proprietária mantém o usufruto durante 10 anos e, por isso, o comprador paga 540 000 € por um imóvel com valor pleno de 750 000 €. Ao fim desse prazo, passa a ter a propriedade plena. Uma solução para investidores de médio e longo prazo.',
        photos_intro=['jx-08', 'jx-15', 'jx-41'],
        ficha_h2='Renovado e em excelente estado',
        ficha_lead=['110 m² úteis e 120 m² de área bruta: sala ampla, cozinha moderna com copa, despensa grande, lavandaria, três quartos (um em suite e outro hoje usado como sala de jantar) e duas casas de banho. A isto soma-se um terraço privado de cerca de 80 m².',
                    'Foi renovado há poucos anos: janelas oscilobatentes em PVC com vidro duplo em todas as divisões, casas de banho, cozinha e copa renovadas, instalação elétrica atualizada e ar condicionado em duas divisões. Prédio de 2001, certificado energético C.'],
        photos_ficha=['jx-17', 'jx-32', 'jx-26'],
        facts=[('Preço', '540 000 €'), ('Valor pleno', '750 000 €'), ('Usufruto reservado', '10 anos'), ('Tipologia', 'T3 · 2 WC'), ('Área útil', '110 m²'), ('Área bruta', '120 m²'),
               ('Terraço', 'cerca de 80 m²'), ('Andar', '6.º, com 2 elevadores'), ('Ano', '2001'), ('Cert. energético', 'C'), ('Ref.', 'C0393-01727')],
        rooms_h3='Como funciona a compra',
        rooms=[('Valor pleno', '750 000 €'), ('Desconto do usufruto (10 anos)', '−210 000 €'), ('Preço a pagar', '540 000 €'),
               ('Quem usa a casa', 'usufrutuária, 10 anos'), ('Depois de 10 anos', 'propriedade plena')],
        photos_rooms=['jx-19', 'jx-21', 'jx-45'],
        feat_h3='Destaques',
        features=['Nua-propriedade: 540 000 € por um imóvel de 750 000 €', 'Usufruto reservado por 10 anos, com prazo fixo', 'Terraço privado de cerca de 80 m²', '6.º andar, prédio nobre com 2 elevadores',
                  'Renovado: janelas PVC com vidro duplo, cozinha, casas de banho e eletricidade', 'Ar condicionado em duas divisões', 'Suite, despensa grande e lavandaria',
                  'Metro a cerca de 150 m e interface do Areeiro', 'Estacionamento exclusivo para residentes nas imediações'],
        extras=[
            dict(id='usufruto', eb='Para investidores', h2='O que é comprar em nua-propriedade', dark=True, photos=['jx-38', 'jx-41', 'jx-40'],
                 paras=['Na nua-propriedade compra-se o imóvel, mas não o direito de o usar durante um prazo. Aqui, a atual proprietária reserva o usufruto por 10 anos: continua a viver no apartamento e o comprador paga menos 210 000 € do que o valor pleno.',
                        'Ao fim dos 10 anos o usufruto termina e o comprador fica com a propriedade plena. É uma solução pensada para quem investe a médio e longo prazo, com a escritura, os impostos e as condições a confirmar com o consultor e com um advogado.']),
            dict(id='sala', eb='A casa', h2='Sala ampla, luz natural e acabamentos clássicos', photos=['jx-09', 'jx-11', 'jx-04'],
                 paras=['Uma sala de estar ampla, com estantes à medida, e uma sala de jantar que pode voltar a ser o terceiro quarto. Pavimento em madeira e janelas largas em todas as divisões.']),
            dict(id='terraco', eb='No 6.º andar', h2='Um terraço privado de cerca de 80 m²', photos=['jx-37', 'jx-39', 'jx-42'],
                 paras=['O grande trunfo da casa: um terraço privado com vista sobre o Areeiro e a cidade, raro nesta zona de Lisboa.']),
            dict(id='destaque', eb='Em destaque', h2='O essencial deste T3', photos=['jx-23', 'jx-33', 'jx-49'],
                 chips=['T3 · 110 m²', '540 000 €', 'Valor pleno 750 000 €', 'Usufruto 10 anos', 'Terraço ~80 m²', '6.º andar · 2 elevadores', 'Metro a 150 m']),
        ],
        closing=dict(id='versatil', eb='Uma oportunidade de investimento', h2='Comprar hoje com desconto, ter a casa daqui a 10 anos', photos=['jx-41'],
                     paras=['Um T3 renovado com terraço, numa das zonas mais centrais de Lisboa, por 540 000 € em vez de 750 000 €.',
                            'Fale com o Casemiro Ramos ou com o Francisco Medeiros para conhecer as condições e marcar a visita.']),
        gallery=[('jx-01', 'Hall de entrada'), ('jx-02', 'Hall de entrada'), ('jx-03', 'Hall e corredor'), ('jx-04', 'Hall'), ('jx-05', 'Hall'), ('jx-06', 'Hall'), ('jx-07', 'Sala de estar'), ('jx-08', 'Sala de estar'), ('jx-09', 'Sala de estar'), ('jx-10', 'Corredor'), ('jx-11', 'Sala de jantar (3.º quarto)'), ('jx-12', 'Sala de jantar (3.º quarto)'), ('jx-13', 'Sala de jantar (3.º quarto)'), ('jx-14', 'Sala de jantar (3.º quarto)'), ('jx-15', 'Cozinha'), ('jx-16', 'Cozinha'), ('jx-17', 'Cozinha'), ('jx-18', 'Despensa'), ('jx-19', 'Despensa'), ('jx-20', 'Cozinha e copa'), ('jx-21', 'Lavandaria'), ('jx-22', 'Lavandaria'), ('jx-23', 'Cozinha'), ('jx-24', 'Casa de banho'), ('jx-25', 'Casa de banho'), ('jx-26', 'Casa de banho'), ('jx-27', 'Casa de banho'), ('jx-28', 'Quarto'), ('jx-29', 'Quarto'), ('jx-30', 'Quarto'), ('jx-31', 'Quarto, roupeiros'), ('jx-32', 'Quarto suite'), ('jx-33', 'Quarto suite'), ('jx-34', 'Quarto suite'), ('jx-35', 'Casa de banho da suite'), ('jx-36', 'Casa de banho da suite'), ('jx-37', 'Terraço privado'), ('jx-38', 'Terraço com vista sobre Lisboa'), ('jx-39', 'Terraço privado'), ('jx-40', 'Terraço com vista sobre Lisboa'), ('jx-41', 'Vista do terraço'), ('jx-42', 'Terraço privado'), ('jx-43', 'Terraço privado'), ('jx-44', 'A rua'), ('jx-45', 'Estacionamento para residentes'), ('jx-46', 'Estacionamento para residentes'), ('jx-47', 'O prédio'), ('jx-48', 'Entrada do prédio'), ('jx-49', 'O prédio na Av. João XXI')],
        alt='T3 na Av. João XXI, Areeiro, Lisboa', gal_h2='Por dentro e o terraço',
        gal_note='Fotografias tratadas digitalmente para cor e luz. As imagens assinaladas «Editada com IA» foram retocadas com inteligência artificial (por exemplo, remoção de grades e de objetos); o imóvel pode apresentar diferenças.',
        sim=('jx-21', 'jx-22', 'jx-32', 'jx-33', 'jx-34', 'jx-35', 'jx-36', 'jx-37', 'jx-38', 'jx-39', 'jx-40', 'jx-42', 'jx-43'), sim_txt='Editada com IA',
        loc_h2='Areeiro: no centro de Lisboa',
        loc_txt='Na Av. João XXI, no Areeiro, a cerca de 150 m do metro e perto da interface multimodal do Areeiro, com acesso rápido ao centro histórico, às zonas de negócios e às principais saídas da cidade.',
        maps='Av. João XXI, Lisboa', geo=(38.7422, -9.1357),
        legal='Informação sujeita a confirmação; dados segundo a ficha CENTURY 21. Venda da nua-propriedade com usufruto reservado por 10 anos: o comprador não pode usar o imóvel durante esse prazo. Condições, impostos e escritura a confirmar com o consultor e com um advogado. Certificado energético C.',
        video='V6wMPrVGOZY', video_img='jx-41', video_h2='O T3 e o terraço em vídeo', tour=None,
    ),
    'senhoradahora': dict(
        ag=dict(nome='José Bacelar', curto='Bacelar', num='351917103516', tel='+351 917 103 516', mail='josembacelar@century21.pt',
                site='https://josembacelar.century21.pt', site_txt='josembacelar.century21.pt',
                role='Consultor imobiliário · CENTURY 21 Arquitectos III · AMI 23921',
                assin='José Bacelar · CENTURY 21 Arquitectos III · AMI 23921', ig='https://www.instagram.com/josembacelar/',
                brand='José <b>Bacelar</b>', base='josebacelar', sig='Quanto vale a tua casa? Fale comigo.'),
        out='interno/josebacelar-senhoradahora',  # privado com palavra-passe até o cliente aprovar e pagar
        ref='C0521-00237', curto='moradia T3+T2+T2 na Senhora da Hora', ficha_url='https://century21.pt/ref/C0521-00237', prest='Cerca de 1 402 €/mês*',
        title='Moradia T3+T2+T2 com 650 m² de terreno, Senhora da Hora · 505 000 € · José Bacelar',
        desc='Moradia com três casas independentes (T3 + T2 + T2) na Senhora da Hora, Matosinhos: 236 m² úteis, terreno de 650 m², garagem para 3 carros, árvores de fruto e horta. 505 000 €. Fotografias, drone e vídeo.',
        hero='bae-08', hero_pos='50% 55%', hero_alt='A fachada da moradia T3+T2+T2 na Senhora da Hora, com a escada de acesso ao T3 e o jardim',
        loc='Senhora da Hora · Matosinhos · Ref. C0521-00237', h1='Três casas, um só terreno, na Senhora da Hora',
        sub='Moradia com um T3 e dois T2 independentes, 650 m² de terreno, garagem para 3 carros e jardim com árvores de fruto.',
        price='505 000 €',
        quote='Viver perto da família, cada um na sua casa. Ou investir com três rendimentos.',
        intro='Moradia em propriedade horizontal com três frações independentes, cada uma com o seu artigo matricial: um T3 no piso superior e dois T2 no rés-do-chão. São 236 m² úteis num terreno de 650 m², com garagem para 3 carros, árvores de fruto e espaço para horta. Ideal para famílias que querem viver perto umas das outras, mantendo a privacidade, ou para quem procura um investimento com várias rendas.',
        photos_intro=['bae-08', 'bae-09', 'bex-10'],
        ficha_h2='Uma moradia, três casas independentes',
        ficha_lead=['No piso superior, um T3 com uma sala ampla e luminosa, duas casas de banho, cozinha, varanda e uma área exterior privada. No rés-do-chão, dois T2 independentes, um deles com lavandaria fechada.',
                    'Como cada fração tem o seu artigo matricial, pode viver numa e arrendar as outras, juntar a família sob o mesmo terreno ou vender cada casa em separado.'],
        photos_ficha=['bt3-03', 'bt2a-07', 'bt2b-04'],
        facts=[('Preço', '505 000 €'), ('Tipologia', 'T3 + T2 + T2'), ('Área útil', '236 m²'), ('Área bruta', '237 m²'), ('Terreno', '650 m²'),
               ('Quartos', '7'), ('Casas de banho', '4'), ('Garagem', '3 carros'), ('Ano', '1977'), ('Cert. energético', 'C')],
        rooms_h3='As três casas',
        rooms=[('T3 · piso superior · sala ampla, varanda e terraço', '3 quartos · 2 WC'), ('T2 · rés-do-chão · com lavandaria fechada', '2 quartos · 1 WC'),
               ('T2 · rés-do-chão · independente', '2 quartos · 1 WC'), ('Terreno com árvores de fruto e horta', '650 m²'), ('Garagem', '3 carros')],
        photos_rooms=['bt3-13', 'bt2a-01', 'bex-13'],
        feat_h3='Destaques',
        features=['Três frações independentes, cada uma com artigo matricial', 'T3 no piso superior com 2 casas de banho', 'Área exterior privada e varanda no T3',
                  'Dois T2 no rés-do-chão, um com lavandaria fechada', 'Terreno de 650 m² com árvores de fruto e horta', 'Garagem para 3 carros',
                  'Vista sobre a cidade', 'Metro Senhor de Matosinhos a cerca de 1 km', 'Para viver em família ou investir'],
        extras=[
            dict(id='drone', eb='Vista de cima', h2='A moradia e os 650 m² de terreno, vistos de drone', dark=True, photos=['bae-03', 'bae-06', 'bae-10'],
                 paras=['De cima percebe-se a dimensão do conjunto: a casa ao centro do lote, o jardim com árvores de fruto, a horta, o pátio e o acesso à garagem, numa rua tranquila da Senhora da Hora.']),
            dict(id='fachada', eb='A fachada', h2='Uma casa com entrada própria para cada família', photos=['bex-05', 'bex-11', 'bex-16'],
                 paras=['A escada exterior leva diretamente ao T3, no piso superior, com varanda corrida e terraço. Os dois T2 do rés-do-chão têm entradas independentes pelo pátio.']),
            dict(id='t3', eb='Piso superior', h2='O T3: sala ampla, muita luz e duas casas de banho', photos=['bt3-02', 'bt3-09', 'bt3-25'],
                 paras=['A casa principal ocupa o piso superior: uma sala grande com janelas largas, cozinha com despensa, três quartos e duas casas de banho, com acesso à varanda e a uma área exterior privada.']),
            dict(id='t2', eb='Rés-do-chão', h2='Dois T2 independentes', dark=True, photos=['bt2a-06', 'bt2a-16', 'bt2b-07'],
                 paras=['Cada T2 tem entrada própria. Um está mobilado e tem lavandaria fechada; o outro está desocupado e pronto a ser renovado ao seu gosto.']),
            dict(id='exterior', eb='O terreno', h2='650 m² com jardim, árvores de fruto e horta', photos=['bae-04', 'bex-08', 'bex-15'],
                 paras=['À volta da casa, um terreno de 650 m² com árvores de fruto, espaço para horta e um pátio. A garagem leva três carros.']),
            dict(id='destaque', eb='Em destaque', h2='O essencial desta moradia', photos=['bae-09', 'bt3-19', 'bae-10'],
                 chips=['T3 + T2 + T2', '505 000 €', '650 m² de terreno', '3 artigos matriciais', 'Garagem para 3 carros', 'Árvores de fruto', 'Vista sobre a cidade', 'Habitação ou investimento']),
        ],
        closing=dict(id='versatil', eb='Uma oportunidade rara', h2='Para viver em família ou para investir', photos=['bae-07'],
                     paras=['Três casas independentes num só terreno, na Senhora da Hora, perto do metro, do NorteShopping e do Hospital Pedro Hispano: para juntar a família ou para ter várias rendas.',
                            'Marque a sua visita com o José Bacelar e venha conhecer esta moradia.']),
        gallery=[('bae-01', 'A moradia e a rua vistas de drone'), ('bae-02', 'O terreno visto de cima'), ('bae-03', 'O jardim e o logradouro vistos de cima'), ('bae-04', 'O jardim e a horta vistos de cima'), ('bae-05', 'A casa e o jardim vistos de drone'), ('bae-06', 'A casa e o pátio vistos de drone'), ('bae-07', 'A moradia vista de drone'), ('bae-08', 'A fachada e a escada vistas de drone'), ('bae-09', 'Vista sobre a cidade'), ('bae-10', 'Vista sobre a cidade'), ('bex-01', 'Garagem coberta'), ('bex-02', 'Entrada lateral'), ('bex-03', 'Pátio'), ('bex-04', 'A fachada e a escada de acesso ao T3'), ('bex-05', 'A fachada e a escada de acesso ao T3'), ('bex-06', 'O jardim'), ('bex-07', 'Vista da varanda sobre o jardim'), ('bex-08', 'O jardim com árvores de fruto'), ('bex-09', 'Árvore de fruto'), ('bex-10', 'A fachada e o jardim'), ('bex-11', 'A fachada'), ('bex-12', 'Garagem e pátio'), ('bex-13', 'Pátio e garagem'), ('bex-14', 'Portão e fachada'), ('bex-15', 'O jardim'), ('bex-16', 'A fachada lateral'), ('bex-17', 'O terreno'), ('bt3-01', 'T3 · entrada'), ('bt3-02', 'T3 · sala'), ('bt3-03', 'T3 · sala'), ('bt3-04', 'T3 · sala'), ('bt3-05', 'T3 · sala'), ('bt3-06', 'T3 · sala'), ('bt3-07', 'T3 · sala'), ('bt3-08', 'T3 · cozinha'), ('bt3-09', 'T3 · cozinha'), ('bt3-10', 'T3 · cozinha'), ('bt3-11', 'T3 · cozinha'), ('bt3-12', 'T3 · terraço'), ('bt3-13', 'T3 · terraço'), ('bt3-14', 'T3 · varanda'), ('bt3-15', 'T3 · casa de banho'), ('bt3-16', 'T3 · casa de banho'), ('bt3-17', 'T3 · casa de banho'), ('bt3-18', 'T3 · casa de banho'), ('bt3-19', 'T3 · quarto'), ('bt3-20', 'T3 · quarto'), ('bt3-21', 'T3 · quarto'), ('bt3-22', 'T3 · quarto'), ('bt3-23', 'T3 · quarto'), ('bt3-24', 'T3 · quarto'), ('bt3-25', 'T3 · quarto'), ('bt3-26', 'T3 · quarto'), ('bt3-27', 'T3 · varanda'), ('bt3-28', 'T3 · sala'), ('bt3-29', 'T3 · entrada'), ('bt2a-01', 'T2 · lavandaria fechada'), ('bt2a-02', 'T2 · lavandaria fechada'), ('bt2a-03', 'T2 · cozinha'), ('bt2a-04', 'T2 · cozinha'), ('bt2a-05', 'T2 · cozinha'), ('bt2a-06', 'T2 · sala'), ('bt2a-07', 'T2 · sala'), ('bt2a-08', 'T2 · sala'), ('bt2a-09', 'T2 · sala'), ('bt2a-10', 'T2 · sala'), ('bt2a-11', 'T2 · quarto'), ('bt2a-12', 'T2 · quarto'), ('bt2a-13', 'T2 · casa de banho'), ('bt2a-14', 'T2 · quarto'), ('bt2a-15', 'T2 · quarto'), ('bt2a-16', 'T2 · quarto'), ('bt2a-17', 'T2 · quarto'), ('bt2b-01', 'T2 desocupado · sala'), ('bt2b-02', 'T2 desocupado · quarto'), ('bt2b-03', 'T2 desocupado · quarto'), ('bt2b-04', 'T2 desocupado · cozinha'), ('bt2b-05', 'T2 desocupado · casa de banho'), ('bt2b-06', 'T2 desocupado · cozinha'), ('bt2b-07', 'T2 desocupado · cozinha'), ('bt2b-08', 'T2 desocupado · cozinha'), ('bt2b-09', 'T2 desocupado · sala e cozinha'), ('bt2b-10', 'T2 desocupado · sala')],
        alt='Moradia T3+T2+T2 na Senhora da Hora, Matosinhos', gal_h2='As três casas, o terreno e a envolvente',
        gal_note='Fotografias e drone Usina Vídeos, tratadas digitalmente para cor e luz. As imagens assinaladas «Editada com IA» foram retocadas com inteligência artificial (céu e remoção de objetos); o imóvel pode apresentar diferenças.',
        sim=('bae-01', 'bae-02', 'bae-03', 'bae-04', 'bae-05', 'bae-06', 'bex-02', 'bex-04', 'bex-12', 'bex-14', 'bt3-01', 'bt3-04', 'bt3-05', 'bt3-06', 'bt3-07', 'bt3-08', 'bt3-20', 'bt2a-08', 'bt2a-11', 'bt2a-12', 'bt2a-14', 'bt2a-15', 'bt2a-17', 'bt2b-01', 'bt2b-02', 'bt2b-03', 'bt2b-04', 'bt2b-05', 'bt2b-06', 'bt2b-07', 'bt2b-08', 'bt2b-09', 'bt2b-10'), sim_txt='Editada com IA',
        loc_h2='Senhora da Hora: tudo perto, sem sair de Matosinhos',
        loc_txt='Farmácia a cerca de 700 m, escola primária a 800 m, metro Senhor de Matosinhos a 1 km, supermercados a 1,5 km, Hospital Pedro Hispano a 1,8 km, praia de Matosinhos, NorteShopping e Parque da Cidade a cerca de 2,5 km, aeroporto a 8 km e centro do Porto a 9 km, segundo a ficha do imóvel.',
        maps='Senhora da Hora, Matosinhos', geo=(41.1907781, -8.6749612),
        legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21. *Prestação indicativa do simulador CENTURY 21, sujeita a aprovação bancária. Certificado energético C.',
        video='3se-8yLE3XU', video_img='bae-07', video_h2='A moradia em vídeo, com imagens de drone', tour=None,
    ),
    't2senhoradahora': dict(
        ref='C0393-01762', curto='T2 na Senhora da Hora', ficha_url='https://century21.pt/comprar/C0393-01762', prest='Simulação personalizada',
        title='T2 com garagem box na Senhora da Hora, junto ao metro Sete Bicas · 237 000 € · Cordial Level',
        desc='T2 no 3.º andar na Senhora da Hora, Matosinhos: 85 m², sala com fogão de sala, cozinha, marquise, despensa e garagem box fechada. Junto ao metro Sete Bicas e ao NorteShopping. 237 000 €. Fotografias e visita virtual 3D.',
        hero='sh-hero', hero_pos='50% 40%', hero_alt='Sala ampla com fogão de sala e pavimento em madeira do T2 na Senhora da Hora',
        loc='Senhora da Hora · Matosinhos · Ref. C0393-01762', h1='T2 com garagem box, junto ao metro Sete Bicas',
        sub='85 m² num 3.º andar, sala com fogão de sala, marquise, despensa e garagem box fechada, a poucos minutos do NorteShopping.',
        price='237 000 €',
        quote='Metro, comércio e serviços à porta, numa zona residencial com jardins.',
        intro='Apartamento T2 no 3.º andar, na Senhora da Hora, em Matosinhos, com 85 m². Tem dois quartos, uma sala com fogão de sala, cozinha funcional, marquise, casa de banho completa, despensa e uma garagem box fechada. O prédio tem excelente qualidade de construção e fica junto ao metro Sete Bicas e ao NorteShopping, com comércio e serviços por perto. Para habitação própria ou investimento, por 237 000 €.',
        photos_intro=['sh-04', 'sh-13', 'sh-25'],
        ficha_h2='Dois quartos, fogão de sala e garagem box',
        ficha_lead=['82,85 m² úteis num 3.º andar: sala de cerca de 22 m² com fogão de sala, cozinha com marquise, dois quartos (cerca de 11,3 m² e 9,3 m²), casa de banho completa e despensa. Pavimento em madeira na sala, no corredor e nos quartos.',
                    'A garagem é uma box fechada de cerca de 22 m², no próprio edifício. Prédio de 1991, com zonas verdes no condomínio. Certificado energético D.'],
        photos_ficha=['sh-03', 'sh-14', 'sh-19'],
        facts=[('Preço', '237 000 €'), ('Tipologia', 'T2 · 1 WC'), ('Área útil', '82,85 m²'), ('Área', '85 m²'), ('Andar', '3.º'),
               ('Garagem', 'Box fechada · 22 m²'), ('Despensa', 'Sim'), ('Ano', '1991'), ('Cert. energético', 'D'), ('Ref.', 'C0393-01762')],
        rooms_h3='Áreas aproximadas',
        rooms=[('Sala com fogão de sala', '~22 m²'), ('Quarto 1', '~11,3 m²'), ('Quarto 2, com roupeiro', '~9,3 m²'), ('Casa de banho completa', '~3,2 m²'), ('Garagem box fechada', '~22 m²')],
        photos_rooms=['sh-38', 'sh-29', 'sh-18'],
        feat_h3='Destaques',
        features=['Sala com fogão de sala', 'Cozinha funcional com marquise e zona de lavandaria', 'Dois quartos, um com roupeiro', 'Casa de banho completa',
                  'Despensa', 'Garagem box fechada', 'Excelente qualidade de construção', 'Zonas verdes no condomínio',
                  'Metro Sete Bicas e NorteShopping por perto', 'Visita virtual 3D'],
        extras=[
            dict(id='sala', eb='A casa', h2='Uma sala ampla, aquecida pelo fogão de sala', photos=['sh-01', 'sh-06', 'sh-07'],
                 paras=['Pavimento em madeira, janelas largas e um fogão de sala que aquece a casa nos meses frios. Espaço para a zona de estar e para a mesa de refeições.']),
            dict(id='zona', eb='O condomínio', h2='Jardins à volta e garagem no próprio edifício', dark=True, photos=['sh-31', 'sh-36', 'sh-34'],
                 paras=['Da janela vêem-se as zonas verdes do condomínio. As garagens box ficam no rés-do-chão do edifício, numa rua tranquila da Senhora da Hora.']),
            dict(id='decoracao', eb='Sugestão de decoração', h2='Imagine a casa já com o seu toque', photos=['hs-01', 'hs-02', 'hs-03'],
                 paras=['Sugestões de decoração em estilo escandinavo, criadas com inteligência artificial a partir das fotografias reais da casa, para ajudar a imaginar a casa já habitada.',
                        'Imagens geradas com IA. O mobiliário e a decoração acrescentados não estão incluídos na venda.']),
            dict(id='decoracao-quartos', eb='Sugestão de decoração', h2='Segundo quarto e casa de banho prontos a viver', photos=['hs-04', 'hs-05', 'hs-03'],
                 paras=['Mais sugestões geradas com IA: o segundo quarto como quarto de criança ou escritório, e a casa de banho com toalhas e pequenos detalhes. Mobiliário e decoração acrescentados não incluídos.']),
            dict(id='diferenciais', eb='Cordial Level', h2='Como apresentamos este imóvel',
                 paras=['Cada imóvel da Cordial Level tem fotografia profissional tratada, visita virtual 3D, vídeo e esta página própria, para ver a casa com calma antes de marcar a visita. E dois consultores que acompanham todo o processo, da primeira visita à escritura.'],
                 chips=['Fotografia profissional Usina Vídeos', 'Visita virtual 3D', 'Vídeo do imóvel', 'Página própria do imóvel', 'Dois consultores dedicados', 'Apoio no crédito habitação']),
            dict(id='destaque', eb='Em destaque', h2='O essencial deste T2', photos=['sh-05', 'sh-24', 'sh-32'],
                 chips=['T2 · 85 m²', '237 000 €', '3.º andar', 'Fogão de sala', 'Garagem box fechada', 'Despensa e marquise', 'Metro Sete Bicas', 'Visita 3D']),
        ],
        closing=dict(id='versatil', eb='Uma boa oportunidade', h2='Para viver ou para investir', photos=['sh-04'],
                     paras=['Um T2 com garagem box junto ao metro e ao NorteShopping, por 237 000 €: uma boa opção para habitação própria ou para investimento.',
                            'Fale com o Casemiro Ramos ou com o Francisco Medeiros para marcar a visita.']),
        gallery=[('sh-01', 'Sala'), ('sh-02', 'Sala'), ('sh-03', 'Sala com fogão de sala'), ('sh-04', 'Sala com fogão de sala'), ('sh-05', 'Sala com fogão de sala'), ('sh-06', 'Sala com fogão de sala'), ('sh-07', 'Sala com fogão de sala'),
                 ('sh-08', 'Hall de entrada'), ('sh-09', 'Corredor'), ('sh-10', 'Corredor'), ('sh-11', 'Corredor'),
                 ('sh-12', 'Cozinha'), ('sh-13', 'Cozinha'), ('sh-14', 'Cozinha'), ('sh-15', 'Cozinha'), ('sh-16', 'Marquise e lavandaria'), ('sh-17', 'Marquise'), ('sh-18', 'Despensa'),
                 ('sh-19', 'Quarto'), ('sh-20', 'Quarto'), ('sh-21', 'Quarto'), ('sh-22', 'Quarto'),
                 ('sh-23', 'Quarto'), ('sh-24', 'Quarto'), ('sh-25', 'Quarto com roupeiro'), ('sh-26', 'Quarto com roupeiro'), ('sh-27', 'Quarto'),
                 ('sh-28', 'Casa de banho'), ('sh-29', 'Casa de banho'), ('sh-30', 'Casa de banho'),
                 ('sh-31', 'Vista sobre o jardim do condomínio'), ('sh-32', 'Vista sobre o jardim do condomínio'),
                 ('sh-33', 'O edifício e as garagens'), ('sh-34', 'O edifício e as garagens'), ('sh-35', 'O edifício e as garagens'),
                 ('sh-36', 'Jardim do condomínio'), ('sh-37', 'Jardim do condomínio'), ('sh-38', 'Garagem box fechada'), ('hs-01', 'Sugestão de decoração: sala'), ('hs-02', 'Sugestão de decoração: cozinha'), ('hs-03', 'Sugestão de decoração: quarto'), ('hs-04', 'Sugestão de decoração: segundo quarto'), ('hs-05', 'Sugestão de decoração: casa de banho')],
        alt='T2 na Senhora da Hora, Matosinhos', gal_h2='Por dentro, o condomínio e a garagem',
        gal_note='Fotografias Usina Vídeos, tratadas digitalmente para cor e luz. As imagens assinaladas «Decoração com IA» são sugestões de decoração geradas com IA: o mobiliário acrescentado não está incluído.',
        sim=('hs-01', 'hs-02', 'hs-03', 'hs-04', 'hs-05'), sim_lbl={k: 'Decoração com IA' for k in ('hs-01', 'hs-02', 'hs-03', 'hs-04', 'hs-05')},
        loc_h2='Senhora da Hora: o metro e o NorteShopping à porta',
        loc_txt='Na Senhora da Hora, em Matosinhos, junto à estação de metro Sete Bicas e ao NorteShopping, com comércio, serviços e escolas por perto, e acesso rápido ao Porto, a Matosinhos e à VCI.',
        maps='Sete Bicas, Senhora da Hora, Matosinhos', geo=(41.1869, -8.6543),
        legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21. Localização no mapa aproximada. Certificado energético D.',
        video=None, video_file='video/t2-senhoradahora-720.mp4', video_img='sh-04', video_h2='O T2 em vídeo', tour='https://realsee.ai/bbEEVxbA', tour_img='sh-03', bar_tel=True,
    ),
    'tiago-bessa': dict(
        ag=dict(nome='Tiago Branquinha', curto='Tiago', num='351910718791', tel='+351 910 718 791', mail='tiagobranquinha@century21.pt',
                site='https://tiagobranquinha.century21.pt', site_txt='tiagobranquinha.century21.pt',
                role='Consultor imobiliário · CENTURY 21 Arquitectos II · AMI 11414',
                assin='Tiago Branquinha · CENTURY 21 Arquitectos II · AMI 11414', ig='https://www.instagram.com/branquinha.viverviajar/', ig_txt='@branquinha.viverviajar', fb='https://www.facebook.com/tiagobranquinha/', li='https://www.linkedin.com/in/tiago-branquinha-449051400',
                brand='Tiago <b>Branquinha</b>', base='tiagobranquinha', sig='Quanto vale a sua casa? Fale comigo.',
                foto='img/tiago.jpg', agencia='CENTURY 21 Arquitectos II', zonas='Ramalde, Bessa, Boavista e em todo o Porto',
                cred_h2='Prefere comprar? Ajudamos no crédito.'),
        out='tiagobranquinha/t2-bessa',  # público: aprovado e pago (1 dez 2026)
        ref='C0393-01770', curto='T2 renovado e mobilado no Bessa', ficha_url='https://century21.pt/ref/C0393-01770',
        prest='2 rendas + 2 cauções', rent=True, credito=True, masc=True,
        title='Oportunidade exclusiva no Bessa: T2 mobilado para arrendar · 1 400 €/mês · Tiago Branquinha',
        desc='T2 renovado, mobilado e equipado para arrendar no Bessa, Porto: 88,66 m² úteis, 2 casas de banho, 4.º andar com elevador, certificado energético B. 1 400 €/mês. Metro, autocarros, escolas, farmácia e supermercado perto.',
        loc='Bessa · Ramalde · Porto · Ref. C0393-01770', h1='Oportunidade exclusiva no Bessa: T2 renovado e mobilado',
        sub='88,66 m² úteis, duas casas de banho e 4.º andar com elevador, entre o Bessa e a Avenida da Boavista. É trazer as malas.',
        price='1 400 €/mês',
        quote='Uma casa pronta a viver, com escola, farmácia, metro e autocarro a poucos passos.',
        intro='T2 renovado, mobilado e equipado para arrendamento de longa duração no Bessa, em Ramalde. A sala está mobilada, o quarto principal tem roupeiro embutido e o segundo quarto, também com roupeiro e sofá-cama, serve de escritório, quarto de hóspedes ou quarto de criança. A cozinha está equipada e há uma lavandaria independente. Sem obras pendentes, com muita arrumação e certificado energético B.',
        ficha_h2='Renovado, mobilado e equipado',
        ficha_lead=['88,66 m² úteis e 98,75 m² de área bruta, num 4.º andar com elevador, num prédio de 2001: sala, cozinha, dois quartos com roupeiro, duas casas de banho e lavandaria.',
                    'A cozinha tem forno, placa, frigorífico e máquina de lavar loiça; a lavandaria tem máquina de lavar roupa, tanque e estendal.'],
        facts=[('Renda', '1 400 €/mês'), ('Tipologia', 'T2 · 2 WC'), ('Área útil', '88,66 m²'), ('Área bruta', '98,75 m²'), ('Andar', '4.º com elevador'),
               ('Estado', 'Renovado e mobilado'), ('Ano', '2001'), ('Cert. energético', 'B'), ('Ref.', 'C0393-01770')],
        rooms_h3='Condições de arrendamento',
        rooms=[('Renda mensal', '1 400 €'), ('À entrada', '2 rendas + 2 cauções'), ('Garantia', 'pode ser pedido fiador'), ('Contrato', 'longa duração')],
        feat_h3='Destaques',
        features=['Renovado, mobilado e equipado', 'Quarto principal com roupeiro embutido', 'Segundo quarto com roupeiro e sofá-cama: escritório, hóspedes ou criança',
                  'Duas casas de banho', 'Cozinha equipada: forno, placa, frigorífico e máquina de lavar loiça', 'Lavandaria independente com máquina de lavar roupa, tanque e estendal',
                  '4.º andar com elevador', 'Muita arrumação, sem obras pendentes', 'Certificado energético B'],
        extras=[
            dict(id='drone', eb='Vista de cima', h2='O prédio e o Bessa, vistos de drone', photos=['tb-02', 'tb-06', 'tb-08'],
                 paras=['Um prédio de 2001 com elevador, numa zona de avenidas largas entre o Bessa e a Boavista, com escolas, comércio e transportes à volta.']),
            dict(id='sala', eb='A casa', h2='Sala mobilada, com zona de refeições para seis', photos=['tb-12', 'tb-13', 'tb-14'],
                 paras=['Sofá, mesa de jantar com seis cadeiras, aparador e pavimento em madeira. As janelas largas dão luz natural à sala durante todo o dia.']),
            dict(id='quartos', eb='Dois quartos', h2='Quarto principal e um segundo quarto versátil', dark=True, photos=['tb-27', 'tb-28', 'tb-31'],
                 paras=['O quarto principal tem cama de casal e roupeiro embutido. O segundo quarto, também com roupeiro, tem sofá-cama e serve de escritório, quarto de hóspedes ou quarto de criança.']),
            dict(id='decoracao', eb='Sugestão de decoração', h2='Imagine a casa com um toque seu', photos=['hs-06', 'hs-05', 'hs-07'],
                 paras=['Sugestões de decoração em estilo escandinavo, criadas com inteligência artificial a partir das fotografias reais, para ajudar a imaginar a casa já habitada.',
                        'Imagens geradas com IA. O mobiliário e a decoração acrescentados (televisão, quadros, plantas, estantes, tapetes, almofadas) não estão incluídos no arrendamento.']),
            dict(id='decoracao-quartos', eb='Sugestão de decoração', h2='Quartos e cozinha prontos a viver', photos=['hs-04', 'hs-03', 'hs-02'],
                 paras=['Mais três sugestões geradas com IA para os quartos e a cozinha. Mobiliário e decoração acrescentados não incluídos.']),
            dict(id='perto', eb='Tudo perto', h2='Escola, farmácia, metro e autocarro a poucos passos',
                 paras=['Distâncias aproximadas, em linha reta, a partir da localização do anúncio:'],
                 chips=['Farmácia Barreiros-Bessa · ~110 m', 'Escola Clara de Resende · ~110 m', 'Escola Fontes Pereira de Melo · ~100 m',
                        'Escolas básicas João de Deus e Padre Américo · ~450 m', 'Metrobus e autocarros STCP na Avenida da Boavista · ~400 m',
                        'Supermercado Pingo Doce Boavista · ~550 m', 'Metro de Francos · ~600 m', 'Metro de Ramalde e Casa da Música · 1 a 1,3 km',
                        'Agência CENTURY 21 Arquitectos II · na mesma zona']),
        ],
        closing=dict(id='versatil', eb='Oportunidade exclusiva', h2='Pronto a viver, entre o Bessa e a Boavista', photos=['tb-44'],
                     paras=['Um T2 renovado e mobilado, ideal para um casal, uma pequena família ou quem trabalha a partir de casa, num contrato de longa duração.',
                            'Fale com o Tiago Branquinha para conhecer as condições e marcar a visita.']),
        gallery=[('tb-01', 'O prédio visto de drone'), ('tb-02', 'O prédio e a avenida, vistos de drone'), ('tb-03', 'O prédio e o Bessa, vistos de drone'), ('tb-04', 'O prédio e o verde à volta, vistos de drone'), ('tb-05', 'O prédio inteiro visto de drone'), ('tb-06', 'O prédio e o Estádio do Bessa, vistos de drone'), ('tb-07', 'O Estádio do Bessa visto de drone'), ('tb-08', 'O Bessa e o Porto vistos de drone'), ('tb-09', 'A zona e a cidade vistas de drone'), ('tb-10', 'Sala'), ('tb-11', 'Sala com mesa de jantar para seis'), ('tb-12', 'Sala e zona de refeições'), ('tb-13', 'Sala'), ('tb-14', 'Sala'), ('tb-15', 'Cozinha equipada'), ('tb-16', 'Cozinha equipada'), ('tb-17', 'Cozinha equipada'), ('tb-18', 'Cozinha equipada'), ('tb-19', 'Cozinha equipada'), ('tb-20', 'Cozinha com arrumação'), ('tb-21', 'Cozinha com zona de refeições'), ('tb-22', 'Lavandaria com vista para o verde'), ('tb-23', 'Lavandaria com máquina de lavar roupa'), ('tb-24', 'Lavandaria'), ('tb-25', 'Quarto principal'), ('tb-26', 'Quarto principal com roupeiro embutido'), ('tb-27', 'Quarto principal'), ('tb-28', 'Quarto principal, com vista para o verde'), ('tb-29', 'Segundo quarto com roupeiro embutido'), ('tb-30', 'Segundo quarto'), ('tb-31', 'Segundo quarto'), ('tb-32', 'Casa de banho principal'), ('tb-33', 'Casa de banho principal'), ('tb-34', 'Casa de banho principal'), ('tb-35', 'Casa de banho de serviço'), ('tb-36', 'Hall'), ('tb-37', 'Hall'), ('tb-38', 'Corredor'), ('tb-39', 'Hall de entrada'), ('tb-40', 'Entrada do prédio'), ('tb-41', 'Entrada do prédio'), ('tb-42', 'Entrada do prédio'), ('tb-43', 'Entrada do prédio'), ('tb-44', 'Fachada do prédio'), ('hs-01', 'Sugestão de decoração: cozinha'), ('hs-02', 'Sugestão de decoração: cozinha'), ('hs-03', 'Sugestão de decoração: segundo quarto'), ('hs-04', 'Sugestão de decoração: quarto principal'), ('hs-05', 'Sugestão de decoração: sala de estar'), ('hs-06', 'Sugestão de decoração: sala de jantar'), ('hs-07', 'Sugestão de decoração: sala'), ('hs-08', 'Sugestão de decoração: sala'), ('hs-09', 'Sugestão de decoração: sala')],
        alt='T2 mobilado para arrendar no Bessa, Porto', gal_h2='Por dentro, o prédio e a zona',
        gal_note='Fotografias e drone Usina Vídeos, tratadas para cor e luz. As imagens assinaladas «Editada com IA» foram retocadas com inteligência artificial apenas para retirar pessoas e objetos (sem alterar a casa). As assinaladas «Decoração com IA» são sugestões de decoração geradas com IA: o mobiliário acrescentado não está incluído.',
        sim=('tb-16', 'tb-17', 'tb-22', 'tb-23', 'tb-24', 'tb-28', 'tb-35', 'tb-36', 'tb-37', 'tb-39', 'tb-44', 'hs-01', 'hs-02', 'hs-03', 'hs-04', 'hs-05', 'hs-06', 'hs-07', 'hs-08', 'hs-09'), sim_txt='Editada com IA', sim_lbl={'hs-01': 'Decoração com IA', 'hs-02': 'Decoração com IA', 'hs-03': 'Decoração com IA', 'hs-04': 'Decoração com IA', 'hs-05': 'Decoração com IA', 'hs-06': 'Decoração com IA', 'hs-07': 'Decoração com IA', 'hs-08': 'Decoração com IA', 'hs-09': 'Decoração com IA'},
        hero='tb-05', hero_pos='50% 50%', hero_stack=True, hero_alt='O prédio do T2 para arrendar no Bessa, visto de drone',
        photos_intro=['tb-10', 'tb-15', 'tb-26'], photos_ficha=['tb-11', 'tb-18', 'tb-25'], photos_rooms=['tb-29', 'tb-32', 'tb-22'],
        loc_h2='Bessa e Ramalde: perto de tudo',
        loc_txt='Junto ao Bessa e a poucos minutos da Avenida da Boavista: escolas, farmácia e serviços na rua, supermercado e autocarros na Boavista, metro em Francos e acesso rápido à VCI, à Casa da Música e ao Parque da Cidade.',
        maps='Bessa, Porto', geo=(41.163624, -8.642979),
        legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21. Localização no mapa aproximada. Arrendamento sujeito a análise do perfil do arrendatário. Certificado energético B.',
        video='6mFS2URb0EU', tour=None, video_img='yt-thumb', video_top=True,
        video_h2='Veja o T2 em 90 segundos',
    ),
}

def build(p):
    import re
    return re.sub(r'(img/[\w-]+\.jpg)(?!\?v=)', r'\1?v=' + IMG_V, _build(p))


if __name__ == '__main__':
    for slug, p in IMOVEIS.items():
        p['slug'] = slug
        # 'out': pasta privada (pré-visualização para o cliente aprovar). Depois de gerar:
        # python3 _tools/tracking.py <out>/index.html && python3 _tools/cifrar_pagina.py <out>/index.html "SENHA" "Título"
        d = os.path.join(ROOT, p.get('out') or os.path.join(p['ag']['base'] if p.get('ag') else 'cordiallevel', slug))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w') as f:
            f.write(build(p))
        # endereço antigo -> novo (links já partilhados no YouTube e redes)
        if slug not in ('t3leca', 'casaraofoz', 'bosquepicua'):
            print('ok', slug, len(p['gallery']), 'fotos'); continue
        old = os.path.join(ROOT, slug)
        os.makedirs(old, exist_ok=True)
        new = f'https://usinavideos.pt/cordiallevel/{slug}/'
        with open(os.path.join(old, 'index.html'), 'w') as f:
            f.write(f'<!doctype html><html lang="pt-PT"><head><meta charset="utf-8"><title>{e(p["title"])}</title>'
                    f'<link rel="canonical" href="{new}"><meta http-equiv="refresh" content="0; url=/cordiallevel/{slug}/">'
                    f'<script>location.replace("/cordiallevel/{slug}/"+location.hash)</script></head>'
                    f'<body><p><a href="/cordiallevel/{slug}/">{e(p["title"])}</a></p></body></html>')
        print('ok', slug, len(p['gallery']), 'fotos')
