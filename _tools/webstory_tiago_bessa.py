#!/usr/bin/env python3
"""Web story (AMP) do T2 para arrendar no Bessa (Tiago Branquinha, C21 Arquitectos II). Uso: python3 _tools/webstory_tiago_bessa.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import webstory_panorama as W

SLUG = 't2-bessa-arrendamento'
DIR = os.path.join(W.ROOT, 'web-stories', SLUG)
URL = f'https://usinavideos.pt/web-stories/{SLUG}/'
PAGE = 'https://usinavideos.pt/tiagobranquinha/t2-bessa/'
WA = 'https://wa.me/351910718791?text=Ol%C3%A1%20Tiago%2C%20vi%20a%20web%20story%20do%20T2%20no%20Bessa%20(Ref.%20C0393-01770)%20e%20gostava%20de%20marcar%20uma%20visita.'
YT = 'https://www.youtube.com/watch?v=6mFS2URb0EU'
F = 'Tiago Branquinha · CENTURY 21 Arquitectos II · AMI 11414'
TITLE = 'T2 renovado e mobilado para arrendar no Bessa · 1 400 €/mês'
DESC = 'T2 renovado, mobilado e equipado para arrendar no Bessa, Porto: 88,66 m², 2 casas de banho, 4.º andar com elevador, certificado energético B. 1 400 €/mês. ' + F + '.'

W.PAGES = [
    dict(id='capa', kind='full', img='capa.jpg', alt='O prédio do T2 no Bessa visto de drone', kicker='ARRENDAMENTO · 1 400 €/MÊS',
         h='T2 renovado e mobilado no Bessa', big=True, p='88,66 m², duas casas de banho e 4.º andar com elevador, entre o Bessa e a Boavista.', foot=F),
    dict(id='drone', kind='frame', img='drone.jpg', alt='O prédio e a envolvente vistos de drone', kicker='VISTA DE CIMA', h='O prédio e o Bessa, vistos de drone',
         chips=['Prédio de 2001', 'Elevador', 'Entre o Bessa e a Boavista'], foot=F),
    dict(id='sala', kind='frame', img='sala.jpg', alt='Sala mobilada com mesa para seis', kicker='POR DENTRO', h='Sala mobilada, mesa para seis',
         chips=['Renovado e mobilado', 'Pavimento em madeira', 'Muita luz natural'], foot=F, outlink=(YT, 'Ver o vídeo')),
    dict(id='cozinha', kind='frame', img='cozinha.jpg', alt='Cozinha equipada', kicker='COZINHA', h='Equipada e com lavandaria à parte',
         chips=['Forno e placa', 'Frigorífico', 'Máquina de lavar loiça', 'Máquina de lavar roupa'], foot=F),
    dict(id='quartos', kind='frame', img='quarto.jpg', alt='Quarto principal com roupeiro', kicker='DOIS QUARTOS', h='Quarto principal e um segundo quarto versátil',
         chips=['Roupeiros embutidos', 'Sofá-cama no 2.º quarto', '2 casas de banho'], foot=F),
    dict(id='perto', kind='frame', img='zona.jpg', alt='A avenida e a zona do Bessa vistas de drone', kicker='TUDO PERTO', h='Escola, farmácia, metro e autocarro',
         chips=['Farmácia ~110 m', 'Escolas ~100 m', 'Metrobus e STCP ~400 m', 'Pingo Doce ~550 m', 'Metro Francos ~600 m'], foot=F, outlink=(PAGE, 'Ver o imóvel')),
    dict(id='contactos', kind='contact', kicker='1 400 €/MÊS · REF. C0393-01770', h='Marque a sua visita',
         lines=['Tiago Branquinha · +351 910 718 791', 'tiagobranquinha@century21.pt', 'usinavideos.pt/tiagobranquinha/t2-bessa'],
         note='2 rendas + 2 cauções à entrada · contrato de longa duração · Chamada para a rede móvel nacional', outlink=(WA, 'Falar com o Tiago')),
]

if __name__ == '__main__':
    W.URL_ORIG = W.URL
    html = W.amp().replace(W.URL, URL)
    html = html.replace('Crédito jovem em 2027: o novo episódio do Panorama Imobiliário PT', TITLE)
    html = html.replace(W.esc('Garantia pública para jovens, o que está decidido para 2027 e três imóveis da Cordial Level no Porto, em Leça da Palmeira e na Foz do Douro. ' + W.AMI + '.'), W.esc(DESC))
    html = html.replace(f'"datePublished":"{W.DATE}"', '"datePublished":"2026-12-01"')
    html = html.replace('alt="Cordial Level"', 'alt="Tiago Branquinha"').replace('>@CordialLevelPT<', '>@branquinha.viverviajar<')
    for a, b in [('#1B3A5C', '#252526'), ('rgba(15,36,56', 'rgba(25,25,26'), ('#0F2438', '#19191A'), ('#C9A961', '#CDBF96'), ('#9FB0C2', '#A9A59B'), ('#B9C3CF', '#BDB8AC'), ('#E6EAEE', '#E8E4DA')]:
        html = html.replace(a, b)
    os.makedirs(DIR, exist_ok=True); open(os.path.join(DIR, 'index.html'), 'w').write(html); print('ok', DIR, len(html))
