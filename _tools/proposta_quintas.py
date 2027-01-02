#!/usr/bin/env python3
"""Proposta para três projetos de turismo no distrito de Aveiro (pedido Zaask, jan. 2027). noindex.
Uso: python3 _tools/proposta_quintas.py && python3 _tools/tracking.py proposta/quintas-aveiro/index.html"""
import os, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proposta_v2 import CSS, ROOT, e, li
from proposta import VIDEOS, CAL

WA = 'https://wa.me/351912988971?text=' + up.quote('Olá Freire, vi a proposta para os três projetos e quero falar consigo.')
HERO = '/img/blog/folgosa-bastidores-usina.jpg'

PROJ = [
    ('Quinta de cavalos', 'O dia a dia dos animais e de quem os trata.', [
        ('Manhã na cavalariça', 'O primeiro trato do dia, com som real e sem locução.'),
        ('Conheça cada cavalo', 'Nome, idade e feitio. Um cavalo por vídeo, contado por quem o monta.'),
        ('A primeira aula', 'Uma pessoa que nunca montou, do capacete à primeira volta.'),
        ('O que levar vestido', 'Dúvidas de quem quer marcar, respondidas em 30 segundos.'),
        ('Ferrador e veterinário', 'Os cuidados que o público não costuma ver.')],
     'Gravamos à distância certa, sem flash e com o drone longe dos animais.'),
    ('Alojamento local', 'A estadia vista por quem chega.', [
        ('Da porta à varanda', 'A casa percorrida num só plano, com luz natural.'),
        ('48 horas aqui perto', 'Onde comer, caminhar e dar um mergulho, com tempos de carro.'),
        ('A casa pronta', 'Camas, cozinha e pormenores, minutos antes de o hóspede chegar.'),
        ('Um dia de chuva', 'O que fazer quando o tempo não ajuda. Útil todo o inverno.'),
        ('Perguntas de quem reserva', 'Estacionamento, crianças, animais, horários.')],
     'Entregamos também fotografias para as plataformas de reserva. O número de registo vai sempre nos anúncios.'),
    ('Quinta de vinhos', 'Um ano de vinha, mês a mês.', [
        ('A poda', 'Está a acontecer agora. Mãos, tesoura e a explicação de quem poda.'),
        ('Do cacho ao copo', 'Uma série curta que acompanha a vinha até à vindima.'),
        ('Um vinho, um prato', 'Cozinha da região e a garrafa certa.'),
        ('Visita com prova', 'O percurso do visitante, da entrada à última prova.'),
        ('Quem faz o vinho', 'Retrato de quem decide a data da vindima.')],
     'Comunicação só para maiores de 18 anos e sempre com apelo ao consumo responsável.')]

MES = [('Semana 1', 'Visita e primeiras gravações', 'Conhecemos os três sítios, fechamos as metas do mês e filmamos o essencial de cada um.'),
       ('Semana 2', 'Perfis no ar', 'Capas, biografias, contactos e as três primeiras publicações de cada projeto.'),
       ('Semana 3', 'Segundo dia de gravação', 'Vídeos com pessoas da casa e as gravações dos dois projetos solidários.'),
       ('Semana 4', 'Campanhas e balanço', 'Primeiros anúncios com o orçamento que definir, relatório e metas do mês seguinte.')]

PEDIU = [('Estratégia e calendário', 'Calendário mensal por projeto, aprovado por si antes de publicarmos.'),
         ('Identidade visual e design', 'Capas, cores, letra e modelos de publicação para cada projeto.'),
         ('Fotografia e vídeo no local', 'Câmara, microfones, luz e drone nossos. Edição incluída.'),
         ('Gestão das redes', 'Facebook, Instagram, TikTok e LinkedIn, com publicação e respostas preparadas.'),
         ('Carro e autonomia', 'Deslocações incluídas no valor mensal para moradas no distrito de Aveiro.'),
         ('Metas mensais', 'Definidas consigo no início do mês e medidas no fim, com os números de cada rede.')]

PROVAS = [('/portefolio/img/p05-t.jpg', 'Monção e o rio Minho, com drone', '/cordiallevel/moncao/'),
          ('/portefolio/img/p17-t.jpg', 'Pátio de uma moradia nas Devesas, Gaia', '/portefolio/'),
          ('/portefolio/img/p09-t.jpg', 'Sala de uma moradia T4 na Foz do Douro', '/cordiallevel/casaraofoz/'),
          ('/portefolio/img/p01-t.jpg', 'Condomínio Coral, Foz do Douro', '/t4coral/'),
          ('/img/blog/folgosa-patio-t.jpg', 'Pátio de uma moradia em Folgosa, Maia', '/blog/moradia-t3-folgosa-maia-condominio-piscina-tenis-spa/'),
          ('/portefolio/img/p22-t.jpg', 'CD José Régio, Vila do Conde', '/cdjregio/')]

