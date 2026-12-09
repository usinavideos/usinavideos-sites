#!/usr/bin/env python3
"""Página privada do T3 em Folgosa (Celso Faria, CENTURY 21 Core): usinavideos.pt/t3folgosa/

Usa o motor de _tools/imovel.py (só a função build, sem regenerar as outras páginas) e acrescenta:
comparador antes/depois do home staging, formulário de pedido de visita por WhatsApp e ligação aos bastidores.
Uso: python3 _tools/t3folgosa.py && python3 _tools/tracking.py t3folgosa/index.html
     && python3 _tools/cifrar_pagina.py t3folgosa/index.html "SENHA" "Moradia T3 em Folgosa"
Dados do imóvel: anúncio CENTURY 21 C0554-00003 (consultado a 4/12/2026).
"""
import html, os, re, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imovel as m

ROOT = m.ROOT
NUM = '351934364242'
REF = 'C0554-00003'
FICHA = 'https://century21.pt/ref/C0554-00003'
BLOG = '/blog/moradia-t3-condominio-fechado-folgosa-maia-bastidores/'
e = html.escape

# Legendas por divisão (ordem das fotos da Entrega Final)
LEG = {
    'Fachada': 'Fachada da moradia', 'Entrada': 'Entrada da moradia', 'Condominio_Jardim': 'Jardins do condomínio',
    'Piscina': 'Piscina coberta', 'Court_Tenis': 'Court de ténis do condomínio', 'Vista': 'Vista desafogada para os campos',
    'Hall_Entrada': 'Hall de entrada', 'Lavabo': 'Lavabo', 'Sala': 'Sala com lareira', 'Cozinha': 'Cozinha equipada',
    'Patio_Pergola': 'Pátio com pérgola e churrasqueira', 'Hall_Piso1': 'Hall do piso 1', 'Suite': 'Suite com varanda e roupeiro',
    'WC_Suite': 'Casa de banho da suite, com banheira', 'Quarto_2': 'Quarto 2, com vista para o campo',
    'Quarto_3': 'Quarto 3, com vista para o campo', 'Sotao': 'Sótão amplo, com claraboias',
    'Ginasio_Sauna_BanhoTurco': 'Cave: ginásio, sauna e banho turco', 'Garagem': 'Garagem',
}
import json
MAP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 't3folgosa_map.json')))
gallery, ia = [], []
for k in sorted(x for x in MAP if x.startswith('ff-')):
    nome = MAP[k][0]
    div = re.match(r'Folgosa_T3_\d+_(.+?)_\d+(_IA)?\.jpg', nome)
    gallery.append((k, LEG.get(div.group(1), div.group(1).replace('_', ' '))))
    if div.group(2): ia.append(k)

STAGING = [  # (antes, depois, nome)
    ('hb-05', 'hs-05', 'Sala'), ('hb-06', 'hs-06', 'Sala, lado da lareira'), ('hb-07', 'hs-07', 'Suite'),
    ('hb-02', 'hs-02', 'Quarto 2'), ('hb-03', 'hs-03', 'Quarto 3'), ('hb-04', 'hs-04', 'Quarto 3, como quarto de criança'),
    ('hb-01', 'hs-01', 'Pátio com pérgola e churrasqueira'),
    ('hb-08', 'hs-08', 'Lavandaria, na cave'),
]

ag = dict(nome='Celso Faria', curto='Celso', num=NUM, tel='+351 934 364 242', mail='celso.ffaria@century21.pt', foto='img/celso.jpg',
          site='https://century21.pt/consultores/celso-ffaria', site_txt='century21.pt/consultores/celso-ffaria',
          role='Diretor Comercial · CENTURY 21 Core',
          assin='Celso Faria · Diretor Comercial · CENTURY 21 Core',
          brand='Celso <b>Faria</b>', base='t3folgosa', sig='Quanto vale a sua casa? Fale comigo.',
          ig='https://www.instagram.com/celsofariacentury21core/', ig_txt='@celsofariacentury21core',
          agencia='CENTURY 21 Core', zonas='Folgosa, na Maia e em todo o Grande Porto')

