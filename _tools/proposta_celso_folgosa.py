#!/usr/bin/env python3
"""Proposta para o Celso Faria (CENTURY 21 Core): lançamento da moradia T3 em Folgosa, Maia.

Mesmo visual e estrutura da proposta do Tiago Branquinha (proposta_tiago_bessa.py / proposta_v2.py).
Gera /proposta/celso-faria/index.html (noindex).
Uso: python3 _tools/proposta_celso_folgosa.py && python3 _tools/tracking.py proposta/celso-faria/index.html
Preços: confirmar com o Freire antes de enviar (PACOTE e STAGING abaixo).
"""
import html, os, sys
import urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proposta import CAL, VALIDADE
from proposta_v2 import CSS, PROVAS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'celso-faria'
e = lambda s: html.escape(str(s), quote=True)
WA = 'https://wa.me/351912988971?text=' + up.quote('Olá Freire, vi a proposta para a moradia de Folgosa e quero avançar.')
IMG = '/t3folgosa/img/'
HERO = IMG + 'ff-01.jpg'
PAGINA_URL = '/t3folgosa/'
YT = 'MqBnFBVqqEM'

# Preços (+ IVA). Referência da proposta do Tiago; o Freire confirma antes de enviar.
PAGINA_TABELA, REEL_TABELA, CAMPANHA_TABELA, RELATORIO_TABELA = 100, 50, 100, 25
STAGING_DIV, STAGING_N = 5, 9
PACOTE = 200
TABELA = PAGINA_TABELA + REEL_TABELA + CAMPANHA_TABELA + RELATORIO_TABELA + STAGING_DIV * STAGING_N

FEITO = [('ff-01-t.jpg', 'A fachada', 'Fotografada ao fim da tarde, com sol'),
         ('ff-20-t.jpg', 'A sala', 'Ampla, com lareira e pedra polida'),
         ('ff-55-t.jpg', 'O spa da cave', 'Banho turco, sauna e ginásio')]

ACOES = [
    (IMG + 'ff-34-t.jpg', 'Página do imóvel', 'Incluída', f'tabela {PAGINA_TABELA}€',
     ['Página própria em usinavideos.pt/t3folgosa com as 60 fotografias, ficha, mapa e o vídeo',
      'Comparador antes/depois com as sugestões de decoração, identificadas como simulação',
      'Pedido de visita que chega ao seu WhatsApp, com nome, telefone e melhor horário',
      'Bloco «Quanto vale a sua casa?» para captar proprietários na Maia',
      'Fica privada, com palavra-passe, até a aprovar']),
    (IMG + 'ff-10-t.jpg', 'Vídeo e Reel', 'Incluídos', f'tabela {REEL_TABELA}€ · Reel',
     ['Vídeo completo da moradia (2:40) no YouTube, com capítulos, já carregado para aprovar',
      'Reel vertical de 39 s com legendas, para Instagram, Facebook e Shorts',
      'Thumb, título e descrição preparados, com os seus contactos']),
    (IMG + 'ff-13-t.jpg', 'Campanha de anúncios', 'Incluída', f'tabela {CAMPANHA_TABELA}€ · gestão',
     ['Anúncios no Facebook e no Instagram, para famílias na Maia, no Porto e em Matosinhos',
      'Retargeting a quem viu o vídeo ou visitou a página',
      'Montagem, gestão e ajustes semanais pela Usina',
      'O investimento em anúncios é seu, pago diretamente à Meta, sem margem']),
    (IMG + 'ff-14-t.jpg', 'Relatório aos 30 dias', 'Incluído', f'tabela {RELATORIO_TABELA}€',
     ['Visitas à página, visualizações, contactos recebidos e custo por contacto',
      'O que resultou e o que ajustar, numa página e num PDF']),
]

CAPTA = [('Para quem procura moradia', 'Pedido de visita', 'Chega-lhe por WhatsApp com o nome, o telefone e o melhor horário. Sem intermediários.'),
         ('Para proprietários', 'Quanto vale a sua casa na Maia?', 'Avaliação gratuita, com o pedido direto para si. Cada visitante é também um possível vendedor.'),
         ('Para quem ainda hesita', 'Imagine-se a viver aqui', 'A casa vazia e a casa decorada, lado a lado, com o slider. Simulação sempre identificada.'),
         ('Para todos', 'Os bastidores', 'O artigo do blog sobre esta reportagem liga à página e reforça o seu nome nas pesquisas.')]

