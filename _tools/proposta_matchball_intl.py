#!/usr/bin/env python3
"""Proposta genérica MatchBall × Usina Vídeos para clubes de fora de Portugal (EN para EUA, ES para Espanha).

Modelo remoto: o clube envia as imagens dos jogos; a Usina edita e gere as redes à distância; a MatchBall angaria patrocínios.
Preços definidos pelo Freire (16/12/2026): EUA 350 USD/mês (+ impostos aplicáveis); Espanha 250 € + IVA/mês.
Plano 2: + 40% dos novos patrocínios angariados (60% clube). Genérica: o João Silva personaliza o nome do clube.
Gera /proposta/matchball-en/ e /proposta/matchball-es/ (noindex).
Uso: python3 _tools/proposta_matchball_intl.py && python3 _tools/tracking.py proposta/matchball-en/index.html proposta/matchball-es/index.html
"""
import html, os, sys
import urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proposta_v2 import CSS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = lambda s: html.escape(str(s), quote=True)
IMG = '/cdjregio/img/'
VID = '/nortebasket/video/'
HERO = IMG + 'taca-naval-24.jpg'

EXTRA = """
.copy h1{max-width:18ch}.copy .sub{font-size:14px;opacity:.85;margin:14px 0 0}
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:34px}.flow div{background:#fff;border-radius:6px;padding:22px}
.flow b{display:block;font-size:40px;line-height:1;color:var(--amarelo)}.flow h3{margin:10px 0 6px;font-size:20px}.flow p{margin:0;color:#4A4543;font-size:15px}
@media (max-width:860px){.flow{grid-template-columns:1fr 1fr}}@media (max-width:520px){.flow{grid-template-columns:1fr}}
.lvid{position:relative;aspect-ratio:9/16;max-height:560px;background:#000;border-radius:6px;overflow:hidden}.lvid video{width:100%;height:100%;object-fit:cover;display:block}
.lvid.h{aspect-ratio:16/9;max-height:none}
.vids.n3{grid-template-columns:repeat(3,minmax(0,1fr))}@media (max-width:860px){.vids.n3{grid-template-columns:1fr}}
.inc{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin-top:28px}
.inc div{background:#fff;border:1px solid var(--linha);border-radius:8px;padding:20px}.inc h3{margin:0 0 8px;font-size:19px}.inc ul{margin:0;padding-left:18px;color:#4A4543;font-size:15px}.inc li{margin:4px 0}
.mbx div{background:#fff}.dark .ideias b{color:var(--carvao)}
.dep{display:grid;grid-template-columns:1.3fr 1fr;gap:clamp(28px,5vw,80px);align-items:start}.dep ul{margin:18px 0 0;padding-left:18px;color:#4A4543}.dep li{margin:5px 0}@media (max-width:860px){.dep{grid-template-columns:1fr}}
.mock{background:#fff;border:2px solid var(--carvao);border-radius:10px;overflow:hidden;max-width:420px;width:100%;justify-self:end}.mock .bar{display:flex;gap:6px;align-items:center;padding:10px 12px;background:var(--carvao);color:#fff;font-size:13px;font-weight:700}.mock .bar i{width:8px;height:8px;border-radius:50%;background:#fff;opacity:.5}
.mock img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.mk{padding:12px 16px;border-top:1px solid #E6E1DA}.mk small{display:block;font-size:12px;color:var(--cinza)}.mk b{font-size:16px}.mk.y{background:#F6E7B9}.mk.s{background:var(--carvao);color:#fff}.mk.s small{color:#ddd}@media (max-width:860px){.mock{justify-self:start}}
.club{display:inline-block;border-bottom:3px solid var(--amarelo)}
.hero .vf>img{filter:brightness(.5) saturate(.9)}
#start .leads ul{font-size:16px}
"""