p = dict(
    slug='t3folgosa', ag=ag, out='t3folgosa', ref=REF, curto='moradia T3 em Folgosa', ficha_url=FICHA,
    prest='Simulação personalizada', credito=False,
    title='Moradia T3 em condomínio fechado com piscina, ténis e spa, em Folgosa (Maia) · 499 000 € · Celso Faria',
    desc='Moradia T3 em condomínio fechado em Folgosa, Maia: 280 m² úteis, suite com varanda, sala com lareira, pátio com pérgola e churrasqueira, sótão, ginásio, sauna e banho turco. Piscina coberta e court de ténis. 499 000 €.',
    hero='ff-01', hero_pos='50% 60%', hero_alt='Fachada da moradia T3 em Folgosa, ao fim da tarde',
    loc='Folgosa · Maia · Ref. C0554-00003',
    h1='Moradia T3 em condomínio fechado, com piscina, ténis e spa',
    sub='280 m² úteis em Folgosa, na Maia: suite com varanda, sala com lareira, pátio com churrasqueira, sótão e cave com ginásio, sauna e banho turco.',
    price='499 000 €',
    quote='Uma casa ampla e cheia de luz, num condomínio fechado com vista para os campos.',
    intro='Moradia T3 com 280 m² úteis e 310 m² de área bruta, num condomínio fechado em Folgosa, na Maia. No piso 0, hall, lavabo, sala ampla com lareira, cozinha equipada e pátio com pérgola e churrasqueira. No piso 1, a suite com varanda e roupeiro, casa de banho com banheira, e dois quartos com vista para o campo. Por cima, um sótão amplo com claraboias. Na cave, ginásio, sauna, banho turco, garrafeira, lavandaria e garagem. O condomínio tem jardins, piscina coberta e court de ténis.',
    photos_intro=['ff-20', 'ff-34', 'ff-28'],
    ficha_h2='Quatro pisos, três quartos e um spa em casa',
    ficha_lead=['280 m² úteis e 310 m² de área bruta, com três quartos (um em suite) e três casas de banho. Construção de 2003, certificado energético B-.',
                'Acabamentos em pedra e madeira, vidros duplos e estores elétricos. A escada para a cave tem cadeira elevatória. A casa está em remodelação geral, com pintura completa e frigorífico e placa novos na cozinha.'],
    photos_ficha=['ff-24', 'ff-38', 'ff-47'],
    facts=[('Preço', '499 000 €'), ('Tipologia', 'T3 · 3 WC'), ('Área útil', '280 m²'), ('Área bruta', '310 m²'),
           ('Ano', '2003'), ('Cert. energético', 'B-'), ('Garagem', '2 carros grandes ou 3 médios'), ('Condomínio', 'Fechado'), ('Ref.', REF)],
    rooms_h3='Por pisos',
    rooms=[('Piso 0', 'hall, lavabo, sala com lareira, cozinha, pátio'), ('Piso 1', 'suite com varanda, 2 quartos, WC'),
           ('Sótão', 'amplo, com claraboias'), ('Cave', 'ginásio, sauna, banho turco, garrafeira, lavandaria, garagem')],
    photos_rooms=['ff-49', 'ff-55', 'ff-41'],
    feat_h3='Destaques',
    features=['Condomínio fechado com jardins', 'Piscina coberta', 'Court de ténis', 'Sala ampla com lareira',
              'Cozinha equipada', 'Pátio com pérgola e churrasqueira', 'Suite com varanda e roupeiro', 'Casa de banho da suite com banheira',
              'Quartos com vista para o campo', 'Sótão amplo com claraboias', 'Ginásio, sauna e banho turco', 'Garrafeira e lavandaria',
              'Cadeira elevatória na escada da cave', 'Garagem para 2 carros grandes ou 3 médios', 'Vidros duplos e estores elétricos'],
    extras=[
        dict(id='condominio', eb='O condomínio', h2='Piscina, ténis e jardins, sem sair de casa', dark=True, photos=['ff-10', 'ff-13', 'ff-09'],
             paras=['Um condomínio fechado e tranquilo, com jardins, piscina coberta e court de ténis, e uma vista desafogada para os campos de Folgosa.']),
        dict(id='sala', eb='A casa', h2='Sala ampla com lareira, aberta para o pátio', photos=['ff-21', 'ff-23', 'ff-30'],
             paras=['Pavimento em pedra, lareira e janelas largas viradas para o pátio com pérgola e churrasqueira: a zona de estar e de refeições ao ar livre fica a um passo.']),
        dict(id='spa', eb='A cave', h2='Ginásio, sauna e banho turco', dark=True, photos=['ff-54', 'ff-56', 'ff-52'],
             paras=['A cave junta um pequeno spa privado, com sauna e banho turco, um espaço para ginásio, garrafeira, lavandaria e a garagem, com espaço para 2 carros grandes ou 3 médios. A escada tem cadeira elevatória.']),
    ],
    closing=dict(id='versatil', eb='Para viver em família', h2='Espaço, luz e calma, perto da Maia e do Porto', photos=['ff-14'],
                 paras=['Uma moradia com espaço para cada um, lazer dentro do condomínio e o campo à janela, com acesso rápido à cidade da Maia, ao Porto e ao aeroporto.',
                        'Fale com o Celso Faria para conhecer a moradia e marcar a visita.']),
    gallery=gallery, alt='Moradia T3 em condomínio fechado em Folgosa, Maia', gal_h2='Por dentro, piso a piso',
    gal_note='Fotografias Usina Vídeos, tratadas para cor e luz. As imagens assinaladas «Editada com IA» foram retocadas com inteligência artificial apenas para limpar a água e o teto da piscina e retirar o reflexo do fotógrafo no espelho do lavabo, sem alterar a casa. As matrículas foram desfocadas.',
    sim=tuple(ia), sim_txt='Editada com IA',
    loc_h2='Folgosa: calma e verde, perto da Maia e do Porto',
    loc_txt='Numa zona residencial tranquila de Folgosa, na Maia, rodeada de campos, com restaurantes, espaços verdes e acesso rápido às autoestradas, à cidade da Maia, ao Porto e ao aeroporto.',
    maps='Folgosa, Maia', geo=(41.2501658, -8.5456088),
    legal='Informação sujeita a confirmação; áreas e características segundo a ficha CENTURY 21 (Ref. C0554-00003). Localização no mapa aproximada. Certificado energético B-. As sugestões de decoração são imagens geradas com IA: o mobiliário não está incluído.',
    video='MqBnFBVqqEM', video_img='ff-20', video_h2='A moradia em vídeo, piso a piso', video_top=True, video_file=None, tour=None, masc=False,
)