IDEIAS = [('Para a loja', 'X imóveis por mês', 'Fotografia, vídeo e página para os imóveis da CENTURY 21 Core, com preço por imóvel fechado.'),
          ('Home staging virtual', f'{STAGING_DIV}€ por divisão', 'Para os imóveis vazios da carteira, sempre identificado como simulação.'),
          ('Autoridade', '«Viver na Maia»', 'Vídeos de zona com um consultor em cena: Folgosa, Castêlo, Águas Santas.'),
          ('Equipa', 'Podcast ou vídeo com consultores', 'O Diretor Comercial e a equipa em cena, a explicar o mercado.')]

PEDIR = ['O e-mail e uma fotografia sua para o cartão de contacto da página',
         'Confirmar a garagem: o anúncio diz 2 lugares e o nosso texto dizia 3 carros',
         'Se a piscina e o court de ténis são do condomínio e o valor do condomínio',
         'Se o pedido de visita deve chegar por WhatsApp, por e-mail ou pelos dois',
         'O valor que quer investir em anúncios por semana',
         'A aprovação do vídeo no YouTube, para o tornarmos público']

EXTRA_CSS = """
.copy h1{max-width:17ch}.copy .sub{font-size:14px;opacity:.85;margin:14px 0 0}
.ims.st figure{aspect-ratio:4/3}.ims.st div h3{margin:14px 0 4px;font-size:21px}.ims.st div p{margin:0;color:#4A4543;font-size:15px}
.shot .tb{font-size:14px;color:var(--cinza);margin-top:2px}
.fica{margin-top:40px;display:grid;grid-template-columns:1fr 1.4fr;gap:clamp(24px,5vw,80px);padding-top:32px;border-top:2px solid var(--carvao)}
.fica h3{margin:0;font-size:clamp(22px,2.6vw,30px);line-height:1.15}.fica p{margin:0;color:#4A4543;max-width:60ch}
@media (max-width:800px){.fica{grid-template-columns:1fr}}
.dep{display:grid;grid-template-columns:1.3fr 1fr;gap:clamp(28px,5vw,80px);align-items:start}
.dep ul{margin:18px 0 0;padding-left:18px;color:#4A4543}.dep li{margin:5px 0}
@media (max-width:860px){.dep{grid-template-columns:1fr}}
.cta .sub{font-size:14px;margin:14px 0 0}
.ui .loc{position:absolute;bottom:6px;right:44px;opacity:.85}@media (max-width:700px){.ui .loc{display:none}}
.ba2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}.ba2 figure{margin:0;position:relative}.ba2 img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px;display:block}
.ba2 figcaption{position:absolute;left:10px;bottom:10px;background:rgba(20,18,19,.8);color:#fff;font-size:12px;font-weight:700;padding:5px 9px;border-radius:6px}
@media (max-width:700px){.ba2{grid-template-columns:1fr}}
"""


def li(xs):
    return ''.join(f'<li>{e(x)}</li>' for x in xs)