T = {
 'en': dict(
  lang='en', slug='matchball-en', cur_big='$350', cur_small='/ month', tax='plus applicable taxes',
  title='MatchBall × Usina Vídeos · Content, social media and sponsorship for basketball clubs',
  desc='A remote content and social media service for basketball clubs: game highlights, Reels, player stories, YouTube and sponsor activation, from $350 a month.',
  wa_msg='Hi Freire, I saw the MatchBall × Usina Vídeos proposal and I would like to know more.',
  nav=[('#how', 'How it works'), ('#plan1', 'Plan 1'), ('#plan2', 'Plan 2'), ('#sponsors', 'Sponsors'), ('#page', 'Club page'), ('#work', 'Our work')],
  accept='Talk to us', para='MatchBall × Usina Vídeos · Proposal for [Club name] · Basketball',
  h1='Your games, turned into content your fans and sponsors will see.',
  intro='You send us the game footage. We edit highlights, Reels, player stories and YouTube videos, run your Instagram and Facebook, and report to your board and sponsors every month. With MatchBall, we also help you find new sponsors.',
  b1='See the plans', b2='See our work',
  sub='Remote service: no travel costs, delivery within 72 hours of receiving the footage. Content in English.',
  trust=['<b>Basketball highlights</b> and player stories in Portugal', '<b>MatchBall</b> player representation and partnerships', '<b>Usina Vídeos</b> video production since 2002', '<b>Delivery</b> within 72 hours'],
  how_k='How it works', how_h='You film. We do the rest.',
  how_l='Most clubs already record their games: a fixed camera, a live stream or a phone on a tripod is enough. We turn that footage into a steady flow of content.',
  flow=[('1', 'You send the footage', 'Full game file or stream link, through Google Drive, Dropbox or WeTransfer.'),
        ('2', 'We edit in 72 hours', 'Highlights with score and captions, Reels, photos from the footage and a YouTube video.'),
        ('3', 'We publish', 'Scheduled posts on Instagram, Facebook and YouTube, in English, at the best times.'),
        ('4', 'We report', 'A monthly report with reach, views and the best content, for the board and the sponsors.')],
  p1_k='Plan 1 · Content and social media', p1_h='Two games, one player and the coach, every month.',
  p1_l='Each game gives highlights, Reels and posts for several weeks. Every month we add a player story, a coach analysis, social media management and a report.',
  p1_note='Monthly payment in advance. Minimum commitment: until the end of the season.',
  inc=[('2 games edited per month', ['Highlights video with score and captions', '3 to 4 Reels per game: baskets, player of the game, atmosphere', 'Photos taken from the footage for posts and sponsors']),
       ('Player story and coach analysis', ['1 player story per month: interview, plays and portrait (recorded by the club with our guide, or by video call)', '1 analysis video per month with the head coach, by video call']),
       ('Social media and YouTube', ['Instagram and Facebook management: game day, final score, player of the month', 'YouTube channel created and fed with highlights', '6 to 8 Reels per month']),
       ('Club hub and report', ['A club page with results, next games, videos and news', 'Monthly sponsor carousel and sponsor end card on every video', 'Monthly report for the board and sponsors'])],
  p2_k='Plan 2 · Marketing, digital management and brand activation', p2_h='Everything in Plan 1, plus new sponsors.',
  p2_l='MatchBall adds a commercial layer: finding companies, preparing sponsorship proposals, talking to them and creating content that gives each brand value. The club pays the same monthly fee; commission is only due on new sponsorships we bring in.',
  p2_tag='+ 40% of new sponsorships we bring in', p2_txt='Your current sponsors stay 100% with the club.',
  mb=[('MatchBall', 'Opens doors and sells', 'Finds sponsors and partners, prepares sponsorship decks and talks to the companies.'),
      ('Usina Vídeos', 'Produces and communicates', 'Edits the games, Reels, YouTube, the club page and social media, and creates content for each sponsor.'),
      ('Current sponsors', '100% for the club', 'Sponsors the club already has, or brings in by other means, stay entirely with the club.'),
      ('New sponsors', '60% club · 40% us', 'Only sponsorships brought in by our work pay commission. Example: $10,000 in new deals = $6,000 for the club and $4,000 for MatchBall and Usina.')],
  p2_note='Illustrative example: we do not promise sponsorship amounts. Terms are set out in writing between the club, MatchBall and Usina Vídeos.',
  work_k='Our work', work_h='Basketball we have already produced.',
  work_l='Player stories for MatchBall athletes and game coverage in Portugal, edited by Usina Vídeos.',
  vids=[('matchball-player-story-harrison-naval-reel.mp4', 'matchball-player-story-harrison-naval.jpg', 'Player story · Harrison', 'MatchBall × Usina'),
        ('matchball-player-story-montoya-naval-reel.mp4', 'matchball-player-story-montoya-naval.jpg', 'Player story · Montoya', 'MatchBall × Usina'),
        ('regio-aves-reel.mp4', 'regio-aves-reel.jpg', 'Game Reel', 'Highlights with score')],
  need_k='Getting started', need_h='What we need from the club.',
  need=['Access to the game footage (file or stream link) within 24 hours after each game', 'Access to Instagram and Facebook, or add Usina Vídeos as a collaborator', 'Sponsor logos in good quality', 'Roster with numbers and positions, and a club contact for each game', 'Consent for images of players, and parental consent for anyone under 18', 'For Plan 2: the list of current sponsors, to tell them apart from new ones'],
  cta_h='Shall we start with your next home game?', cta_l='Reply by WhatsApp or email. Prices valid until 31 March 2027.',
  cta_b1='Talk to us on WhatsApp', cta_b2='Email us',
  on='Freire Neto · Usina Vídeos · +351 912 988 971 · with João Silva · MatchBall',
  foot='MatchBall × Usina Vídeos · Your standard, our signature.',

  sp_k='For sponsors', sp_h='Whoever backs the club gets seen.',
  sp_l='With video and a monthly report, every sponsor sees where they appear and how many people saw them. That helps renew deals and win new ones.',
  sp=[('Visibility', 'Logos people actually see', 'Sponsor end card on every video and a monthly carousel just for them.'),
      ('Proof', 'Numbers to show', 'The monthly report shows how many people saw the content.'),
      ('Community', 'The town back in the stands', 'Highlights bring the gym to social media and bring fans to the games.'),
      ('Players', 'A showcase for athletes', 'Highlights and portraits the players share, which also helps recruiting.')],
  tiers_h='Sponsored content', tiers_l='Videos and posts can carry a sponsor signature. It is new revenue for the club, at no cost to the club.',
  tiers=[('All sponsors', 'Included', 'End card with logos on every video and a monthly sponsor carousel.'),
         ('Main sponsor', 'Price set with the club', '"Presented by" signature on every video, Reel and post. One per season.'),
         ('Segment sponsor', 'Price set with the club', 'Names one segment: highlights, player of the month, play of the week or the coach analysis.'),
         ('Who pays', 'The sponsor', 'These amounts are paid by sponsors, not by the club. In Plan 2, new sponsorships we bring in are split 60% club, 40% MatchBall and Usina.')],
  pg_k='Included · The club page', pg_h='Everything that happens, at one address.',
  pg_l='A page of its own, like a blog, with the content we make every month. For fans, players and sponsors.',
  pg=['Last result and next game, with time and venue', 'Highlights, Reels and video interviews', 'News from every game day', 'Coach analysis and season stories', 'Roster with player profiles and standings', 'Sponsors with logo and a link to their website'],
  pg_note='Included in the proposal, hosted by Usina Vídeos, with its own address to share.',
  mk=[('Last game', 'Home 78-71 Visitors'), ('Next game · Sat 7:00 pm', 'Your club vs Rival'), ('News', 'Big win at home, top of the table'), ('Coach analysis', '"What changed since last week"'), ('Highlights presented by', 'Your sponsor')],
  op_k='Optional', op_h='When it makes sense.',
  op=[('Extra interviews', 'On request', 'Another player or the coach after the game, with captions in English and Spanish.'),
      ('Paid ads', 'Budget paid to Meta', 'To fill the gym for big games. Paid by the club directly to Meta, with no margin for us.'),
      ('Youth teams', 'Later', 'When the club wants it, with parental consent for images of minors.')],
  steps_k='How we start', steps_h='Your next home game can be the first.',
  steps=[('Week 1', 'Kick-off call', 'We meet by video call, set up access and agree the games and the formats.'),
         ('Week 2', 'First game online', 'You send the footage, we deliver highlights, Reels and the first posts within 72 hours.'),
         ('Month 1', 'Sponsors (Plan 2)', 'MatchBall lists the companies to approach and prepares the club sponsorship deck.')],
  alt_hero='Basketball players celebrating a cup win, photographed by Usina Vídeos'),
 'es': dict(
  lang='es', slug='matchball-es', cur_big='250 €', cur_small='+ IVA / mes', tax='IVA no incluido',
  title='MatchBall × Usina Vídeos · Contenido, redes sociales y patrocinio para clubes de baloncesto',
  desc='Servicio a distancia de contenido y redes sociales para clubes de baloncesto: resúmenes, Reels, historias de jugadores, YouTube y activación de patrocinadores, desde 250 € + IVA al mes.',
  wa_msg='Hola Freire, he visto la propuesta MatchBall × Usina Vídeos y me gustaría saber más.',
  nav=[('#how', 'Cómo funciona'), ('#plan1', 'Plan 1'), ('#plan2', 'Plan 2'), ('#sponsors', 'Patrocinadores'), ('#page', 'Página del club'), ('#work', 'Trabajos')],
  accept='Hablemos', para='MatchBall × Usina Vídeos · Propuesta para [Nombre del club] · Baloncesto',
  h1='Tus partidos, convertidos en contenido que ven tus aficionados y tus patrocinadores.',
  intro='Nos envías las imágenes del partido. Editamos resúmenes, Reels, historias de jugadores y vídeos para YouTube, gestionamos Instagram y Facebook e informamos cada mes a la directiva y a los patrocinadores. Con MatchBall, también te ayudamos a conseguir nuevos patrocinadores.',
  b1='Ver los planes', b2='Ver nuestro trabajo',
  sub='Servicio a distancia: sin gastos de desplazamiento, entrega en 72 horas desde que recibimos las imágenes. Contenido en español.',
  trust=['<b>Resúmenes de baloncesto</b> e historias de jugadores en Portugal', '<b>MatchBall</b> representación de jugadores y alianzas', '<b>Usina Vídeos</b> producción de vídeo desde 2002', '<b>Entrega</b> en 72 horas'],
  how_k='Cómo funciona', how_h='Vosotros grabáis. Nosotros hacemos el resto.',
  how_l='La mayoría de los clubes ya graba sus partidos: basta una cámara fija, una retransmisión o un móvil en un trípode. Convertimos esas imágenes en contenido constante.',
  flow=[('1', 'Nos enviáis las imágenes', 'El partido completo o el enlace de la retransmisión, por Google Drive, Dropbox o WeTransfer.'),
        ('2', 'Editamos en 72 horas', 'Resumen con marcador y subtítulos, Reels, fotos sacadas del vídeo y un vídeo para YouTube.'),
        ('3', 'Publicamos', 'Publicaciones programadas en Instagram, Facebook y YouTube, en español, en los mejores horarios.'),
        ('4', 'Informamos', 'Un informe mensual con alcance, visualizaciones y el mejor contenido, para la directiva y los patrocinadores.')],
  p1_k='Plan 1 · Contenido y redes sociales', p1_h='Dos partidos, un jugador y el entrenador, cada mes.',
  p1_l='Cada partido da resúmenes, Reels y publicaciones para varias semanas. Cada mes sumamos una historia de jugador, un análisis con el entrenador, la gestión de las redes y un informe.',
  p1_note='Pago mensual por adelantado. Compromiso mínimo: hasta el final de la temporada.',
  inc=[('2 partidos editados al mes', ['Vídeo resumen con marcador y subtítulos', '3 a 4 Reels por partido: canastas, jugador del partido, ambiente', 'Fotos sacadas del vídeo para publicaciones y patrocinadores']),
       ('Historia de jugador y análisis', ['1 historia de jugador al mes: entrevista, jugadas y retrato (grabada por el club con nuestra guía, o por videollamada)', '1 vídeo de análisis al mes con el entrenador, por videollamada']),
       ('Redes sociales y YouTube', ['Gestión de Instagram y Facebook: día de partido, resultado final, jugador del mes', 'Canal de YouTube creado y alimentado con resúmenes', '6 a 8 Reels al mes']),
       ('Página del club e informe', ['Una página del club con resultados, próximos partidos, vídeos y noticias', 'Carrusel mensual de patrocinadores y tarjeta de patrocinadores al final de cada vídeo', 'Informe mensual para la directiva y los patrocinadores'])],
  p2_k='Plan 2 · Marketing, gestión digital y activación de marca', p2_h='Todo el Plan 1, y nuevos patrocinadores.',
  p2_l='MatchBall añade una parte comercial: encontrar empresas, preparar propuestas de patrocinio, hablar con ellas y crear contenido que dé valor a cada marca. El club paga la misma cuota mensual; solo hay comisión sobre los nuevos patrocinios que consigamos.',
  p2_tag='+ 40% de los nuevos patrocinios conseguidos', p2_txt='Los patrocinadores actuales siguen siendo 100% del club.',
  mb=[('MatchBall', 'Abre puertas y vende', 'Busca patrocinadores y socios, prepara dosieres de patrocinio y habla con las empresas.'),
      ('Usina Vídeos', 'Produce y comunica', 'Edita los partidos, los Reels, YouTube, la página del club y las redes, y crea contenido para cada patrocinador.'),
      ('Patrocinios actuales', '100% para el club', 'Los patrocinadores que el club ya tiene, o consiga por otras vías, siguen siendo íntegramente del club.'),
      ('Nuevos patrocinios', '60% club · 40% nosotros', 'Solo los patrocinios conseguidos por nuestro trabajo pagan comisión. Ejemplo: 10 000 € nuevos = 6000 € para el club y 4000 € para MatchBall y Usina.')],
  p2_note='Ejemplo ilustrativo: no prometemos importes de patrocinio. Las condiciones se formalizan por escrito entre el club, MatchBall y Usina Vídeos. Importes sin IVA.',
  work_k='Nuestro trabajo', work_h='Baloncesto que ya hemos producido.',
  work_l='Historias de jugadores de MatchBall y cobertura de partidos en Portugal, editadas por Usina Vídeos.',
  vids=[('matchball-player-story-harrison-naval-reel.mp4', 'matchball-player-story-harrison-naval.jpg', 'Historia de jugador · Harrison', 'MatchBall × Usina'),
        ('matchball-player-story-montoya-naval-reel.mp4', 'matchball-player-story-montoya-naval.jpg', 'Historia de jugador · Montoya', 'MatchBall × Usina'),
        ('regio-aves-reel.mp4', 'regio-aves-reel.jpg', 'Reel de partido', 'Resumen con marcador')],
  need_k='Cómo empezamos', need_h='Lo que necesitamos del club.',
  need=['Acceso a las imágenes del partido (archivo o enlace) en las 24 horas siguientes', 'Acceso a Instagram y Facebook, o añadir a Usina Vídeos como colaborador', 'Los logotipos de los patrocinadores en buena calidad', 'La plantilla con dorsales y posiciones, y un contacto del club para cada partido', 'Autorización para imágenes de los jugadores, y de los padres para menores de 18 años', 'En el Plan 2: la lista de patrocinadores actuales, para distinguirlos de los nuevos'],
  cta_h='¿Empezamos con vuestro próximo partido en casa?', cta_l='Respóndenos por WhatsApp o email. Precios válidos hasta el 31 de marzo de 2027.',
  cta_b1='Hablar por WhatsApp', cta_b2='Enviar un email',
  on='Freire Neto · Usina Vídeos · +351 912 988 971 · con João Silva · MatchBall',
  foot='MatchBall × Usina Vídeos · Tu exigencia, nuestra firma.',

  sp_k='Para los patrocinadores', sp_h='Quien apoya al club, se ve.',
  sp_l='Con vídeo e informe mensual, cada patrocinador ve dónde aparece y cuántas personas lo vieron. Ayuda a renovar y a conseguir nuevos apoyos.',
  sp=[('Visibilidad', 'Logotipos que se ven', 'Tarjeta de patrocinadores al final de cada vídeo y un carrusel mensual solo para ellos.'),
      ('Prueba', 'Números para enseñar', 'El informe mensual dice cuántas personas vieron los contenidos.'),
      ('Ciudad', 'La afición vuelve a la grada', 'Los resúmenes llevan el pabellón a las redes y la gente a los partidos.'),
      ('Jugadores', 'Un escaparate para los jugadores', 'Resúmenes y retratos que los jugadores comparten, y que también ayudan a fichar.')],
  tiers_h='Contenido patrocinado', tiers_l='Los vídeos y las publicaciones pueden llevar la firma de un patrocinador. Es un ingreso nuevo para el club, sin coste para el club.',
  tiers=[('Todos los patrocinadores', 'Incluido', 'Tarjeta con los logotipos al final de cada vídeo y un carrusel mensual de patrocinadores.'),
         ('Patrocinador principal', 'Precio a acordar con el club', 'Firma «presentado por» en todos los vídeos, Reels y publicaciones. Uno por temporada.'),
         ('Patrocinador de sección', 'Precio a acordar con el club', 'Da nombre a una sección: resumen, jugador del mes, canasta de la semana o análisis del entrenador.'),
         ('Quién paga', 'El patrocinador', 'Estos importes los pagan los patrocinadores, no el club. En el Plan 2, los nuevos patrocinios que consigamos se reparten 60% club y 40% MatchBall y Usina.')],
  pg_k='Incluida · La página del club', pg_h='Todo lo que pasa, en una sola dirección.',
  pg_l='Una página propia, tipo blog, con el contenido que hacemos cada mes. Para la afición, los jugadores y los patrocinadores.',
  pg=['Último resultado y próximo partido, con hora y pabellón', 'Resúmenes, Reels y entrevistas en vídeo', 'Noticias de cada jornada', 'Análisis del entrenador y crónicas de la temporada', 'Plantilla con perfiles de jugadores y clasificación', 'Patrocinadores con logotipo y enlace a su web'],
  pg_note='Incluida en la propuesta, alojada por Usina Vídeos, con una dirección propia para compartir.',
  mk=[('Último partido', 'Local 78-71 Visitante'), ('Próximo partido · Sáb 19:00', 'Tu club vs Rival'), ('Noticia', 'Gran victoria en casa, líderes de la liga'), ('Análisis del entrenador', '«Lo que cambió desde la semana pasada»'), ('Resumen presentado por', 'Tu patrocinador')],
  op_k='Opcionales', op_h='Para cuando tenga sentido.',
  op=[('Entrevistas extra', 'A consultar', 'Otro jugador o el entrenador después del partido, con subtítulos en español e inglés.'),
      ('Anuncios', 'Presupuesto pagado a Meta', 'Para llenar el pabellón en los partidos grandes. Pagados por el club directamente a Meta, sin margen para nosotros.'),
      ('Cantera', 'Más adelante', 'Cuando el club lo quiera, con autorización de los padres para imágenes de menores.')],
  steps_k='Cómo empezamos', steps_h='Vuestro próximo partido en casa puede ser el primero.',
  steps=[('Semana 1', 'Reunión de arranque', 'Nos reunimos por videollamada, configuramos los accesos y acordamos partidos y formatos.'),
         ('Semana 2', 'Primer partido publicado', 'Nos enviáis las imágenes y entregamos resumen, Reels y las primeras publicaciones en 72 horas.'),
         ('Mes 1', 'Patrocinadores (Plan 2)', 'MatchBall prepara la lista de empresas y el dosier de patrocinio del club.')],
  alt_hero='Jugadores de baloncesto celebran una victoria en la copa, fotografiados por Usina Vídeos'),
}


