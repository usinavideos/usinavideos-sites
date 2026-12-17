#!/usr/bin/env python3
"""Proposta EMAC Volkswagen x Motores e Ação, no visual novo da Usina (base: proposta_v2.py).

Gera /proposta/emac-volkswagen/index.html (noindex). Depois:
  python3 _tools/tracking.py proposta/emac-volkswagen/index.html
  python3 _tools/cifrar_pagina.py proposta/emac-volkswagen/index.html "<palavra-passe>" "Proposta EMAC Volkswagen"
Fotos: oficiais Volkswagen, servidas a partir de motoreseacao.com (já publicadas lá, com crédito).
"""
import os, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proposta_v2 import CSS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'proposta', 'emac-volkswagen', 'index.html')
WA = 'https://wa.me/351912988971?text=' + up.quote('Olá Freire, vi a proposta para a EMAC Volkswagen e quero combinar o arranque.')
MEA = 'https://motoreseacao.com/wp-content/uploads/'
POLO = MEA + '2026/11/vw-id-polo-premios-2026-3'      # frente 3/4, em estrada
HERO = MEA + '2026/11/vw-id-polo-premios-2026-8'           # perfil, carro inteiro, sem matrícula
POLO_EX = MEA + '2026/11/vw-id-polo-volante-de-ouro-8'
POLO_LADO = MEA + '2026/11/vw-id-polo-premios-2026-7'  # lateral em movimento
POLO_BN = MEA + '2026/11/vw-id-polo-volante-de-ouro-5'
CROSS = MEA + '2026/12/vw-id-cross-2026-portugal'
TROC = MEA + '2026/11/vw-t-roc-hybrid-2027-dianteira'
CRED = 'Foto: Volkswagen/Divulgação'