FAQ = [('Quem vai às quintas?', 'O Freire Neto grava e fotografa. A Sandra Freire edita e trata das publicações.'),
       ('Tenho de aparecer nos vídeos?', 'Não. Preferimos mostrar quem trabalha em cada sítio, só com o acordo de cada pessoa.'),
       ('Quem paga os anúncios?', 'A Matilde, diretamente às plataformas e em contas suas. Nós criamos e acompanhamos as campanhas, sem margem sobre o valor.'),
       ('De quem são as imagens?', 'Suas, para usar nas redes, no site e nas plataformas de reserva.'),
       ('E se eu quiser começar só com um projeto?', 'Pode. Começa pela opção de um projeto e junta os outros quando quiser.')]

X = """
.copy h1{font-size:clamp(34px,5.2vw,76px);max-width:17ch}
.vf>img{object-position:60% 30%}
@media(min-width:801px){.vf::after{background:linear-gradient(90deg,rgba(33,30,31,.86) 0,rgba(33,30,31,.62) 45%,rgba(33,30,31,.08) 78%)}}
.pj{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:clamp(20px,5vw,72px);padding:44px 0;border-top:2px solid var(--carvao)}
.pj h3{font-size:clamp(26px,3vw,38px);margin:0 0 10px}.pj .d{margin:0;color:#4A4543;font-size:18px}.pj .nt{margin:18px 0 0;font-size:15px;color:#4A4543;border-top:1px solid var(--linha);padding-top:14px}
.pj dl{margin:0}.pj dl div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:6px 24px;padding:14px 0;border-bottom:1px solid var(--linha)}.pj dl div:first-child{padding-top:0}
.pj dt{font-weight:700;font-size:18px;line-height:1.3}.pj dd{margin:0;color:#4A4543}
.ped{display:grid;grid-template-columns:1fr 1fr;gap:0 clamp(28px,5vw,80px);margin-top:36px}.ped div{padding:18px 0;border-top:1px solid var(--linha)}.ped b{display:block;font-size:19px}.ped span{color:#4A4543}
.sol{margin-top:48px;display:grid;grid-template-columns:1fr 1.5fr;gap:16px clamp(28px,5vw,72px);background:#fff;padding:clamp(24px,4vw,44px);border-radius:4px}.sol h3{margin:0;font-size:clamp(24px,2.6vw,32px)}.sol p{margin:0}
.ops{display:grid;grid-template-columns:1.35fr 1fr;gap:28px;margin-top:40px;align-items:start}
.op{border:1.5px solid var(--linha);border-radius:4px;padding:clamp(22px,3vw,36px)}.op.m{border:2px solid var(--carvao);background:var(--estudio)}
.op h3{margin:0 0 6px;font-size:24px}.op .v{font-size:clamp(40px,4.6vw,62px);font-stretch:125%;font-weight:800;line-height:1;margin:16px 0 4px;font-variant-numeric:tabular-nums lining-nums}.op .v small{font-size:17px;font-stretch:100%;font-weight:600}
.op ul{margin:20px 0 24px;padding-left:18px}.op li{margin:7px 0}.op .s{font-size:15px;color:#4A4543;margin:0}
.eq{display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:center}.eq img{width:112px;height:112px;border-radius:50%;object-fit:cover}.eq h3{margin:0 0 4px;font-size:22px}.eq p{margin:0;color:#4A4543}
.eqs{display:grid;grid-template-columns:1fr 1fr;gap:28px clamp(28px,5vw,72px);margin-top:36px}
.fq details{border-top:1px solid var(--linha);padding:18px 0}.fq summary{cursor:pointer;font-weight:700;font-size:19px}.fq p{margin:10px 0 0;max-width:65ch;color:#4A4543}
h1,h2,h3{text-wrap:balance}p,dd,li{text-wrap:pretty}
@media(max-width:800px){.pj,.ped,.sol,.ops,.eqs{grid-template-columns:minmax(0,1fr)}.pj dl div{grid-template-columns:minmax(0,1fr)}.vf>img{object-position:72% 0}.copy h1{font-size:34px}.eq img{width:84px;height:84px}}
"""