def build(t):
    wa = 'https://wa.me/351912988971?text=' + up.quote(t['wa_msg'])
    li = lambda xs: ''.join(f'<li>{e(x)}</li>' for x in xs)
    nav = ''.join(f'<a href="{h}">{e(n)}</a>' for h, n in t['nav'])
    trust = ''.join(f'<span>{x}</span>' for x in t['trust'])
    flow = ''.join(f'<div><b>{n}</b><h3>{e(h)}</h3><p>{e(p)}</p></div>' for n, h, p in t['flow'])
    inc = ''.join(f'<div><h3>{e(h)}</h3><ul>{li(xs)}</ul></div>' for h, xs in t['inc'])
    mb = ''.join(f'<div><span>{e(k)}</span><b>{e(n)}</b><em>{e(d)}</em></div>' for k, n, d in t['mb'])
    vids = ''.join(f'<figure><div class="lvid"><video src="{VID}{v}" poster="{VID}{p}" controls preload="none" playsinline></video></div><figcaption><b>{e(a)}</b><span>{e(b)}</span></figcaption></figure>' for v, p, a, b in t['vids'])
    trio = lambda xs: ''.join(f'<div><span>{e(k)}</span><b>{e(n)}</b><em>{e(d)}</em></div>' for k, n, d in xs)
    mk = ''.join(f'<div class="mk{" y" if i==1 else (" s" if i==4 else "")}"><small>{e(a)}</small><b>{e(b)}</b></div>' + (f'<img src="{IMG}taca-naval-43-t.jpg" alt="">' if i==1 else '') for i,(a,b) in enumerate(t['mk']))
    steps = ''.join(f'<div class="step"><h3>{e(a)}</h3><p><b>{e(b)}</b><br>{e(c)}</p></div>' for a, b, c in t['steps'])
    price = lambda tag, txt: f'<div class="price" style="max-width:520px"><b>{t["cur_big"]} <small>{t["cur_small"]}</small></b><span class="poup">{e(tag)}</span><p>{e(txt)}</p></div>'
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}">
<meta property="og:image" content="https://usinavideos.pt{HERO}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#211E1F">
<link rel="icon" href="/img/logo/usina-simbolo.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/img/logo/usina-simbolo-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..900&display=swap" rel="stylesheet">
<link rel="alternate" hreflang="en" href="https://usinavideos.pt/proposta/matchball-en/"><link rel="alternate" hreflang="es" href="https://usinavideos.pt/proposta/matchball-es/">
<link rel="preload" as="image" href="{HERO}">
<style>{CSS}{EXTRA}</style>
</head>
<body>
<nav class="nav" aria-label="Menu">
  <a href="/" aria-label="Usina Vídeos"><img src="/img/logo/usina-horizontal.svg" alt="Usina Vídeos"></a>
  <div class="links">{nav}<a href="/proposta/{'matchball-es' if t['lang']=='en' else 'matchball-en'}/" hreflang="{'es' if t['lang']=='en' else 'en'}">{'ES' if t['lang']=='en' else 'EN'}</a></div>
  <a class="btn btn-dark" href="{wa}" target="_blank" rel="noopener">{e(t['accept'])}</a>
