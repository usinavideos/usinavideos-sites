#!/usr/bin/env python3
"""Proposta para a AD Naval Remo (basquetebol sénior, CN2): gestão de redes + 2 jogos filmados por mês.

Mesmo visual das propostas do Tiago e do Celso (proposta_v2.CSS). Gera /proposta/naval-basket/ (noindex).
Uso: python3 _tools/proposta_naval.py && python3 _tools/tracking.py proposta/naval-basket/index.html
Dados: FPB (resultados 2026/27), Instagram @navalbasket e @remo_naval, navalremo.pt (consultados a 8/12/2026).
Preço definido pelo Freire: 250 €/mês + IVA, tudo incluído (página no Norte Basket incluída).
13/12/2026: atualizada com o modelo MatchBall × Usina (proposta do João Silva): Plano 1 conteúdos 250 € + IVA;
Plano 2 = Plano 1 + ativação comercial com a MatchBall e 40% dos novos patrocínios (60% para o clube). Arranque a 17/01/2027.
"""
import html, os, sys
import urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proposta import CAL
VALIDADE = '15 de janeiro de 2027'
from proposta_v2 import CSS, PROVAS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'naval-basket'
e = lambda s: html.escape(str(s), quote=True)
WA = 'https://wa.me/351912988971?text=' + up.quote('Olá Freire, vi a proposta MatchBall × Usina Vídeos para o Naval Basket e queremos avançar.')
IMG = '/cdjregio/img/'
HERO = IMG + 'taca-naval-24.jpg'
VID = '/nortebasket/video/'
PRECO = 250
TAB_GESTAO, TAB_JOGO = 100, 60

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
.lvid{position:relative;aspect-ratio:9/16;max-height:560px;background:#000;border-radius:6px;overflow:hidden}.lvid video{width:100%;height:100%;object-fit:cover;display:block}
.vids.n2{grid-template-columns:repeat(2,minmax(0,320px));justify-content:start}
.dark .ideias b{color:var(--carvao)}.dark h3{color:#fff}
.mock{background:#fff;border:2px solid var(--carvao);border-radius:10px;overflow:hidden;max-width:420px;width:100%;justify-self:end}
.mock .bar{display:flex;gap:6px;align-items:center;padding:10px 12px;background:var(--carvao);color:#fff;font-size:13px;font-weight:700}.mock .bar i{width:8px;height:8px;border-radius:50%;background:#fff;opacity:.5}.mock .bar span{margin-left:8px}
.mock img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.mk{padding:12px 16px;border-top:1px solid #E6E1DA}.mk small{display:block;font-size:12px;color:var(--cinza)}.mk b{font-size:16px}.mk.y{background:#F6E7B9}.mk.s{background:var(--carvao);color:#fff}.mk.s small{color:#ddd}
@media (max-width:860px){.mock{justify-self:start}}
.mbx div{background:#fff}
#feito .vids figcaption b{color:var(--carvao)}#feito .vids figcaption span{color:#4A4543}
.diag{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:34px}.diag div{background:#fff;border-radius:6px;padding:20px}.diag b{display:block;font-size:34px;line-height:1}.diag span{display:block;margin-top:8px;font-size:15px;color:#4A4543}
@media (max-width:860px){.diag{grid-template-columns:1fr 1fr}}
"""

FEITO = [('taca-naval-64-t.jpg', 'O marcador final', 'CD José Régio 64-69 Naval, Taça de Portugal, 29/11'),
         ('taca-naval-39-t.jpg', 'O jogo, lance a lance', '80 fotografias da partida em Vila do Conde'),
         ('taca-naval-65-t.jpg', 'Os jogadores', 'Retratos para redes, cartazes e patrocinadores')]

DIAG = [('323', 'seguidores no @navalbasket, com 16 publicações'),
        ('1 Reel', 'e chegou às 6 312 visualizações: o vídeo funciona'),
        ('0', 'canais de YouTube e páginas de basquetebol no site do clube'),
        ('15', 'patrocinadores nos cartazes, sem um espaço próprio')]

ACOES = [
    (IMG + 'taca-naval-21-t.jpg', '2 jogos filmados por mês', 'Incluídos', 'um em casa, na Figueira, e outro fora, no Norte · deslocações incluídas',
     ['No jogo em casa gravamos também o perfil e a análise: tudo no mesmo dia',
      'O jogo fora é escolhido entre os mais perto: Vale de Cambra, Paços de Brandão, Oliveira de Azeméis',
      'Vídeo de melhores momentos de cada jogo, com legendas e marcador',
      'Fotografias para o pós-jogo e para os patrocinadores']),
    (IMG + 'taca-naval-43-t.jpg', 'Reels e YouTube', 'Incluídos', '6 a 8 Reels por mês',
     ['3 a 4 Reels por jogo: cestos, jogador em destaque, ambiente e bancada',
      'Canal de YouTube do Naval Basket, criado e alimentado com os melhores momentos',
      'Partilha no Norte Basket, o site de basquetebol da Usina']),
    (IMG + 'taca-naval-65-t.jpg', 'Perfil de jogador e análise', 'Incluídos', 'gravados no dia do jogo em casa',
     ['1 perfil de jogador por mês: entrevista, jogadas e retrato, em vídeo e carrossel',
      '1 vídeo de análise por mês com o treinador Jorge Dias: o jogo, a equipa, o que vem aí',
      'Conteúdo que os atletas partilham e que mostra o projeto por dentro']),
    (IMG + 'taca-naval-51-t.jpg', 'Gestão do Instagram e do Facebook', 'Incluída', 'agendamento e respostas',
     ['Cartaz de dia de jogo, resultado final e jogador do mês',
      'Carrossel mensal com os patrocinadores e o logótipo deles no fim dos vídeos',
      'Publicações agendadas nos melhores horários, com colaboração dos atletas']),
    (IMG + 'taca-naval-75-t.jpg', 'Relatório mensal', 'Incluído', 'para a direção e os patrocinadores',
     ['Seguidores, alcance, visualizações e o conteúdo que mais resultou',
      'Um resumo simples para mostrar aos patrocinadores o retorno do apoio']),
]

PATRO = [('Visibilidade', 'Logótipos que se veem', 'Cartão dos patrocinadores no fim de cada vídeo e um carrossel mensal só para eles.'),
         ('Prova', 'Números para mostrar', 'O relatório mensal diz quantas pessoas viram os conteúdos. Ajuda a renovar e a angariar apoios.'),
         ('Cidade', 'A Figueira volta ao basquetebol', 'Os vídeos levam o pavilhão Joaquim de Carvalho às redes e trazem público aos jogos.'),
         ('Atletas', 'Jogadores com montra', 'Melhores momentos e retratos que os atletas partilham e que valorizam o projeto.')]

OPC = [('Entrevistas extra', '+20€ cada', 'Mais um jogador ou o treinador depois do jogo, com legendas em português e inglês.'),
       ('Anúncios', '25€ por semana', 'Para encher o pavilhão nos jogos grandes. Pagos por vós diretamente à Meta.'),
       ('Formação', 'Mais tarde', 'Quando avançarem as camadas jovens, com autorização dos pais para imagens de menores.')]

NIVEIS = [('Todos os patrocinadores', 'Incluído', 'Cartão com os logótipos no fim de cada vídeo e um carrossel mensal só para eles.'),
         ('Patrocinador principal', '50€ / mês', 'Assinatura em todos os vídeos («apresentado por…») e indicação nos Reels, carrosséis e publicações. Um por época.'),
         ('Patrocinador de rubrica', '25€ / mês', 'Dá o nome a uma rubrica: melhores momentos, jogador do mês, cesto da semana ou análise do treinador.'),
         ('Quem paga', 'O patrocinador', 'Estes valores são pagos pelos patrocinadores, não pelo clube. No Plano 2, os novos patrocínios angariados por nós dividem-se 60% para o clube e 40% para a MatchBall e a Usina.')]
MB = [('MatchBall', 'Abre portas e angaria', 'Identifica patrocinadores e parceiros, prepara propostas e apresentações de patrocínio e fala com as empresas.'),
      ('Usina Vídeos', 'Produz e comunica', 'Filma os jogos, faz os Reels, o YouTube, a página e a gestão das redes, e cria os conteúdos para cada patrocinador.'),
      ('Patrocínios atuais', '100% para o clube', 'Os patrocínios que o Naval já tem, ou que consiga por outras vias, ficam inteiros para o clube.'),
      ('Novos patrocínios', '60% clube · 40% nós', 'Só os patrocínios angariados pelo nosso trabalho pagam comissão. Exemplo: 10 000 € novos = 6 000 € para o clube e 4 000 € para a MatchBall e a Usina.')]
PAG = ['Resultado do último jogo e próximo jogo, com hora e pavilhão',
       'Melhores momentos, Reels e entrevistas em vídeo',
       'Notícias de cada jornada e da Taça de Portugal',
       'Opinião: a análise do treinador e crónicas da época',
       'Plantel com perfis dos jogadores e classificação',
       'Patrocinadores com logótipo e ligação para o site de cada um']
PEDIR = ['Acesso ao Instagram @navalbasket e à página de Facebook (ou adicionar a Usina como colaboradora)',
         'Os logótipos dos patrocinadores em boa qualidade',
         'O plantel com números e posições, e quem é o contacto do clube para cada jogo',
         'A confirmação até sexta-feira, 15 de janeiro, para filmarmos já o jogo de domingo, 17',
         'No Plano 2: a lista dos patrocinadores atuais, para distinguir os novos',
         'Autorização do pavilhão para filmar, quando for preciso']

PROX = [('Domingo, 17 jan · 17h00', 'Naval × FC Porto B', 'Arranque: a desforra da única derrota na CN2, em casa. Jogo, perfil de jogador e análise com o Jorge Dias, na Escola Secundária Joaquim de Carvalho.'),
        ('Janeiro', 'Ativação comercial (Plano 2)', 'A MatchBall faz a lista de empresas a contactar e prepara a apresentação de patrocínio do Naval.')]


def li(xs):
    return ''.join(f'<li>{e(x)}</li>' for x in xs)


def build():
    feito = ''.join(f'<div><figure><img src="{IMG}{im}" alt="{e(t)}, CD José Régio × Naval" loading="lazy"></figure><h3>{e(t)}</h3><p>{e(d)}</p></div>' for im, t, d in FEITO)
    diag = ''.join(f'<div><b>{e(n)}</b><span>{e(t)}</span></div>' for n, t in DIAG)
    acoes = ''.join(f'<div class="shot"><img src="{im}" alt="" loading="lazy"><div><h3>{e(n)}</h3><div class="pr">{e(p)}</div><div class="tb">{e(tb)}</div></div><ul>{li(items)}</ul></div>' for im, n, p, tb, items in ACOES)
    mb = ''.join(f'<div><span>{e(k)}</span><b>{e(n)}</b><em>{e(d)}</em></div>' for k, n, d in MB)
    niveis = ''.join(f'<div><span>{e(k)}</span><b>{e(n)}</b><em>{e(d)}</em></div>' for k, n, d in NIVEIS)
    patro = ''.join(f'<div><span>{e(k)}</span><b>{e(n)}</b><em>{e(d)}</em></div>' for k, n, d in PATRO)
    opc = ''.join(f'<div><span>{e(k)}</span><b>{e(n)}</b><em>{e(d)}</em></div>' for k, n, d in OPC)
    prox = ''.join(f'<div class="step"><h3>{e(t)}</h3><p><b>{e(j)}</b><br>{e(l)}</p></div>' for t, j, l in PROX)
    provas = ''.join(f'<a href="{u}"><img src="{im}" alt="{e(t)}" loading="lazy"><span>{e(t)}</span></a>' for im, t, u in PROVAS)
    vids = ''.join(f'<figure><div class="lvid"><video src="{VID}{v}" poster="{VID}{p}" controls preload="none" playsinline></video></div><figcaption><b>{e(t)}</b><span>{e(d)}</span></figcaption></figure>'
                   for v, p, t, d in [('taca-cdjr-naval-lance1-1080.mp4', 'taca-cdjr-naval-lance1.jpg', 'Lance do jogo', 'Taça de Portugal · edição Usina'),
                                      ('taca-cdjr-naval-lance2-1080.mp4', 'taca-cdjr-naval-lance2.jpg', 'Outro lance', 'Pronto para Reel e YouTube Shorts')])
    tabela = TAB_GESTAO + 2 * TAB_JOGO + 160 + 100
    return f"""<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proposta MatchBall × Usina Vídeos para o Naval Basket</title>
<meta name="description" content="Proposta da MatchBall e da Usina Vídeos para o basquetebol da AD Naval Remo: conteúdos, gestão das redes e angariação de novos patrocinadores, a partir de {PRECO}€ + IVA por mês.">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="Proposta MatchBall × Usina Vídeos para o Naval Basket"><meta property="og:description" content="2 jogos filmados por mês, perfil de jogador, análise com o treinador, Reels, YouTube e gestão das redes: {PRECO}€ + IVA por mês, tudo incluído.">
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
  <div class="links"><a href="#feito">Já filmámos</a><a href="#hoje">Hoje</a><a href="#plano">Plano 1</a><a href="#matchball">Plano 2</a><a href="#patrocinadores">Patrocinadores</a><a href="#pagina">A página</a></div>
  <a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Aceitar a proposta</a>
</nav>

<header class="hero">
  <div class="vf">
    <img src="{HERO}" alt="Jogadores do Naval celebram a vitória na Taça de Portugal em Vila do Conde, fotografados pela Usina Vídeos" fetchpriority="high">
    <div class="ui" aria-hidden="true"><span class="c tl"></span><span class="c tr"></span><span class="c bl"></span><span class="c br"></span><span class="rec"><i></i>REC</span><span class="tc" id="tc">00:00:00:00</span><span class="loc">Vila do Conde · Taça de Portugal · fotografia Usina</span></div>
    <div class="copy">
      <p class="para">MatchBall × Usina Vídeos · Proposta para a AD Naval Remo · Basquetebol sénior</p>
      <h1 class="wide">A Naval voltou ao campo. Agora, a Figueira vai ver.</h1>
      <p class="in">Filmamos 2 jogos por mês, um em casa e um fora, fazemos 1 perfil de jogador e 1 análise com o treinador, transformamos tudo em Reels e vídeos para o YouTube e tratamos do Instagram, do Facebook e de uma página do Naval Basket. Tudo incluído, deslocações também, por {PRECO}€ + IVA por mês.</p>
      <div class="acts"><a class="btn btn-y" href="#plano">Ver a proposta</a><a class="btn btn-line" href="#feito">Ver o que já filmámos</a></div>
      <p class="sub">Uma equipa nova, 7 vitórias em 8 jogos na CN2 e duas eliminatórias da Taça ganhas. Merece ser vista. Com a MatchBall, ajudamos também a angariar novos patrocinadores.</p>
    </div>
  </div>
</header>
<div class="trust"><div class="wrap"><span><b>Já filmámos</b> o Naval na Taça</span><span><b>Melhores momentos</b> e entrevistas de atletas em Portugal</span><span><b>Norte Basket</b>, o nosso site de basquetebol</span><span><b>Desde 2002</b> a fazer reportagem desportiva</span></div></div>

<section id="feito">
  <div class="wrap"><p class="kick">O que já fizemos convosco</p><h2 class="h2 wide">CD José Régio 64-69 Naval. Estávamos lá.</h2>
    <p class="lead">Na Taça de Portugal, a 29 de novembro, fotografámos e filmámos o jogo em Vila do Conde: 80 fotografias, lances em vídeo e a notícia no Norte Basket. É este o trabalho que propomos fazer todos os meses.</p>
    <div class="ims st">{feito}</div>
    <div class="vids n2">{vids}</div>
    <div class="more"><a class="btn btn-line" href="/nortebasket/noticias/taca-cdjregio-naval/">Ver a notícia no Norte Basket</a> <a class="btn btn-line" href="/nortebasket/galerias/cdjregio-naval-taca-2026/">Ver a galeria</a></div>
  </div>
</section>

<section id="hoje" style="background:var(--estudio)">
  <div class="wrap"><p class="kick">Como estão hoje as redes</p><h2 class="h2 wide">Bons cartazes, pouco vídeo.</h2>
    <p class="lead">Os cartazes de dia de jogo do @navalbasket estão bem feitos. O que falta é vídeo, e o único Reel que publicaram mostra o que ele vale. O site do clube não tem basquetebol e não há canal de YouTube.</p>
    <div class="diag">{diag}</div>
  </div>
</section>

<section id="plano" class="opt">
  <div class="wrap">
    <div class="opt-head">
      <div><p class="kick">Plano 1 · Conteúdos e redes · Naval Basket em campo</p><h2 class="h2 wide">Dois jogos, um jogador e o treinador, todos os meses.</h2>
        <p class="lead">Cada jogo filmado dá melhores momentos, Reels, fotografias e publicações para várias semanas. Todos os meses juntamos um perfil de jogador e uma análise com o treinador, a gestão das redes e o relatório para a direção e os patrocinadores.</p></div>
      <div class="price"><div class="tab">Preço de tabela <s>{tabela}€ + deslocações</s></div><b>{PRECO}€ <small>+ IVA / mês</small></b><span class="poup">Tudo incluído, com deslocações</span>
        <p>Pagamento no início de cada mês, a partir de janeiro. Compromisso até ao fim da 1.ª fase (abril) e da 2.ª fase, se o Naval se apurar.</p></div>
    </div>
    <div class="shots">{acoes}</div>
    <table><thead><tr><th>Incluído</th><th>Preço de tabela</th></tr></thead><tbody>
      <tr><td>Gestão do Instagram e do Facebook</td><td>{TAB_GESTAO}€ / mês</td></tr>
      <tr><td>2 jogos filmados, com melhores momentos <small style="color:var(--cinza)">(2 × {TAB_JOGO}€)</small></td><td>{2 * TAB_JOGO}€ / mês</td></tr>
      <tr><td>1 perfil de jogador e 1 análise com o treinador <small style="color:var(--cinza)">(2 × 80€)</small></td><td>160€ / mês</td></tr>
      <tr><td>Deslocações à Figueira da Foz e aos jogos fora</td><td>à parte</td></tr>
      <tr><td>Reels, canal de YouTube e relatório</td><td>incluídos</td></tr>
      <tr><td>Página do Naval Basket no Norte Basket, criada e atualizada por nós</td><td>100€</td></tr>
      <tr class="hl"><td>Naval Basket em campo</td><td>{PRECO}€ + IVA / mês, tudo incluído</td></tr>
</tbody></table>
    <p class="note">Para comparar: em Portugal, a gestão de redes sociais custa em média cerca de 250€ por mês só com publicações (Zaask), sem jogos filmados, vídeo nem deslocações. Valores acrescidos de IVA. Os conteúdos aumentam a visibilidade do clube e dos patrocinadores; não prometemos números de seguidores nem resultados comerciais.</p>
    <div class="more"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Aceitar por WhatsApp</a></div>
  </div>
</section>

<section id="matchball" style="background:var(--estudio)">
  <div class="wrap"><p class="kick">Plano 2 · Marketing, gestão digital e ativação de marca</p><h2 class="h2 wide">Tudo do Plano 1, e novos patrocinadores.</h2>
    <p class="lead">Com a MatchBall, juntamos uma componente comercial: identificar empresas, preparar propostas de patrocínio, falar com elas e criar conteúdos para valorizar cada marca. O clube paga o mesmo valor mensal e só há comissão sobre os patrocínios novos que trouxermos.</p>
    <div class="price" style="max-width:520px;margin:28px 0"><div class="tab">Plano 2</div><b>{PRECO}€ <small>+ IVA / mês</small></b><span class="poup">+ 40% dos novos patrocínios angariados</span>
      <p>Os patrocínios que o clube já tem continuam 100% do clube.</p></div>
    <div class="ideias mbx">{mb}</div>
    <p class="note">Exemplo ilustrativo: não prometemos valores de patrocínio. As condições de atribuição dos patrocínios e de pagamento da comissão ficam formalizadas por escrito entre o clube, a MatchBall e a Usina Vídeos. Valores sem IVA.</p>
  </div>
</section>

<section id="patrocinadores" class="dark">
  <div class="wrap"><p class="kick">Para os patrocinadores</p><h2 class="h2 wide">Quem apoia o Naval passa a aparecer.</h2>
    <p class="lead">Os cartazes de jogo já mostram cerca de 15 apoios. Com vídeo e relatório mensal, cada patrocinador vê onde aparece e quantas pessoas o viram.</p>
    <div class="ideias">{patro}</div>
    <h3 style="margin:48px 0 0;font-size:clamp(22px,2.6vw,30px)">Patrocínio dos conteúdos</h3>
    <p class="lead">Os vídeos e as publicações podem levar a assinatura de um patrocinador. É receita nova para o clube, sem custo para ele.</p>
    <div class="ideias">{niveis}</div></div>
</section>
<section id="pagina">
  <div class="wrap dep">
    <div><p class="kick">Incluída · A página do Naval Basket</p><h2 class="h2 wide">Tudo o que acontece, num só endereço.</h2>
      <p class="lead">Uma página própria, ao estilo de um blog, com os conteúdos que fazemos todos os meses. Serve para os adeptos, para os atletas e para mostrar aos patrocinadores.</p>
      <ul>{li(PAG)}</ul>
      <p class="note">Incluída na proposta. Fica no Norte Basket, o nosso site de basquetebol, onde os jogos do Naval já são notícia, com um endereço próprio para partilhar.</p></div>
    <div class="mock" aria-hidden="true"><div class="bar"><i></i><i></i><i></i><span>Naval Basket</span></div>
      <div class="mk"><small>Último jogo · CN2</small><b>Campinho 73-77 Naval</b></div>
      <div class="mk y"><small>Próximo jogo · Dom 17 jan · 17h00</small><b>Naval × FC Porto B</b></div>
      <img src="{IMG}taca-naval-43-t.jpg" alt="">
      <div class="mk"><small>Notícia</small><b>Naval vence em Vila do Conde e segue na Taça</b></div>
      <div class="mk"><small>Opinião · Jorge Dias</small><b>«O que mudou desde o FC Porto B»</b></div>
      <div class="mk s"><small>Melhores momentos apresentados por</small><b>O seu patrocinador</b></div></div>
  </div>
</section>

<section style="background:#fff">
  <div class="wrap"><p class="kick">Opcionais</p><h2 class="h2 wide">Para quando fizer sentido.</h2>
    <div class="ideias" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">{opc}</div></div>
</section>

<section id="trabalhos" class="dark">
  <div class="wrap"><p class="kick">O nosso trabalho</p><h2 class="h2 wide">Outros projetos da Usina.</h2>
    <div class="grid">{provas}</div>
    <div class="more"><a class="btn btn-line" href="/portefolio/">Ver o portefólio completo</a> <a class="btn btn-line" href="/nortebasket/">Ver o Norte Basket</a></div></div>
</section>

<section class="dark">
  <div class="wrap"><p class="kick">Como arrancamos</p><h2 class="h2 wide">Os próximos jogos já podem entrar.</h2>
    <div class="steps">{prox}
      <div class="step"><h3>Depois</h3><p>A partir de fevereiro, 1 jogo em casa e 1 fora por mês, por exemplo Naval × Sanjoanense B (21/2) e GRIB × Naval (27/2). Datas acertadas convosco.</p></div></div>
    <div class="leads"><h3>O que precisamos do clube.</h3>
      <ul>{li(PEDIR)}</ul></div>
  </div>
</section>

<section class="cta">
  <div class="wrap"><h2 class="h2 wide">Começamos no domingo, 17 de janeiro?</h2>
    <p class="lead" style="color:var(--carvao)">Responda por WhatsApp ou e-mail. Valores válidos até {VALIDADE}.</p>
    <div class="row"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Aceitar por WhatsApp</a><a class="btn btn-line" href="{CAL}" target="_blank" rel="noopener">Marcar uma conversa</a><a class="btn btn-line" href="mailto:freireneto@me.com">freireneto@me.com</a></div>
    <p class="on"><i></i>Freire Neto · Usina Vídeos · +351 912 988 971 · com João Silva · MatchBall</p></div>
</section>

<footer><div class="wrap"><a href="/"><img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos"></a><span>MatchBall × Usina Vídeos · A sua exigência, a nossa assinatura. · © Usina Vídeos</span></div></footer>
<script>
(function(){{var t=document.getElementById('tc'),f=0,r=matchMedia('(prefers-reduced-motion: reduce)').matches;if(t&&!r)setInterval(function(){{f++;var s=Math.floor(f/25),p=function(n){{return('0'+n).slice(-2)}};t.textContent='00:'+p(Math.floor(s/60))+':'+p(s%60)+':'+p(f%25)}},40);}})();
</script>
</body>
</html>
"""


if __name__ == '__main__':
    d = os.path.join(ROOT, 'proposta', SLUG)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, 'index.html')
    open(p, 'w').write(build())
    print('ok', p)
