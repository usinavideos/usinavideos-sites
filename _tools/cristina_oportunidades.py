"""Página privada da Cristina Russo com as duas oportunidades (T3 triplex no Porto + T2 em Campo, Valongo).
Usa o modelo de _tools/imovel.py (secções 'lotes'). Gerar, correr tracking.py e cifrar:
  python3 _tools/cristina_oportunidades.py && python3 _tools/tracking.py interno/cristinarusso-oportunidades/index.html
  python3 _tools/cifrar_pagina.py interno/cristinarusso-oportunidades/index.html "Cristina926" "Cristina Russo · Duas oportunidades"
A zona do T3 não é divulgada (só «Porto»)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import imovel
from imovel import e

YT_T3 = os.environ.get('YT_T3', '')
YT_T2 = os.environ.get('YT_T2', '')

ag = dict(nome='Cristina Russo', curto='Cristina', num='351926088437', tel='+351 926 088 437', mail='cristinarusso@century21.pt',
          site='https://cristinarusso.century21.pt', site_txt='cristinarusso.century21.pt',
          role='Consultora imobiliária · CENTURY 21 Arquitectos III · AMI 23921',
          assin='Cristina Russo | CENTURY 21 Arquitectos III · AMI 23921', ig='https://www.instagram.com/cristina_russo_gv_/', ig_txt='@cristina_russo_gv_',
          brand='Cristina <b>Russo</b>', base='interno', sig='Comprar, vender, arrendar ou investir: fale comigo.',
          foto='img/cristina-russo.jpg', zonas='Leça da Palmeira, Matosinhos, Perafita e Lavra', cred_h2='Ajudamos também no crédito.')

AI = {f'ce-{i:02d}' for i in (1, 2, 3, 4, 5, 6, 7, 8, 16, 19, 20, 21, 22)} | {f'va-{i:02d}' for i in (12, 15, 16, 17, 21, 25, 26, 27)}
CE = [('ce-03', 'T3 · sala de estar'), ('ce-01', 'T3 · sala de estar e de jantar'), ('ce-02', 'T3 · sala de jantar'), ('ce-04', 'T3 · sala'), ('ce-05', 'T3 · sala'),
      ('ce-06', 'T3 · entrada'), ('ce-07', 'T3 · entrada e escadas'), ('ce-08', 'T3 · escadas entre pisos'), ('ce-09', 'T3 · entrada'),
      ('ce-23', 'T3 · cozinha equipada'), ('ce-25', 'T3 · cozinha'), ('ce-24', 'T3 · cozinha e lavandaria'),
      ('ce-19', 'T3 · suite'), ('ce-20', 'T3 · suite'), ('ce-21', 'T3 · quarto'), ('ce-22', 'T3 · quarto'),
      ('ce-10', 'T3 · quarto'), ('ce-11', 'T3 · quarto'), ('ce-12', 'T3 · quarto'), ('ce-13', 'T3 · quarto com roupeiro'), ('ce-16', 'T3 · corredor'),
      ('ce-14', 'T3 · casa de banho'), ('ce-15', 'T3 · casa de banho'), ('ce-17', 'T3 · casa de banho'), ('ce-18', 'T3 · casa de banho')]
VA = [('va-01', 'T2 · o prédio'), ('va-22', 'T2 · entrada do prédio'), ('va-16', 'T2 · sala'), ('va-14', 'T2 · sala'), ('va-15', 'T2 · sala'), ('va-17', 'T2 · sala'),
      ('va-10', 'T2 · cozinha'), ('va-11', 'T2 · cozinha'), ('va-12', 'T2 · cozinha'), ('va-13', 'T2 · cozinha'),
      ('va-04', 'T2 · quarto de casal'), ('va-05', 'T2 · quarto de casal'), ('va-06', 'T2 · quarto de casal'), ('va-07', 'T2 · quarto de casal'), ('va-24', 'T2 · quarto de casal'),
      ('va-21', 'T2 · segundo quarto'), ('va-25', 'T2 · segundo quarto'), ('va-26', 'T2 · segundo quarto'), ('va-27', 'T2 · segundo quarto'),
      ('va-18', 'T2 · hall'), ('va-19', 'T2 · corredor'), ('va-20', 'T2 · hall de entrada'), ('va-08', 'T2 · casa de banho'), ('va-09', 'T2 · casa de banho')]

p = dict(
    slug='cristinarusso-oportunidades', ag=ag, ref='', masc=True, curto='T3 triplex no Porto e T2 em Valongo', prest='Prestação estimada',
    title='Duas oportunidades: T3 triplex no Porto e T2 em Valongo · Cristina Russo · CENTURY 21',
    desc='T3 triplex com 109 m², suite e vista sobre a cidade, no Porto (299 000 €), e T2 em Campo, Valongo, arrendado até fevereiro de 2027 (210 000 €). Fotografias e vídeos.',
    hero='ce-03', hero_pos='50% 70%', hero_stack=True, hero_alt='Sala de estar do T3 triplex no Porto',
    loc='Porto · Valongo · CENTURY 21 Arquitectos III', h1='Duas oportunidades para viver ou investir',
    sub='Um T3 triplex com suite e vista sobre a cidade, no Porto, e um T2 em Campo, Valongo, arrendado até fevereiro de 2027.',
    price='299 000 € · 210 000 €',
    quote='Uma casa para a família. Um apartamento que já rende.',
    intro='Duas propostas da Cristina Russo, consultora da CENTURY 21 Arquitectos III, com fotografia e vídeo-reportagem da Usina Vídeos. Veja cada casa com calma, em fotografia e vídeo, e fale diretamente com a Cristina para marcar a visita, pedir a ficha completa ou simular o crédito.',
    photos_intro=['ce-01', 'va-16', 'ce-19'],
    navs=[('t3', 'T3 Porto'), ('t2', 'T2 Valongo'), ('galeria', 'Fotografias')],
    lotes=[
        dict(id='t3', eb='Oportunidade 1 · Porto', h2='T3 triplex com 109 m², suite e vista sobre a cidade', price='299 000 €', ref='C0521-00222', geo=(0, 0),
             paras=['Um apartamento em três pisos, com espaço e privacidade para a família: sala de estar e sala de jantar iluminadas, com pavimento em madeira, cozinha equipada com zona de lavandaria, três quartos (um em suite) e duas casas de banho.',
                    'Numa localização central, com acesso fácil a autoestradas e transportes públicos, e centro de saúde, cafés e restaurantes a menos de 1 km, segundo o anúncio.'],
             photos=[['ce-03', 'ce-23', 'ce-19'], ['ce-08', 'ce-14']],
             facts=[('Preço', '299 000 €'), ('Tipologia', 'T3 triplex'), ('Área útil', '108 m²'), ('Área bruta', '109 m²'), ('Quartos', '3 · 1 suite'), ('Casas de banho', '2'), ('Ano', '1990'), ('Cert. energético', 'C')],
             chips=['Três pisos', 'Suite', 'Vista sobre a cidade', 'Cozinha equipada', 'Acesso a autoestradas', 'Para família ou investimento']),
        dict(id='t2', eb='Oportunidade 2 · Campo, Valongo', h2='T2 arrendado até fevereiro de 2027: rendimento desde o primeiro dia', price='210 000 €', ref='C0521-00219', geo=(0, 0), dark=True,
             paras=['79 m² úteis num prédio de 2001, em bom estado, numa zona residencial consolidada e tranquila de Campo, Valongo: hall de entrada, sala, cozinha, dois quartos e casa de banho.',
                    'Está arrendado com contrato até fevereiro de 2027: para o investidor, rendimento imediato; para habitação própria, fica disponível a partir dessa data.',
                    'Perto de farmácias, escola básica e secundária, centro de saúde e comércio local. Comboio no apeadeiro de São Martinho do Campo, autocarros para o Porto e acesso rápido à A4 e à A41. Porto a cerca de 16 km e centro de Valongo a 4 km, segundo o anúncio.'],
             photos=[['va-16', 'va-10', 'va-04'], ['va-22', 'va-25']],
             facts=[('Preço', '210 000 €'), ('Tipologia', 'T2'), ('Área útil', '79 m²'), ('Área bruta', '80,1 m²'), ('Quartos', '2'), ('Casas de banho', '1'), ('Ano', '2001'), ('Cert. energético', 'D')],
             chips=['Arrendado até fev. 2027', 'Comboio por perto', 'A4 e A41', 'Porto a ~16 km', 'Zona tranquila']),
    ],
    facts=[], features=[], ficha_h2='',
    gallery=CE + VA, sim=tuple(AI), sim_txt='Editada com IA',
    alt='T3 triplex no Porto e T2 em Valongo', gal_h2='As duas casas por dentro',
    gal_note='Fotografias Usina Vídeos, tratadas digitalmente para cor e luz. As imagens assinaladas «Editada com IA» foram retocadas com inteligência artificial (arrumação e luz); os imóveis podem apresentar diferenças.',
    loc_h2='Porto e Valongo: bem ligados a tudo',
    loc_txt='O T3 fica numa zona central do Porto, com acesso fácil a autoestradas e transportes públicos. O T2 fica em Campo, Valongo, a cerca de 16 km do Porto, com comboio, autocarros e acesso à A4 e à A41. A Cristina indica a morada exata na visita.',
    maps='Campo, Valongo', refs=['C0521-00222', 'C0521-00219'],
    legal='Informação sujeita a confirmação; áreas e características segundo as fichas CENTURY 21 (ref. C0521-00222 e C0521-00219). Certificados energéticos C (T3) e D (T2).',
    video=None, tour=None, angariacao=True,
)


def video_block(yt, poster, titulo):
    if not yt:
        return ''
    return (f'<div class="media"><button data-yt="{yt}" aria-label="Ver o vídeo: {e(titulo)}"><img src="{imovel.img(poster)}" alt="" loading="lazy">{imovel.PLAY}</button></div>'
            f'<p class="more" style="margin-top:10px"><a href="https://youtu.be/{yt}" target="_blank" rel="noopener" style="color:inherit">Ver no YouTube ↗</a></p>')


html = imovel.build(p)
# sem mapa nem ligação ao Google Maps nos lotes (a zona do T3 não é divulgada)
import re
html = re.sub(r'<a href="https://www.google.com/maps/dir/\?api=1&destination=0,0"[^>]*>Localização no Google Maps ↗</a> · ', '', html)
# vídeo de cada imóvel logo a seguir à ficha
html = html.replace('<span class="eyebrow">Oportunidade 2', '<span class="eyebrow">Oportunidade 2', 1)
for sid, yt, poster, tt in (('t3', YT_T3, 'ce-03', 'T3 triplex no Porto'), ('t2', YT_T2, 'va-16', 'T2 em Valongo')):
    i = html.index(f'<section id="{sid}"'); j = html.index('</section>', i)
    html = html[:j].rstrip()[:-len('</div>')] + video_block(yt, poster, tt) + '\n  </div>\n' + html[j:]
# vários vídeos: o JS original só liga o primeiro
html = html.replace("var v=document.querySelector('.media button[data-yt]');\nif(v)v.addEventListener", "document.querySelectorAll('.media button[data-yt]').forEach(function(v){v.addEventListener").replace("v.replaceWith(f);},{once:true});", "v.replaceWith(f);},{once:true});});")
# Instagram em destaque no contacto
html = html.replace('<p class="sig">', f'<p class="more" style="margin-top:14px;text-align:center"><a href="{ag["ig"]}" target="_blank" rel="noopener" style="color:var(--navy);font-weight:700">Siga a Cristina no Instagram {ag["ig_txt"]} ↗</a></p>\n    <p class="sig">', 1)
for a, b in (('Ligar ao Cristina', 'Ligar à Cristina'), ('com o Cristina', 'com a Cristina'), ('com o consultor Cristina', 'com a consultora Cristina'),
             ('O Cristina Russo', 'A Cristina Russo'), ('do Cristina Russo', 'da Cristina Russo'), ('consultor Cristina', 'consultora Cristina'),
             ('Este T3 triplex no Porto e T2 em Valongo foi apresentado', 'Estes dois imóveis foram apresentados'), ('fotografia profissional, imagens de drone e vídeo-reportagem', 'fotografia profissional e vídeo-reportagem')):
    html = html.replace(a, b)
out = os.path.join(imovel.ROOT, 'interno', 'cristinarusso-oportunidades', 'index.html')
open(out, 'w').write(html)
print('ok', out, len(html))