</nav>
<header class="hero">
  <div class="vf">
    <img src="{HERO}" alt="{e(t['alt_hero'])}" fetchpriority="high">
    <div class="ui" aria-hidden="true"><span class="c tl"></span><span class="c tr"></span><span class="c bl"></span><span class="c br"></span><span class="rec"><i></i>REC</span><span class="tc" id="tc">00:00:00:00</span></div>
    <div class="copy">
      <p class="para">{e(t['para'])}</p>
      <h1 class="wide">{e(t['h1'])}</h1>
      <p class="in">{e(t['intro'])}</p>
      <div class="acts"><a class="btn btn-y" href="#plan1">{e(t['b1'])}</a><a class="btn btn-line" href="#work">{e(t['b2'])}</a></div>
      <p class="sub">{e(t['sub'])}</p>
    </div>
  </div>
</header>
<div class="trust"><div class="wrap">{trust}</div></div>

<section id="how" style="background:var(--estudio)">
  <div class="wrap"><p class="kick">{e(t['how_k'])}</p><h2 class="h2 wide">{e(t['how_h'])}</h2>
    <p class="lead">{e(t['how_l'])}</p><div class="flow">{flow}</div></div>
</section>

<section id="plan1" class="opt">
  <div class="wrap">
    <div class="opt-head">
      <div><p class="kick">{e(t['p1_k'])}</p><h2 class="h2 wide">{e(t['p1_h'])}</h2><p class="lead">{e(t['p1_l'])}</p></div>
      {price(t['tax'], t['p1_note'])}
    </div>
    <div class="inc">{inc}</div>
    <div class="more"><a class="btn btn-dark" href="{wa}" target="_blank" rel="noopener">{e(t['cta_b1'])}</a></div>
  </div>