def staging_html():
    tabs = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}">{e(n)}</button>' for i, (_, _, n) in enumerate(STAGING))
    data = ','.join(f'["{m.img(a)}","{m.img(d)}","{e(n)}"]' for a, d, n in STAGING)
    a0, d0, n0 = STAGING[0]
    return f'''<section id="decoracao" class="dark ba-sec">
  <div class="wrap">
    <span class="eyebrow">Imagine-se a viver aqui</span>
    <h2 class="h2">A casa vazia e a casa decorada, lado a lado</h2>
    <p class="lead" style="margin-top:12px">A moradia está vazia. Para ajudar a imaginá-la habitada, criámos sugestões de decoração a partir das fotografias reais, sem mudar paredes, janelas nem pavimentos. Deslize para comparar.</p>
    <div class="ba-tabs" role="tablist" aria-label="Divisões">{tabs}</div>
    <div class="ba" id="ba">
      <img id="ba-a" src="{m.img(a0)}" alt="{e(n0)}: fotografia real" loading="lazy">
      <img id="ba-d" src="{m.img(d0)}" alt="{e(n0)}: sugestão de decoração gerada com IA" loading="lazy" style="clip-path:inset(0 0 0 50%)">
      <span class="ba-l">Real</span><span class="ba-r">Simulação · imagem gerada com IA · mobiliário não incluído</span>
      <span class="ba-h" id="ba-h" style="left:50%"></span>
    </div>
    <label class="ba-rng">Deslize para comparar<input id="ba-x" type="range" min="0" max="100" value="50" aria-label="Comparar fotografia real e simulação"></label>
  </div>
</section>
<script>(function(){{var D=[{data}],a=document.getElementById('ba-a'),d=document.getElementById('ba-d'),h=document.getElementById('ba-h'),x=document.getElementById('ba-x');
function s(v){{d.style.clipPath='inset(0 0 0 '+v+'%)';h.style.left=v+'%';}}x.addEventListener('input',function(){{s(x.value)}});
document.querySelectorAll('.ba-tabs button').forEach(function(b){{b.addEventListener('click',function(){{var r=D[+b.dataset.i];a.src=r[0];d.src=r[1];a.alt=r[2]+': fotografia real';d.alt=r[2]+': sugestão de decoração gerada com IA';
document.querySelectorAll('.ba-tabs button').forEach(function(o){{o.setAttribute('aria-selected',o===b?'true':'false')}});x.value=50;s(50);}})}});}})();</script>
'''


def form_html():
    return f'''<section id="visita" class="vis">
  <div class="wrap">
    <span class="eyebrow">Marcar visita</span>
    <h2 class="h2">Quer conhecer a moradia?</h2>
    <p class="lead" style="margin-top:12px">Deixe o seu nome e o melhor horário. O pedido segue por WhatsApp diretamente para o Celso Faria, que lhe responde pessoalmente.</p>
    <form id="vf" class="vf">
      <label>Nome<input name="n" required autocomplete="name"></label>
      <label>Telefone<input name="t" type="tel" required autocomplete="tel" inputmode="tel"></label>
      <label>O que pretende<select name="o"><option>Quero visitar a moradia</option><option>Quero mais informações</option></select></label>
      <label>Melhor horário<select name="h"><option>Manhã</option><option>Hora de almoço</option><option>Tarde</option><option>Fim do dia</option><option>Fim de semana</option></select></label>
      <button class="b wa" type="submit">{m.WA_ICON}Enviar pedido ao Celso</button>
      <small>Ao enviar, abre-se o WhatsApp com a mensagem já escrita. Os seus dados só são partilhados com o consultor.</small>
    </form>
  </div>
</section>
<script>document.getElementById('vf').addEventListener('submit',function(ev){{ev.preventDefault();var f=ev.target;
var t='Olá Celso, vi a moradia T3 em Folgosa no site (ref. {REF}). '+f.o.value+'.\\nNome: '+f.n.value+'\\nTelefone: '+f.t.value+'\\nMelhor horário: '+f.h.value;
window.open('https://wa.me/{NUM}?text='+encodeURIComponent(t),'_blank','noopener');}});</script>
'''