def build():
    feito = ''.join(f'<div><figure><img src="{IMG}{im}" alt="{e(t)} da moradia T3 em Folgosa" loading="lazy"></figure><h3>{e(t)}</h3><p>{e(d)}</p></div>' for im, t, d in FEITO)
    acoes = ''.join(f'<div class="shot"><img src="{im}" alt="" loading="lazy"><div><h3>{e(n)}</h3><div class="pr">{e(p)}</div><div class="tb">{e(tb)}</div></div><ul>{li(items)}</ul></div>' for im, n, p, tb, items in ACOES)
    capta = ''.join(f'<div><span>{e(k)}</span><b>{e(n)}</b><em>{e(d)}</em></div>' for k, n, d in CAPTA)
    ideias = ''.join(f'<div><span>{e(k)}</span><b>{e(n)}</b><em>{e(d)}</em></div>' for k, n, d in IDEIAS)
    provas = ''.join(f'<a href="{u}"><img src="{im}" alt="{e(t)}" loading="lazy"><span>{e(t)}</span></a>' for im, t, u in PROVAS)
    vid = f'<figure><button class="yt" data-id="{YT}" aria-label="Ver vídeo: Moradia T3 em Folgosa"><img src="/t3folgosa/img/ff-02-t.jpg" alt="" loading="lazy"><i></i></button><figcaption><b>A sua moradia em vídeo</b><span>2:40 · não listado até aprovar</span></figcaption></figure>'
    return f'''<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proposta para Celso Faria · Moradia T3 em Folgosa · Usina Vídeos</title>
<meta name="description" content="Proposta da Usina Vídeos para Celso Faria, CENTURY 21 Core: lançamento da moradia T3 em Folgosa, Maia, com página, vídeo, Reel e campanha.">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="Proposta para Celso Faria · Usina Vídeos"><meta property="og:description" content="Lançamento da moradia T3 em Folgosa: página, vídeo, Reel, campanha e relatório por {PACOTE}€ + IVA.">
<meta property="og:image" content="https://usinavideos.pt{HERO}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#211E1F">
<link rel="icon" href="/img/logo/usina-simbolo.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/logo/usina-simbolo-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="{HERO}">
<style>{CSS}{EXTRA_CSS}</style>
</head>
<body>
<nav class="nav" aria-label="Menu">
  <a href="/" aria-label="Usina Vídeos, início"><img src="/img/logo/usina-horizontal.svg" alt="Usina Vídeos"></a>
  <div class="links"><a href="#feito">O que já fizemos</a><a href="#plano">A proposta</a><a href="#pagina">A página</a><a href="#depois">A seguir</a></div>
  <a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Aceitar a proposta</a>
</nav>

<header class="hero">
  <div class="vf">
    <img src="{HERO}" alt="Fachada da moradia T3 em Folgosa, fotografada pela Usina Vídeos" fetchpriority="high">
    <div class="ui" aria-hidden="true"><span class="c tl"></span><span class="c tr"></span><span class="c bl"></span><span class="c br"></span><span class="rec"><i></i>REC</span><span class="tc" id="tc">00:00:00:00</span><span class="loc">Folgosa · Maia · fotografia Usina</span></div>
    <div class="copy">
      <p class="para">Proposta para Celso Faria · CENTURY 21 Core</p>
      <h1 class="wide">A sua moradia em Folgosa, contada pela Usina.</h1>
      <p class="in">As fotografias, o vídeo e a decoração virtual já estão feitos. Agora lançamos a moradia: página própria, Reel, campanha de anúncios e relatório aos 30 dias, com todos os contactos a chegar diretamente a si. {PACOTE}€ + IVA.</p>
      <div class="acts"><a class="btn btn-y" href="#plano">Ver a proposta</a><a class="btn btn-line" href="{PAGINA_URL}" target="_blank" rel="noopener">Ver a página da moradia</a></div>
      <p class="sub">A página está privada. A palavra-passe segue por WhatsApp. Sem mensalidade.</p>
    </div>
  </div>
</header>
<div class="trust"><div class="wrap"><span><b>60 fotografias</b> editadas</span><span><b>Vídeo</b> de 2:40 e <b>Reel</b> de 39 s</span><span><b>9 simulações</b> de decoração</span><span><b>Maia e Leça</b> já filmados para a C21 Core</span><span><b>Desde 2002</b> a fazer reportagem</span></div></div>

<section id="feito">
  <div class="wrap"><p class="kick">O que já está feito</p><h2 class="h2 wide">Uma tarde de sol, quatro pisos e um condomínio inteiro.</h2>
    <p class="lead">Fotografámos a moradia a 2 de dezembro, entre as 15h e as 17h. São 60 fotografias tratadas no Lightroom, a piscina e o lavabo limpos com IA (e identificados), as matrículas desfocadas e o vídeo completo da casa.</p>
    <div class="ims st">{feito}</div>
    <div class="ba2"><figure><img src="{IMG}hb-05-t.jpg" alt="Sala vazia, fotografia real" loading="lazy"><figcaption>Real</figcaption></figure><figure><img src="{IMG}hs-05-t.jpg" alt="Sala com sugestão de decoração gerada com IA" loading="lazy"><figcaption>Simulação · imagem gerada com IA · mobiliário não incluído</figcaption></figure></div>
    <p class="note">A moradia está vazia. As 9 sugestões de decoração (salas, suite, quartos, pátio) ajudam quem visita a imaginar a casa habitada, sempre com a etiqueta de simulação.</p>
    <div class="vids">{vid}</div>
  </div>
</section>

<section id="plano" class="opt">
  <div class="wrap">
    <div class="opt-head">
      <div><p class="kick">A proposta · Lançamento T3 Folgosa</p><h2 class="h2 wide">Do material pronto aos contactos.</h2>
        <p class="lead">Juntamos o que já fizemos numa página que capta contactos, levamos o vídeo e o Reel às redes e gerimos a campanha durante 30 dias. No fim, recebe o relatório com os números.</p></div>
      <div class="price"><div class="tab">Preço de tabela <s>{TABELA}€</s></div><b>{PACOTE}€ <small>+ IVA</small></b><span class="poup">Poupa {TABELA - PACOTE}€ · decoração virtual incluída</span>
        <p>Paga depois de aprovar a página. Sem mensalidade nem compromisso.</p></div>
    </div>
    <div class="shots">{acoes}</div>
    <table><thead><tr><th>Incluído</th><th>Preço de tabela</th></tr></thead><tbody>
      <tr><td>Página do imóvel <small style="color:var(--cinza)">(com pedido de visita e avaliação)</small></td><td>{PAGINA_TABELA}€</td></tr>
      <tr><td>Reel vertical e preparação do vídeo para o YouTube</td><td>{REEL_TABELA}€</td></tr>
      <tr><td>Gestão da campanha de anúncios <small style="color:var(--cinza)">(30 dias)</small></td><td>{CAMPANHA_TABELA}€</td></tr>
      <tr><td>Relatório de resultados aos 30 dias</td><td>{RELATORIO_TABELA}€</td></tr>
      <tr><td>Decoração virtual <small style="color:var(--cinza)">({STAGING_N} divisões × {STAGING_DIV}€)</small></td><td>{STAGING_DIV * STAGING_N}€</td></tr>
      <tr><td>Tabela</td><td><s>{TABELA}€</s> + IVA</td></tr>
      <tr class="hl"><td>Lançamento T3 Folgosa</td><td>{PACOTE}€ + IVA</td></tr>
</tbody></table>
    <p class="note">O investimento em anúncios é pago por si diretamente à Meta, numa conta em seu nome, sem margem da Usina: vê cada fatura e o valor é definido consigo. A fotografia e o vídeo já feitos seguem o que combinámos para a reportagem.</p>
    <div class="more"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Aceitar por WhatsApp</a></div>
  </div>
</section>

<section id="pagina" style="background:var(--estudio)">
  <div class="wrap"><p class="kick">O que a página faz por si</p><h2 class="h2 wide">Uma moradia, quatro tipos de contacto.</h2>
    <p class="lead">Quem procura moradia na Maia vê muitos anúncios. Entre essas pessoas há proprietários que também querem vender. A página fala com cada um e todos os pedidos chegam diretamente a si. A Usina não trata os contactos.</p>
    <div class="ideias">{capta}</div>
    <div class="fica"><h3>Depois de vendida, a página fica.</h3><p>A moradia passa a «Vendida» e a página torna-se um caso de estudo, com o contador de visitas e contactos. O pedido de avaliação continua ativo, com o seu nome e a sua fotografia, para angariar proprietários em Folgosa e na Maia.</p></div>
    <div class="more"><a class="btn btn-line" href="{PAGINA_URL}" target="_blank" rel="noopener">Ver a página da moradia</a></div></div>
</section>

<section id="trabalhos" class="dark">
  <div class="wrap"><p class="kick">O nosso trabalho</p><h2 class="h2 wide">Outras páginas que já fizemos.</h2>
    <p class="lead">Imóveis do Porto a Monção, com fotografia, drone, vídeo e páginas próprias. Toque numa imagem para ver o projeto.</p>
    <div class="grid">{provas}</div>
    <div class="more"><a class="btn btn-line" href="/portefolio/">Ver o portefólio completo</a></div></div>
</section>

<section id="depois" style="background:#fff">
  <div class="wrap">
    <div class="dep">
      <div><p class="kick">A seguir, se fizer sentido</p><h2 class="h2 wide">Uma parceria com a CENTURY 21 Core.</h2>
        <p class="lead">Como Diretor Comercial, pode levar este formato a toda a loja. Em vez de trabalhos avulsos, um pacote mensal com um número fixo de imóveis, páginas, Reels e um vídeo com a equipa.</p>
        <ul><li>X imóveis por mês com fotografia, vídeo e página</li><li>Reels e artes para as redes da loja e dos consultores</li><li>Decoração virtual para os imóveis vazios</li><li>Um podcast ou vídeo mensal com um consultor em cena</li></ul></div>
      <div class="price"><div class="tab">Pacote para a loja</div><b>Sob proposta</b>
        <p>Desenhamos o pacote com o número de imóveis que a loja trabalha por mês. Falamos disto depois do lançamento, sem compromisso.</p></div>
    </div>
    <div class="ideias">{ideias}</div></div>
</section>

<section class="dark">
  <div class="wrap"><p class="kick">Como arrancamos</p><h2 class="h2 wide">Do sim à campanha no ar.</h2>
    <div class="steps">
      <div class="step"><h3>Aceita a proposta</h3><p>Por WhatsApp. Envia-nos o que falta da lista abaixo.</p></div>
      <div class="step"><h3>Aprova a página e o vídeo</h3><p>Vê a página privada e o vídeo no YouTube. Ajustamos o que pedir.</p></div>
      <div class="step"><h3>Lançamos</h3><p>Página pública, vídeo público, Reel nas redes e campanha no ar, com os contactos a chegar a si.</p></div>
      <div class="step"><h3>Recebe o relatório</h3><p>Aos 30 dias: visitas, contactos, custo por contacto e próximos passos.</p></div>
    </div>
    <div class="leads"><h3>O que precisamos de si.</h3>
      <ul>{li(PEDIR)}</ul></div>
  </div>
</section>

<section class="cta">
  <div class="wrap"><h2 class="h2 wide">Lançamos a moradia na próxima semana, Celso?</h2>
    <p class="lead" style="color:var(--carvao)">Responda por WhatsApp. Valores válidos até {VALIDADE}.</p>
    <div class="row"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Aceitar por WhatsApp</a><a class="btn btn-line" href="{CAL}" target="_blank" rel="noopener">Marcar uma conversa</a><a class="btn btn-line" href="mailto:freireneto@me.com">freireneto@me.com</a></div>
    <p class="sub">Resposta no próprio dia. Paga depois de aprovar.</p>
    <p class="on"><i></i>Freire Neto · +351 912 988 971</p>
    <p class="note" style="color:#4A3A10">A página e a campanha geram contactos, sem promessas de venda nem de angariações. Dados do imóvel segundo o anúncio CENTURY 21 C0554-00003. Cada agência CENTURY 21 é jurídica e financeiramente independente.</p></div>
</section>

<footer><div class="wrap"><a href="/"><img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos"></a><span>A sua exigência, a nossa assinatura. · © Usina Vídeos</span></div></footer>
<script>
(function(){{var t=document.getElementById('tc'),f=0,r=matchMedia('(prefers-reduced-motion: reduce)').matches;if(t&&!r)setInterval(function(){{f++;var s=Math.floor(f/25),p=function(n){{return('0'+n).slice(-2)}};t.textContent='00:'+p(Math.floor(s/60))+':'+p(s%60)+':'+p(f%25)}},40);}})();
document.querySelectorAll('.yt').forEach(function(b){{b.addEventListener('click',function(){{var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1&rel=0';i.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';i.allowFullscreen=true;i.title=b.getAttribute('aria-label');b.innerHTML='';b.appendChild(i)}},{{once:true}})}});
</script>
</body>
</html>
'''


if __name__ == '__main__':
    d = os.path.join(ROOT, 'proposta', SLUG)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, 'index.html')
    open(p, 'w').write(build())
    print('ok', p)