</section>

<section id="plan2" style="background:var(--estudio)">
  <div class="wrap"><p class="kick">{e(t['p2_k'])}</p><h2 class="h2 wide">{e(t['p2_h'])}</h2>
    <p class="lead">{e(t['p2_l'])}</p>
    <div style="margin:28px 0">{price(t['p2_tag'], t['p2_txt'])}</div>
    <div class="ideias mbx">{mb}</div>
    <p class="note">{e(t['p2_note'])}</p></div>
</section>

<section id="sponsors" class="dark">
  <div class="wrap"><p class="kick">{e(t['sp_k'])}</p><h2 class="h2 wide">{e(t['sp_h'])}</h2>
    <p class="lead">{e(t['sp_l'])}</p><div class="ideias">{trio(t['sp'])}</div>
    <h3 style="margin:48px 0 0;font-size:clamp(22px,2.6vw,30px)">{e(t['tiers_h'])}</h3>
    <p class="lead">{e(t['tiers_l'])}</p><div class="ideias">{trio(t['tiers'])}</div></div>
</section>

<section id="page">
  <div class="wrap dep">
    <div><p class="kick">{e(t['pg_k'])}</p><h2 class="h2 wide">{e(t['pg_h'])}</h2>
      <p class="lead">{e(t['pg_l'])}</p><ul>{li(t['pg'])}</ul><p class="note">{e(t['pg_note'])}</p></div>
    <div class="mock" aria-hidden="true"><div class="bar"><i></i><i></i><i></i><span>{'Club Basketball' if t['lang']=='en' else 'Club Baloncesto'}</span></div>{mk}</div>
  </div>