CSS_X = """
.vf{display:block;min-height:0;background:#171516}
.vf::after{display:none}
.hero{padding-top:clamp(10px,2vw,24px)}
.vf .im{position:relative;aspect-ratio:3.3/1;overflow:hidden}
.vf .im img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 53%}
.vf .im::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,21,22,.4),rgba(23,21,22,0) 28%,rgba(23,21,22,0) 72%,#171516)}
.vf .im small{position:absolute;right:52px;bottom:14px;z-index:2;color:#fff;font-size:12px;opacity:.85}
.copy{max-width:none;padding:0 clamp(28px,5vw,72px) clamp(40px,4.5vw,60px)}
.copy h1{font-size:clamp(32px,4.4vw,60px);max-width:24ch}
.copy .para{margin-bottom:10px}.copy p.in{margin:14px 0 20px}
@media (max-width:700px){.vf{padding-top:0}.vf .im{aspect-ratio:3/2}.vf .im img{object-position:center 50%}.vf .im small{right:14px;bottom:8px;font-size:11px}.copy{padding:6px 22px 34px}.copy h1{font-size:31px}}
.quem{display:grid;grid-template-columns:1.5fr 1fr;gap:clamp(28px,5vw,80px);align-items:start}
.quem p{max-width:62ch;margin:0 0 16px}
.quem .casos{margin:22px 0 0;padding:0;list-style:none;border-top:2px solid var(--carvao)}
.quem .casos li{padding:12px 0;border-bottom:1px solid var(--linha);display:grid;grid-template-columns:150px 1fr;gap:16px}
.quem .casos b{font-weight:700}
.quem .lk{display:inline-block;margin-top:20px;font-weight:700;border-bottom:2px solid var(--amarelo);text-decoration:none}
.eu{background:var(--carvao);color:#E9E6E3;border-radius:4px;padding:24px}
.eu .top{display:flex;gap:16px;align-items:center}
.eu .top img.f{width:84px;height:84px;border-radius:50%;object-fit:cover}
.eu b{display:block;color:#fff;font-size:20px}
.eu span{font-size:15px;color:#BDB7B3}
.eu .logos{display:flex;gap:22px;align-items:center;margin-top:22px;padding-top:20px;border-top:1px solid #3A3536}
.eu .logos img{height:44px;width:auto}
.eu .logos img.u{height:26px}
.eu ul{margin:18px 0 0;padding-left:18px;font-size:15px;color:#CFCAC6}.eu li{margin:4px 0}
@media (max-width:860px){.quem{grid-template-columns:1fr}.quem .casos li{grid-template-columns:1fr;gap:2px}}
.canais{margin-top:36px;border-top:2px solid var(--carvao)}
.canais div{display:grid;grid-template-columns:190px 290px 1fr;gap:20px;padding:16px 0;border-bottom:1px solid var(--linha);align-items:baseline}
.canais b{font-weight:700}.canais strong{font-stretch:112%;font-weight:800;font-size:20px;font-variant-numeric:tabular-nums}
.canais em{font-style:normal;color:#4A4543}
@media (max-width:820px){.canais div{grid-template-columns:1fr;gap:2px}}
.fecho{margin-top:32px;font-size:clamp(20px,2.2vw,26px);font-weight:700;max-width:34ch;line-height:1.25;text-wrap:balance}
.ims figure{position:relative}.ims figure small{position:absolute;right:8px;bottom:6px;color:#fff;font-size:11px;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.ims div h3{margin:14px 0 4px;font-size:21px}
.shot.s2{grid-template-columns:minmax(200px,1fr) 2fr}
.shot.s2 p{margin:0;color:#4A4543;max-width:60ch}
@media (max-width:760px){.shot.s2{grid-template-columns:1fr}}
.price b{font-variant-numeric:tabular-nums}
table.cal td:last-child,table.cal th:last-child{text-align:left;white-space:normal}
table.cal td:first-child{white-space:nowrap;font-weight:700;font-variant-numeric:tabular-nums;width:1%;padding-right:28px}
.mede{display:grid;grid-template-columns:1fr 1fr;gap:0 clamp(28px,5vw,80px);margin-top:32px}
.mede div{padding:16px 0;border-bottom:1px solid var(--linha)}.mede b{display:block}
.mede span{color:#4A4543;font-size:16px}
@media (max-width:760px){.mede{grid-template-columns:1fr}}
.f2{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,72px);margin-top:44px;align-items:start}
.f2 h3{color:#fff;margin:0 0 8px;font-size:22px}.f2 ul{margin:0 0 28px;padding-left:18px;color:#CFCAC6}.f2 li{margin:5px 0}
@media (max-width:900px){.f2{grid-template-columns:1fr}}
.ex{background:var(--estudio);color:var(--carvao);border-radius:4px;overflow:hidden}
.ex .tag{display:flex;justify-content:space-between;gap:12px;padding:9px 14px;font-size:13px;font-weight:600;background:#fff;border-bottom:1px solid var(--linha);color:var(--cinza)}
.ex .ph{position:relative;aspect-ratio:16/9}.ex .ph img{width:100%;height:100%;object-fit:cover}
.ex .ph small{position:absolute;right:8px;bottom:6px;color:#fff;font-size:11px;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.ex .bd{padding:20px 22px 24px}
.ex h4{margin:0 0 6px;font-size:clamp(22px,2.4vw,28px)}
.ex p{margin:0 0 14px;color:#4A4543;font-size:15px}
.ex .of{border:2px solid var(--carvao);border-radius:4px;padding:14px 16px;margin-bottom:16px;font-size:15px}
.ex .of b{display:block;font-size:17px}
.ex .bts{display:flex;flex-wrap:wrap;gap:10px}
.ex .bts span{display:inline-block;padding:11px 16px;border-radius:4px;font-weight:700;font-size:14px;line-height:1;background:var(--carvao);color:#fff}
.ex .bts span+span{background:none;color:var(--carvao);border:1.5px solid var(--carvao)}
.bn{display:grid;grid-template-columns:42% 1fr;background:#fff;color:var(--carvao);border-radius:4px;overflow:hidden;margin-top:18px;position:relative}
.bn img{width:100%;height:100%;min-height:150px;object-fit:cover}
.bn div{padding:16px 18px;align-self:center}
.bn small{font-size:12px;color:var(--cinza);font-weight:600}
.bn b{display:block;font-size:clamp(19px,2vw,24px);line-height:1.1;margin:4px 0 6px}
.bn span{font-size:14px;color:#4A4543}
.exn{font-size:13px;color:#A9A3A0;margin:12px 0 0}
.prec{margin-top:36px;border-top:2px solid var(--carvao);max-width:900px}
.prec div{display:grid;grid-template-columns:minmax(200px,1fr) 2fr;gap:20px;padding:16px 0;border-bottom:1px solid var(--linha)}
.prec b{font-weight:700}.prec span{color:#4A4543}
@media (max-width:700px){.prec div{grid-template-columns:1fr;gap:2px}}
.inv{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:36px;max-width:980px}
.inv div{border:2px solid var(--carvao);border-radius:4px;padding:22px 24px;background:var(--estudio)}
.inv b{display:block;font-stretch:125%;font-weight:800;font-size:clamp(28px,3.4vw,44px);line-height:1;margin:6px 0 10px}
.inv span{font-size:14px;color:var(--cinza);font-weight:600}.inv p{margin:0;font-size:15px;color:#4A4543}
@media (max-width:700px){.inv{grid-template-columns:1fr}}
.cta .sub{font-size:14px;margin:12px 0 0;color:#4A3A10}
.ass{font-weight:700}
h1,h2,h3,h4,.fecho{text-wrap:balance}p,li{text-wrap:pretty}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""


def img(base, alt, w='(max-width:800px) 100vw, 400px', big=False):
    ss = f'{base}-768x512.jpg 768w, {base}-1024x683.jpg 1024w' + (f', {base}-1536x1024.jpg 1536w' if big else '')
    return f'<img src="{base}-1024x683.jpg" srcset="{ss}" sizes="{w}" alt="{alt}" loading="lazy" width="1024" height="683">'


HTML = f'''<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proposta EMAC Volkswagen × Motores e Ação · Usina Vídeos</title>
<meta name="description" content="Proposta de parceria para a EMAC Volkswagen: um mês de conteúdo de cortesia do Motores e Ação, com produção da Usina Vídeos.">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="theme-color" content="#211E1F">
<link rel="icon" href="/img/logo/usina-simbolo.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/logo/usina-simbolo-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://motoreseacao.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&display=swap" rel="stylesheet">
<style>{CSS}{CSS_X}</style>
</head>
<body>
<nav class="nav" aria-label="Menu">
  <a href="/" aria-label="Usina Vídeos, início"><img src="/img/logo/usina-horizontal.svg" alt="Usina Vídeos"></a>
  <div class="links"><a href="#canais">Os vossos canais</a><a href="#fase1">Período de teste</a><a href="#calendario">Calendário</a><a href="#fase2">A partir de fevereiro</a></div>
  <a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Combinar por WhatsApp</a>
</nav>

<header class="hero">
  <div class="vf">
    <div class="im"><img src="{HERO}-1536x1024.jpg" srcset="{HERO}-1024x683.jpg 1024w, {HERO}-1536x1024.jpg 1536w, {HERO}-2048x1365.jpg 2048w" sizes="100vw" alt="Volkswagen ID. Polo branco, de perfil, numa estrada entre campos" fetchpriority="high" width="1536" height="1024"><small>{CRED}</small></div>
    <div class="ui" aria-hidden="true"><span class="c tl"></span><span class="c tr"></span><span class="c bl"></span><span class="c br"></span><span class="rec"><i></i>REC</span><span class="tc" id="tc">00:00:00:00</span></div>
    <div class="copy">
      <p class="para">Proposta para a EMAC Volkswagen · Motores e Ação · dezembro de 2026</p>
      <h1 class="wide">A gama Volkswagen da EMAC em vídeo, já em dezembro.</h1>
      <p class="in">Um mês de conteúdo de cortesia: duas reviews, um test drive com a vossa oferta e divulgação no site, no YouTube e nas redes. Sem custos para a EMAC.</p>
      <div class="acts"><a class="btn btn-y" href="#fase1">Ver o mês de cortesia</a><a class="btn btn-line" href="#fase2">Ver o que vem depois</a></div>
    </div>
  </div>
</header>
<div class="trust"><div class="wrap"><span><b>Sem custos</b> na fase 1</span><span><b>Dezembro e janeiro</b> período de teste</span><span><b>Desde 2002</b> em jornalismo automóvel</span><span><b>Números reais</b> no relatório final</span></div></div>

<section id="quem">
  <div class="wrap"><h2 class="h2 wide">Quem está a propor.</h2>
    <div class="quem">
      <div>
        <p>O Motores e Ação faz jornalismo automóvel desde 2002, no Brasil e em Portugal. Publica todos os dias no site motoreseacao.com, no YouTube, no Instagram e no Facebook, e faz lives semanais, o SEXTOU e o SABADOU.</p>
        <p>A produção de vídeo e das lives é da Usina Vídeos. No Brasil, este trabalho foi feito durante anos dentro de concessionários: reviews, gravações com vendedores, ações de lançamento e test drive, lives e eventos.</p>
        <ul class="casos">
          <li><b>Marcas e concessionários</b><span>Fiat e Toyota do Brasil, Volkswagen, Hyundai e Nissan, e BYD Carmais, em Natal e Fortaleza (até 2023)</span></li>
          <li><b>Grupos de stands</b><span>Shopping do Automóvel de Pernambuco</span></li>
          <li><b>Lançamentos</b><span>Fiat, Toyota, Jeep e Hyundai</span></li>
        </ul>
        <a class="lk" href="https://motoreseacao.com/xpeng-portugal-crescimento-emac-g9l-l03/" target="_blank" rel="noopener">Já escrevemos sobre o Grupo EMAC: ler o artigo da XPeng na EN13</a>
      </div>
      <aside class="eu">
        <div class="top"><img class="f" src="/img/equipa/freire-neto-quadrado.jpg" alt="Freire Neto" width="84" height="84"><div><b>Freire Neto</b><span>Jornalista automóvel, vive em Vila do Conde</span></div></div>
        <ul><li>Apresenta as reviews e os test drives</li><li>Dirige as lives semanais</li><li>É o vosso contacto direto durante o mês</li></ul>
        <div class="logos"><img src="/img/servicos/logo-mea-escudo-branco.png" alt="Motores e Ação"><img class="u" src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos"></div>
      </aside>
    </div>
  </div>
</section>

<section id="canais" class="opt">
  <div class="wrap"><p class="kick">Consultado a 16 de dezembro de 2026</p><h2 class="h2 wide">O que vimos nos vossos canais.</h2>
    <p class="lead">A EMAC já tem público. Fomos ver o que publica e onde há espaço para crescer.</p>
    <div class="canais">
      <div><b>YouTube</b><strong>14,9 mil subscritores</strong><em>Promos curtas dos modelos. Ainda não há reviews nem test drives com apresentador.</em></div>
      <div><b>O vosso melhor vídeo</b><strong>96 mil visualizações</strong><em>«O Touareg (não) atacou o Pai Natal». O humor e o Natal funcionam com o vosso público.</em></div>
      <div><b>Facebook</b><strong>14 mil seguidores</strong><em>Última publicação a 29 de novembro.</em></div>
      <div><b>Instagram @emac.auto</b><strong>1.605 seguidores</strong><em>Última publicação a 19 de novembro.</em></div>
      <div><b>Site emac.pt</b><strong>Campanha ID. Cross</strong><em>Corre até 31 de dezembro. A página da Volkswagen ainda não mostra o ID. Polo e o blog não é atualizado desde julho.</em></div>
    </div>
    <p class="fecho">Há público. Falta conteúdo com cara, opinião e regularidade. É isso que trazemos.</p>
  </div>
</section>

<section id="fase1">
  <div class="wrap">
    <div class="opt-head">
      <div><p class="kick">Fase 1 · dezembro e janeiro</p><h2 class="h2 wide">Dois meses de teste para mostrar trabalho.</h2>
        <p class="lead">Fazemos o conteúdo, publicamos nos nossos canais e nos vossos, e no fim entregamos um relatório. A EMAC escolhe os carros e a oferta.</p></div>
      <div class="price"><div class="tab">Fase 1, mês de cortesia</div><b>0 € <small>sem custos</small></b><span class="poup">Sem contrato nem fidelização</span>
        <p>No fim do mês decidem, com os números à frente, se faz sentido continuar.</p></div>
    </div>
    <div class="shots">
      <div class="shot s2"><h3>Duas reviews</h3><p>Dois modelos Volkswagen escolhidos pela EMAC, gravados no stand e na estrada, publicados no YouTube e no site do Motores e Ação.</p></div>
      <div class="shot s2"><h3>Um test drive com a oferta</h3><p>Vídeo curto ao volante, com a oferta do mês e o convite para visitar o stand.</p></div>
      <div class="shot s2"><h3>Divulgação de uma oferta</h3><p>No site, no YouTube, no Instagram, no Facebook e na live de sexta, com um Reel em colaboração com @emac.auto.</p></div>
      <div class="shot s2"><h3>Extra: vídeo de Natal Volkswagen</h3><p>Com humor, na linha do vosso Touareg, gravado antes de 25 de dezembro.</p></div>
    </div>
    <h3 style="margin:56px 0 0;font-size:24px">Modelos que sugerimos para as reviews</h3>
    <div class="ims">
      <div><figure>{img(POLO_LADO, 'Volkswagen ID. Polo em movimento')}<small>{CRED}</small></figure><h3>ID. Polo</h3><p>O elétrico de entrada, novo na gama. Ainda não está na vossa página Volkswagen.</p></div>
      <div><figure>{img(CROSS, 'Volkswagen ID. Cross')}<small>{CRED}</small></figure><h3>ID. Cross</h3><p>Tem campanha a correr até 31 de dezembro. A review reforça-a.</p></div>
      <div><figure>{img(TROC, 'Novo Volkswagen T-Roc')}<small>{CRED}</small></figure><h3>Novo T-Roc</h3><p>Produzido em Portugal, um argumento que o público daqui valoriza.</p></div>
    </div>
    <p class="note">A escolha final dos modelos é da EMAC. Não publicamos preços de carros sem confirmação vossa.</p>
  </div>
</section>

<section id="calendario" class="opt">
  <div class="wrap"><h2 class="h2 wide">O calendário, dia a dia.</h2>
    <table class="cal"><thead><tr><th>Data</th><th>O que acontece</th></tr></thead><tbody>
      <tr><td>Qui 17/12</td><td>Reunião no stand: escolha dos carros e das ofertas</td></tr>
      <tr><td>Ter 22/12, de manhã</td><td>Gravação do test drive com a oferta e da review 1</td></tr>
      <tr><td>23 e 24/12</td><td>Edição. A página da oferta fica pronta, privada, para a EMAC aprovar</td></tr>
      <tr><td>Última semana de dezembro</td><td>Test drive no ar, Reel em colaboração, destaque na live SEXTOU e stories «passe no stand»</td></tr>
      <tr><td>Janeiro</td><td>Review 2 (data a combinar), divulgação da oferta de janeiro e lembretes</td></tr>
      <tr><td>Até 31/1</td><td>Medição: visualizações, cliques, contactos e test drives marcados</td></tr>
      <tr class="hl"><td>1.ª semana de fevereiro</td><td>Relatório para a EMAC e proposta mensal a partir de fevereiro</td></tr></tbody></table>
    <h3 style="margin:56px 0 0;font-size:24px">Como medimos</h3>
    <div class="mede">
      <div><b>Origem de cada visita</b><span>Todos os links levam identificação de origem (UTM).</span></div>
      <div><b>Cliques contados um a um</b><span>Nos botões de WhatsApp e de telefone, no Google Analytics.</span></div>
      <div><b>Test drives e visitas</b><span>Confirmados pela EMAC, que é quem os recebe.</span></div>
      <div><b>Relatório final</b><span>Visualizações, cliques e contactos. Só números reais.</span></div>
    </div>
    <div class="more"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Combinar por WhatsApp</a></div>
    <p class="note" style="margin-top:10px">Fala diretamente com o Freire Neto. Resposta no próprio dia.</p>
  </div>
</section>

<section id="fase2" class="dark">
  <div class="wrap"><p class="kick">Fase 2 · a partir de fevereiro, se o teste der resultado</p><h2 class="h2 wide">A EMAC com casa própria no Motores e Ação.</h2>
    <p class="lead">Reviews frequentes, test drives e as ofertas em destaque da EMAC, para atrair contactos e novos clientes. Uma página própria no site, banners nas notícias de Portugal e conteúdo pronto para os vossos canais.</p>
    <div class="f2">
      <div>
        <h3>Página EMAC Volkswagen</h3>
        <ul><li>Ofertas do mês, novos e usados</li><li>Os vídeos gravados no stand</li><li>Formulário de contactos com RGPD, que vai direto para a EMAC</li><li>Identificada como conteúdo patrocinado</li></ul>
        <h3>Banners nas notícias de Portugal</h3>
        <ul><li>No máximo dois por notícia, com a EMAC na posição do meio</li><li>Versão própria para telemóvel</li><li>Impressões e cliques no relatório mensal</li></ul>
        <h3>Conteúdo todos os meses</h3>
        <ul><li>Reviews frequentes dos modelos que a EMAC quer destacar</li><li>Test drives com as ofertas em destaque</li><li>Diretos a partir do stand</li><li>Ofertas de novos, seminovos e usados (EMAC Ocasião), sempre com botão de contacto para gerar leads</li></ul>
        <h3>O conteúdo também é vosso</h3>
        <ul><li>Entregamos os vídeos, Reels e fotos para usarem no Instagram, no Facebook, no YouTube e no site da EMAC</li><li>Versões curtas e verticais, prontas a publicar, sempre que for preciso e possível</li><li>Publicações em colaboração, para chegar aos seguidores dos dois lados</li></ul>
        <p style="color:#BDB7B3;max-width:52ch;margin:0">Pode estender-se depois à Škoda, à Audi (BL Motor), à SEAT (BL Sport) e às outras marcas do grupo.</p>
      </div>
      <div>
        <div class="ex">
          <div class="tag"><span>Exemplo da página</span><span>motoreseacao.com</span></div>
          <div class="ph">{img(POLO_EX, 'Volkswagen ID. Polo de perfil', '(max-width:900px) 100vw, 560px', True)}<small>{CRED}</small></div>
          <div class="bd"><h4 class="wide">EMAC Volkswagen: ofertas, novos e usados</h4>
            <p>Conteúdo patrocinado · atualizado todos os meses</p>
            <div class="of"><b>Oferta do mês</b>Modelo, preço e condições exatas da EMAC, conferidos convosco antes de publicar.</div>
            <div class="bts"><span>WhatsApp do stand</span><span>Marcar test drive</span></div></div>
        </div>
        <div class="bn"><img src="{POLO_BN}-768x512.jpg" alt="Volkswagen ID. Polo" loading="lazy" width="768" height="512"><div><small>Publicidade · exemplo de banner</small><b>EMAC Volkswagen</b><span>Ofertas do mês e test drive no stand.</span></div></div>
        <p class="exn">Exemplos ilustrativos, sem valores reais. Logótipos EMAC e Volkswagen só com a vossa autorização. {CRED}.</p>
      </div>
    </div>
  </div>
</section>

<section id="precisamos">
  <div class="wrap"><h2 class="h2 wide">O que precisamos da EMAC.</h2>
    <div class="prec">
      <div><b>Os carros</b><span>Para as duas reviews e para o test drive.</span></div>
      <div><b>As ofertas de dezembro e janeiro</b><span>Preço, validade e letras pequenas, por escrito.</span></div>
      <div><b>Quem recebe os contactos</b><span>O WhatsApp e o telefone do stand.</span></div>
      <div><b>Logótipos e imagem</b><span>Os ficheiros e a autorização para os usar.</span></div>
    </div>
    <h2 class="h2 wide" style="margin-top:clamp(64px,9vw,110px)">Investimento.</h2>
    <div class="inv">
      <div><span>Fase 1 · dezembro e janeiro</span><b>Sem custos</b><p>Período de teste, com gravação a 22 de dezembro.</p></div>
      <div><span>Fase 2 · a partir de fevereiro</span><b>Proposta na 1.ª semana de fevereiro</b><p>Apresentada com os números reais do teste. Valores sempre + IVA.</p></div>
    </div>
  </div>
</section>

<section class="cta">
  <div class="wrap"><h2 class="h2 wide">Começamos esta semana?</h2>
    <p class="lead" style="color:var(--carvao)">Se houver carro disponível, o test drive fica gravado já na quarta-feira, no dia da reunião.</p>
    <div class="row"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Combinar por WhatsApp</a><a class="btn btn-line" href="tel:+351912988971">Ligar +351 912 988 971</a><a class="btn btn-line" href="mailto:freireneto@me.com">freireneto@me.com</a></div>
    <p class="sub">Fala diretamente com o Freire Neto. Resposta no próprio dia.</p>
    <p class="on"><i></i>Freire Neto · Motores e Ação · Usina Vídeos</p>
    <p class="note" style="color:#4A3A10">Não prometemos vendas nem resultados: o relatório mostra os números reais do período de teste. O conteúdo pago é identificado como tal. Fotografias dos modelos: Volkswagen/Divulgação. Dados dos canais da EMAC consultados a 16 de dezembro de 2026.</p></div>
</section>

<footer><div class="wrap"><a href="/"><img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos"></a><span class="ass">Atitude fala mais alto. Freire Neto · Motores e Ação desde 2002</span></div></footer>
<script>
(function(){{var t=document.getElementById('tc'),f=0,r=matchMedia('(prefers-reduced-motion: reduce)').matches;if(t&&!r)setInterval(function(){{f++;var s=Math.floor(f/25),p=function(n){{return('0'+n).slice(-2)}};t.textContent='00:'+p(Math.floor(s/60))+':'+p(s%60)+':'+p(f%25)}},40);}})();
</script>
</body>
</html>
'''

if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(HTML)
    print('ok', OUT, len(HTML) // 1024, 'KB')