def bastidores_html():
    return f'''<section id="bastidores" class="bast">
  <div class="wrap">
    <span class="eyebrow">Bastidores</span>
    <h2 class="h2">Como fotografámos esta moradia</h2>
    <p class="lead" style="margin-top:12px">Uma tarde de sol, quatro pisos e um condomínio inteiro: a reportagem contada pela Usina Vídeos.</p>
    <a class="b line" href="{BLOG}" style="margin-top:16px">Ler os bastidores da reportagem →</a>
  </div>
</section>
'''


CSS = '''<style id="folgosa">.ba-sec{background:#19191A;color:#F2F0EB}.ba-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 14px}.ba-tabs button{font:inherit;font-size:14px;padding:9px 14px;border-radius:999px;border:1px solid #4A4743;background:transparent;color:#EDE8DC;cursor:pointer;min-height:44px}
.ba-tabs button[aria-selected=true]{background:var(--gold-l);color:#19191A;border-color:var(--gold-l);font-weight:700}
.ba{position:relative;aspect-ratio:4/3;max-width:900px;margin:0 auto;border-radius:14px;overflow:hidden;background:#000}.ba img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ba-h{position:absolute;top:0;bottom:0;width:3px;background:#fff;transform:translateX(-50%);pointer-events:none;box-shadow:0 0 8px rgba(0,0,0,.5)}
.ba-l,.ba-r{position:absolute;bottom:10px;font-size:12px;font-weight:700;padding:5px 9px;border-radius:6px;background:rgba(0,0,0,.72);color:#fff;max-width:46%;line-height:1.3}.ba-l{left:10px}.ba-r{right:10px;background:rgba(168,152,106,.95);color:#19191A}
.ba-rng{max-width:900px;margin-left:auto;margin-right:auto;display:flex;align-items:center;gap:14px;font-size:14px;color:#D9D3C6;margin-top:12px}.ba-rng input{flex:1;min-height:44px;accent-color:#CDBF96}
.vf{display:grid;gap:14px;margin-top:20px;max-width:620px}@media(min-width:760px){.vf{grid-template-columns:1fr 1fr}.vf .b,.vf small{grid-column:1/-1}}
.vf label{display:grid;gap:6px;font-size:14px;font-weight:700}.vf input,.vf select{font:inherit;font-weight:400;padding:12px;border-radius:10px;border:1px solid #CFC8B8;background:#fff;min-height:46px;box-sizing:border-box;width:100%}
.vf .b{justify-content:center;border:0;cursor:pointer;font:inherit;font-weight:800}.vf small{color:#77716E;font-size:13px}.bast{padding-top:0}.rooms td{white-space:normal!important}.rooms td:last-child{text-align:right}</style>'''


def build():
    s = m.build(p)
    # a apresentação desta moradia é só fotografia + home staging (sem drone nem vídeo)
    s = s.replace('foi apresentada com fotografia profissional, imagens de drone e vídeo-reportagem',
                  'foi apresentada com fotografia profissional e sugestões de decoração')
    s = s.replace('<p>Fotografia, drone e vídeo-reportagem, divulgados', '<p>Fotografia profissional e vídeo, divulgados')
    # sem bloco de crédito: não está confirmado que a C21 Core faça intermediação
    s = re.sub(r'<section id="credito".*?</section>', '', s, count=1, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)
    i = s.find('<section id="galeria"')
    s = s[:i] + staging_html() + s[i:]
    i = s.find('<section id="contacto"')
    s = s[:i] + form_html() + s[i:]
    s = s.replace('<section id="contacto"', bastidores_html() + '<section id="contacto"', 1)
    s = s.replace('<a href="#galeria">Fotografias</a>', '<a href="#galeria">Fotografias</a><a href="#decoracao">Decoração</a><a href="#visita">Visita</a>', 1)
    return s


if __name__ == '__main__':
    out = os.path.join(ROOT, 't3folgosa', 'index.html')
    open(out, 'w', encoding='utf-8').write(build())
    print('ok', out, len(gallery), 'fotos,', len(ia), 'editadas com IA')