</section>

<section style="background:#fff">
  <div class="wrap"><p class="kick">{e(t['op_k'])}</p><h2 class="h2 wide">{e(t['op_h'])}</h2>
    <div class="ideias" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">{trio(t['op'])}</div></div>
</section>

<section id="work" class="dark">
  <div class="wrap"><p class="kick">{e(t['work_k'])}</p><h2 class="h2 wide">{e(t['work_h'])}</h2>
    <p class="lead">{e(t['work_l'])}</p><div class="vids n3">{vids}</div></div>
</section>

<section id="start" class="dark">
  <div class="wrap"><p class="kick">{e(t['steps_k'])}</p><h2 class="h2 wide">{e(t['steps_h'])}</h2>
    <div class="steps">{steps}</div>
    <div class="leads"><h3>{e(t['need_h'])}</h3><ul>{li(t['need'])}</ul></div></div>
</section>

<section class="cta">
  <div class="wrap"><h2 class="h2 wide">{e(t['cta_h'])}</h2>
    <p class="lead" style="color:var(--carvao)">{e(t['cta_l'])}</p>
    <div class="row"><a class="btn btn-dark" href="{wa}" target="_blank" rel="noopener">{e(t['cta_b1'])}</a><a class="btn btn-line" href="mailto:freireneto@me.com">{e(t['cta_b2'])}</a></div>
    <p class="on"><i></i>{e(t['on'])}</p></div>
</section>
<footer><div class="wrap"><a href="/"><img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos"></a><span>{e(t['foot'])} · © Usina Vídeos</span></div></footer>
<script>
(function(){{var t=document.getElementById('tc'),f=0,r=matchMedia('(prefers-reduced-motion: reduce)').matches;if(t&&!r)setInterval(function(){{f++;var s=Math.floor(f/25),p=function(n){{return('0'+n).slice(-2)}};t.textContent='00:'+p(Math.floor(s/60))+':'+p(s%60)+':'+p(f%25)}},40)}})();
</script>
</body>
</html>
"""


if __name__ == '__main__':
    for k, t in T.items():
        d = os.path.join(ROOT, 'proposta', t['slug']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(build(t)); print('ok', d)