def pagina():
    pj = ''.join(f'<div class="pj"><div><h3>{e(n)}</h3><p class="d">{e(d)}</p><p class="nt">{e(nt)}</p></div><dl>' + ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in xs) + '</dl></div>' for n, d, xs, nt in PROJ)
    ped = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in PEDIU)
    mes = ''.join(f'<div class="step"><h3>{e(a)}: {e(b[0].lower() + b[1:])}</h3><p>{e(c)}</p></div>' for a, b, c in MES)
    pr = ''.join(f'<a href="{u}" target="_blank" rel="noopener"><img src="{i}" alt="{e(t)}" loading="lazy"><span>{e(t)}</span></a>' for i, t, u in PROVAS)
    vd = ''.join(f'<figure><button class="yt" data-id="{v}" aria-label="Ver vídeo: {e(t)}"><img src="https://i.ytimg.com/vi/{v}/hqdefault.jpg" alt="" loading="lazy"><i></i></button><figcaption><b>{e(t)}</b><span>{e(d)}</span></figcaption></figure>' for v, t, d in (VIDEOS[1], VIDEOS[0], VIDEOS[2]))
    fq = ''.join(f'<details><summary>{e(a)}</summary><p>{e(b)}</p></details>' for a, b in FAQ)
    op3 = li(['2 dias de gravação por mês, divididos pelos três sítios', '9 vídeos curtos por mês, 3 de cada projeto', '12 publicações com fotografia ou design, 4 de cada projeto', 'Gestão do Facebook, Instagram, TikTok e LinkedIn', 'Campanhas pagas, relatório e reunião mensal', 'Deslocações incluídas'])
    op1 = li(['1 dia de gravação por mês', '4 vídeos curtos e 4 publicações', 'Gestão das redes desse projeto', 'Campanhas pagas e relatório mensal', 'Deslocações incluídas'])
    return f'''<!doctype html>
<html lang="pt-PT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proposta para a Matilde · três projetos em Aveiro · Usina Vídeos</title>
<meta name="description" content="Ideias e proposta da Usina Vídeos para uma quinta de cavalos, um alojamento local e uma quinta de vinhos no distrito de Aveiro.">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="Ideias para a quinta de cavalos, o alojamento e os vinhos"><meta property="og:description" content="Proposta da Usina Vídeos: vídeo, fotografia e redes sociais.">
<meta property="og:image" content="https://usinavideos.pt{HERO}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#211E1F">
<link rel="icon" href="/img/logo/usina-simbolo.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/logo/usina-simbolo-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&display=swap" rel="stylesheet"><link rel="preload" as="image" href="{HERO}">
<style>{CSS}{X}</style></head><body>
<nav class="nav" aria-label="Menu"><a href="#topo" aria-label="Topo da proposta"><img src="/img/logo/usina-horizontal.svg" alt="Usina Vídeos"></a>
<div class="links"><a href="#ideias">Ideias</a><a href="#mes">Primeiro mês</a><a href="#opcoes">Opções</a><a href="#trabalhos">Trabalhos</a></div>
<a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Falar com o Freire</a></nav>
<header class="hero" id="topo"><div class="vf"><img src="{HERO}" alt="Freire Neto a filmar no exterior, em Folgosa, na Maia" fetchpriority="high">
<div class="ui" aria-hidden="true"><span class="c tl"></span><span class="c tr"></span><span class="c bl"></span><span class="c br"></span><span class="rec"><i></i>REC</span><span class="tc" id="tc">00:00:00:00</span></div>
<div class="copy"><p class="para">Proposta para a Matilde · distrito de Aveiro</p><h1 class="wide">Vídeo, fotografia e redes para os seus três projetos.</h1>
<p class="in">Cavalos, alojamento e vinhos: 15 ideias prontas a gravar, um plano para o primeiro mês e duas formas de começar. Vamos aos locais com o nosso equipamento e publicamos por si.</p>
<div class="acts"><a class="btn btn-y" href="{WA}" target="_blank" rel="noopener">Marcar uma conversa</a><a class="btn btn-line" href="#ideias">Ver as ideias</a></div></div></div></header>
<div class="trust"><div class="wrap"><span><b>Desde 2002</b> a fazer reportagem</span><span><b>48 h</b> fotografias · <b>72 h</b> vídeo</span><span><b>2 pessoas</b>: uma grava, outra edita</span><span><b>Equipamento e carro</b> próprios</span></div></div>

<section id="ideias"><div class="wrap"><h2 class="h2 wide">15 ideias para começar a gravar.</h2>
<p class="lead">São um ponto de partida, feito só com o que escreveu no pedido. Depois de conhecermos os sítios e as pessoas, escolhemos juntos as primeiras nove.</p><div style="margin-top:44px">{pj}</div>
<div class="sol"><h3>E os dois projetos solidários</h3><div><p>Na opção dos três projetos, juntamos a ONGD e o projeto solidário sem custo: um vídeo e duas publicações por mês para cada um, gravados nas mesmas deslocações.</p><p style="margin-top:12px">A ideia de partida é dar a palavra a quem ajuda e a quem é ajudado, só com autorização e sem expor ninguém.</p></div></div></div></section>

<section class="opt"><div class="wrap"><h2 class="h2 wide">O que pediu, ponto por ponto.</h2><div class="ped">{ped}</div></div></section>

<section id="mes" class="dark"><div class="wrap"><h2 class="h2 wide">O primeiro mês.</h2><p class="lead">No fim do mês, os três projetos têm perfis arranjados, conteúdo publicado e números para decidir o passo seguinte.</p><div class="steps">{mes}</div></div></section>

<section id="opcoes" class="opt"><div class="wrap"><h2 class="h2 wide">Duas formas de começar.</h2><div class="ops">
<div class="op m"><h3>Os três projetos</h3><p class="s">A que recomendamos: as gravações partilham viagens, e isso baixa o valor de cada projeto.</p><ul>{op3}<li><b>Os dois projetos solidários, sem custo</b></li></ul><a class="btn btn-y" href="{WA}" target="_blank" rel="noopener">Pedir o valor</a></div>
<div class="op"><h3>Um projeto</h3><p class="s">Para experimentar antes de juntar os outros.</p><ul>{op1}</ul><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">Começar por um</a></div></div>
<p class="note">Damos-lhe um valor mensal fechado depois da primeira conversa, quando soubermos as moradas e o que já existe em cada projeto. O investimento em anúncios é à parte e definido por si.</p></div></section>

<section id="trabalhos" class="dark"><div class="wrap"><h2 class="h2 wide">Trabalhos nossos.</h2><p class="lead">Casas, paisagem com drone e desporto. Toque numa imagem para ver o projeto.</p><div class="grid">{pr}</div><div class="vids">{vd}</div></div></section>

<section><div class="wrap"><h2 class="h2 wide">Quem vai trabalhar consigo.</h2><div class="eqs">
<div class="eq"><img src="/img/equipa/freire-neto-quadrado.jpg" alt="Freire Neto" loading="lazy" width="112" height="112"><div><h3>Freire Neto</h3><p>Jornalista. Grava, fotografa, entrevista e define a estratégia consigo.</p></div></div>
<div class="eq"><img src="/img/equipa/sandra-freire-quadrado.jpg" alt="Sandra Freire" loading="lazy" width="112" height="112"><div><h3>Sandra Freire</h3><p>Edita os vídeos e acompanha as publicações.</p></div></div></div>
<div class="fq" style="margin-top:64px"><h2 class="h2 wide" style="font-size:clamp(26px,3.2vw,40px)">Antes de decidir</h2>{fq}</div></div></section>

<section class="cta"><div class="wrap"><h2 class="h2 wide">Segunda ou sexta, Matilde?</h2><p class="lead" style="color:var(--carvao)">Podemos ir ter consigo na segunda-feira, 4 de janeiro, ou na sexta-feira, 8, à tarde. Se preferir, fazemos uma videochamada.</p>
<div class="row"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Falar por WhatsApp</a><a class="btn btn-line" href="{CAL}" target="_blank" rel="noopener">Marcar hora</a><a class="btn btn-line" href="tel:+351912988971">Ligar 912 988 971</a></div>
<p class="on">Freire Neto · freireneto@me.com</p><p class="note" style="color:#4A3A10">Drone sujeito ao tempo e às autorizações de voo. O relatório mensal mostra os números reais de cada rede; não prometemos vendas nem reservas.</p></div></section>
<footer><div class="wrap"><img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos"><span>A sua exigência, a nossa assinatura. · © Usina Vídeos</span></div></footer>
<script>(function(){{var t=document.getElementById('tc'),f=0;if(t&&!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(function(){{f++;var s=Math.floor(f/25),p=function(n){{return('0'+n).slice(-2)}};t.textContent='00:'+p(Math.floor(s/60))+':'+p(s%60)+':'+p(f%25)}},40)}})();
document.querySelectorAll('.yt').forEach(function(b){{b.addEventListener('click',function(){{var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1&rel=0';i.allow='autoplay; encrypted-media; fullscreen';i.allowFullscreen=true;i.title=b.getAttribute('aria-label');b.innerHTML='';b.appendChild(i)}},{{once:true}})}});</script>
</body></html>
'''


if __name__ == '__main__':
    d = os.path.join(ROOT, 'proposta', 'quintas-aveiro'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(pagina()); print('ok', d)
