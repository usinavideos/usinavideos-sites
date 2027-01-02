#!/usr/bin/env python3
"""Norte Basket — media do basquetebol do Norte (produção Usina Vídeos) → nortebasket/

Gera:
  nortebasket/index.html                      (Início com todas as secções)
  nortebasket/noticias/<slug>/index.html      (uma página por notícia)
  nortebasket/img/nb-icone.svg                (favicon)

Regras: factos só de fonte confirmada (FPB, associação, ficha do jogo, clube).
Menores: nomes e imagens só com autorização do clube e dos encarregados de educação.
Nada se publica sem o «sim» do Freire.
Uso: python3 _tools/nortebasket.py && python3 _tools/tracking.py nortebasket/
"""
import html, json, os, sys, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nb_escudo import escudo, svg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'nortebasket')
BASE = 'https://usinavideos.pt/nortebasket/'
e = html.escape

WA_NUM = '351912988971'
WA_TXT = 'Olá Freire, vi o Norte Basket e quero falar sobre {}.'
EMAIL = 'freireneto@me.com'
FPB = 'https://www.fpb.pt'


def wa(assunto):
    return f'https://wa.me/{WA_NUM}?text=' + up.quote(WA_TXT.format(assunto))


# ---------------------------------------------------------------- conteúdo
# Resultados: (casa, pts, fora, pts)
CN1_J6 = dict(
    titulo='CN1 Masculina · 6.ª jornada', quando='21 e 22 nov. 2026',
    fonte=('FPB', 'https://www.fpb.pt/noticia/cn1-masculina-grandes-exibicoes-individuais-e-jogos-equilibrados-marcam-6-a-jornada/'),
    jogos=[('Guifões SC', 85, 'Club 5Basket Gondomar', 90),
           ('CBP–TEB', 78, 'CB Viana NORTALUGA', 59),
           ('FAC – Crédito Agrícola', 71, 'SC Vasco da Gama B', 60),
           ('Juvemaia Mecprec', 70, 'FIDES', 68),
           ('SC Beira-Mar', 102, 'Gafanha Rascunhos Urbano', 67),
           ('FC Gaia', 78, 'Académico FC', 65)])

CN1_J7 = dict(
    titulo='CN1 Masculina · 7.ª jornada', quando='28 e 29 nov. 2026',
    fonte=('FPB', 'https://www.fpb.pt/resultados/11442/'),
    jogos=[('Club 5Basket Gondomar', 88, 'CBP–TEB', 98),
           ('GDAS Basket / Forte Store', 78, 'Guifões SC', 81),
           ('CB Viana NORTALUGA', 53, 'FAC – Crédito Agrícola', 44),
           ('SC Vasco da Gama B', 88, 'AJCOD', 71),
           ('AD Sanjoanense', 83, 'Juvemaia Mecprec', 88),
           ('FIDES', 74, 'SC Beira-Mar', 91),
           ('Gafanha Rascunhos Urbano', 58, 'FC Gaia', 92),
           ('Académico FC', 90, 'Olivais FC', 92)])

CN1_J10 = dict(
    titulo='CN1 Masculina · 10.ª jornada', quando='19 e 20 dez. 2026',
    fonte=('FPB', 'https://www.fpb.pt/resultados/11442/'),
    jogos=[('Guifões SC', 84, 'CBP–TEB', 86), ('GDAS Basket / Forte Store', 67, 'CB Viana NORTALUGA', 55),
           ('Club 5Basket Gondomar', 82, 'SC Vasco da Gama B', 71), ('AJCOD', 52, 'FAC – Crédito Agrícola', 90),
           ('SC Beira-Mar', 69, 'FC Gaia', 70), ('Juvemaia Mecprec', 52, 'Olivais FC', 81),
           ('FIDES', 102, 'Académico FC', 94), ('Gafanha Rascunhos Urbano', 83, 'AD Sanjoanense', 81)])

N2 = dict(titulo='2.ª Divisão Masculina · CDJ Régio', quando='20 dez. 2026',
          fonte=('FPB', 'https://www.fpb.pt/ficha-de-jogo/?internalID=415747'),
          jogos=[('Maia Basket B', 67, 'CDJ Régio', 61)])

WA_SVG = ('<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true">'
          '<path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/></svg>')
TEL_HREF = 'tel:+351912988971'


def pedir_html(jogo):
    """Chamada para jogadores e clubes: fotos e highlights do jogo."""
    en = up.quote(f'Hi Freire, I play in {jogo} and I would like photos and highlights.')
    return (f'<div class="cta pedir"><h2>Joga neste jogo? Peça as suas fotos e highlights</h2>'
            '<p class="mut">Para jogadores e clubes das duas equipas. Diga-nos o nome e o número da camisola antes do jogo, para o seguirmos com a câmara.</p>'
            f'<div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn p" href="{wa("fotos e highlights do jogo " + jogo)}">{WA_SVG}WhatsApp</a>'
            f'<a class="btn s" style="background:var(--k)" href="{TEL_HREF}">Ligar 912 988 971</a></div>'
            f'<p class="mut" lang="en">Player? Get photos and highlights of your game. <a class="lk" href="https://wa.me/{WA_NUM}?text={en}">Message us on WhatsApp</a>.</p></div>')


FIMSEMANA = [  # outras competições, equipas do Norte e de Aveiro, 18 a 23 dez. (resultados FPB, 28 dez. 2026; sem jogos a 26 e 27 dez.)
    dict(titulo='Liga Betclic Feminina', quando='Quarta-feira, 23 dez. 2026', fonte=('FPB', 'https://www.fpb.pt/resultados/11445/'),
         jogos=[('SC Coimbrões', 63, 'Esgueira Aveiro ECOVALOR', 84)]),
    dict(titulo='Liga Betclic Masculina', quando='19 dez. 2026', fonte=('FPB', 'https://www.fpb.pt/resultados/11440/'),
         jogos=[('FC Porto', 94, 'UD Oliveirense', 60), ('SL Benfica', 89, 'CD Póvoa ESC Online', 71), ('SC Braga', 94, 'CAB Madeira', 71),
                ('Ovarense GAVEX', 113, 'Portimonense SC', 85), ('Vitória SC', 91, 'Esgueira Aveiro OLI', 78)]),
    dict(titulo='Proliga', quando='19 dez. 2026', fonte=('FPB', 'https://www.fpb.pt/resultados/11441/'),
         jogos=[('Maia Basket', 70, 'Galitos Barreiro ACEDE', 82), ('SC Vasco da Gama', 81, 'ILLIABUM CLUBE/MARGRES', 108),
                ('Basquete Barcelos SANCAR', 67, 'BSA-GALP', 77), ('Sangalhos DC / CRB', 80, 'SL Benfica B', 57),
                ('Ginásio ANTRIX', 75, 'Galitos HELIFLEX', 72)]),
    dict(titulo='2.ª Divisão Masculina', quando='18 a 20 dez. 2026', fonte=('FPB', 'https://www.fpb.pt/resultados/11443/'),
         jogos=[('Maia Basket B', 67, 'CDJ Régio', 61), ('UAA Aroso / Empizinhos', 91, 'ACR Vigorosa', 59), ('CD Aves', 67, 'BC Valença', 75),
                ('Monção BC', 65, 'CAAS Padaria Ribeiro', 68), ('GDB Leça', 73, 'NCR Valongo', 66), ('Mirandela BC', 91, 'Bolacesto / Fullscreen', 69),
                ('FC Porto B', 89, 'Febres Sport Club', 54), ('Campinho', 84, 'AD Sanjoanense B', 39), ('ASSSCC', 61, 'GRIB', 78),
                ('ACR Vale Cambra', 47, 'Naval', 79), ('Esc. Mod. SLBenfica OAZ', 69, 'CD Gumirães', 82)]),
    dict(titulo='Liga Betclic Feminina', quando='19 a 21 dez. 2026', fonte=('FPB', 'https://www.fpb.pt/resultados/11445/'),
         jogos=[('CAB Madeira', 87, 'Basquete Barcelos GIL VICENTE', 80), ('Sanjoanense HELIOTEXTIL', 68, 'GDRAR REMAX Évora', 77),
                ('CDE Francisco Franco CUF', 78, 'Basquete Barcelos GIL VICENTE', 101)]),
    dict(titulo='1.ª Divisão Feminina', quando='19 e 20 dez. 2026', fonte=('FPB', 'https://www.fpb.pt/resultados/11446/'),
         jogos=[('SC Braga', 73, 'CLIP Teams', 68), ('CD Póvoa', 67, 'Galitos FFONSECA', 86), ('CPN ANTARTE', 70, 'Boa Viagem Angra Açores', 56),
                ('Gafanha Reis & Ana', 54, 'Maia Basket', 82), ('Académico FC', 54, 'SC Coimbrões B', 47)]),
    dict(titulo='2.ª Divisão Feminina', quando='19 e 20 dez. 2026', fonte=('FPB', 'https://www.fpb.pt/resultados/11447/'),
         jogos=[('Vitória SC', 71, 'SC Braga B', 61), ('SC Maria da Fonte', 49, 'CDE Francisco Franco B', 95),
                ('Macedo Academy', 19, 'CLIP Teams B', 76), ('Ovarense INTERNUTRI', 69, 'AFM', 80)]),
]

FPB_CN1 = 'https://www.fpb.pt/competicao/11442'
ATUALIZADO = '28 dez. 2026'
# Classificação CN1 Masculina 1.ª fase (FPB, 21 dez. 2026, após 10 jornadas): (equipa, J, V, D, PM, PS, PTS)
CLASS = [
    ('Série A', [('CBP–TEB', 10, 9, 1, 886, 694, 19),
                 ('Club 5Basket Gondomar', 10, 7, 3, 788, 723, 17),
                 ('GDAS Basket / Forte Store', 10, 6, 4, 775, 661, 16),
                 ('SC Vasco da Gama B', 10, 5, 5, 754, 779, 15),
                 ('Guifões SC', 9, 5, 4, 756, 698, 14),
                 ('FAC – Crédito Agrícola', 10, 4, 6, 684, 699, 14),
                 ('CB Viana NORTALUGA', 10, 3, 7, 672, 658, 13),
                 ('AJCOD', 9, 0, 9, 457, 860, 9)]),
    ('Série B', [('FC Gaia', 10, 8, 2, 782, 649, 18),
                 ('SC Beira-Mar', 10, 7, 3, 794, 672, 17),
                 ('Olivais FC', 9, 7, 2, 784, 663, 16),
                 ('Juvemaia Mecprec', 10, 6, 4, 697, 753, 16),
                 ('Académico FC', 10, 5, 5, 861, 833, 15),
                 ('AD Sanjoanense', 9, 3, 6, 662, 728, 12),
                 ('FIDES', 10, 2, 8, 774, 890, 12),
                 ('Gafanha Rascunhos Urbano', 10, 1, 9, 719, 885, 11)]),
]
# Próxima ronda (calendário FPB): (dia, hora, casa, fora, série, pavilhão, localidade)
PROX_CN1 = [
    ('Sáb. 9 jan.', '15:30', 'AD Sanjoanense', 'FC Gaia', 'Série B', 'Pav. Mun. Paulo Pinto', 'São João da Madeira'),
    ('Sáb. 9 jan.', '16:30', 'Club 5Basket Gondomar', 'GDAS Basket / Forte Store', 'Série A', 'Pav. Mun. São Pedro da Cova', 'São Pedro da Cova'),
    ('Sáb. 9 jan.', '18:30', 'Académico FC', 'Juvemaia Mecprec', 'Série B', 'Pav. Mário Navega', 'Porto'),
    ('Sáb. 9 jan.', '18:30', 'Olivais FC', 'SC Beira-Mar', 'Série B', 'Pav. Eng.º Augusto Correia', 'Coimbra'),
    ('Sáb. 9 jan.', '18:30', 'Gafanha Rascunhos Urbano', 'FIDES', 'Série B', 'Pav. Desportivo da Gafanha', 'Gafanha da Nazaré'),
    ('Sáb. 9 jan.', '21:00', 'FAC – Crédito Agrícola', 'Guifões SC', 'Série A', 'Pav. Mun. de Famalicão', 'Vila Nova de Famalicão'),
    ('Sáb. 9 jan.', '21:30', 'CB Viana NORTALUGA', 'AJCOD', 'Série A', 'Pav. Mun. de Santa Maria Maior', 'Viana do Castelo'),
    ('Dom. 10 jan.', '11:45', 'SC Vasco da Gama B', 'CBP–TEB', 'Série A', 'Parque das Camélias', 'Porto'),
    ('Dom. 10 jan.', '16:30', 'AJCOD', 'Guifões SC', 'Série A', 'Pav. Eng.º António Maia', 'Guifões'),
]
# Melhores marcadores das equipas do Norte e de Aveiro (FPB, estatística de atletas, totais após 10 jornadas, 21 dez. 2026):
# (atleta, equipa, J, PTS, RT, AS)
MARC = [('Paul Johnson', 'Gafanha Rascunhos Urbano', 10, 257, 55, 37),
        ('Jacquelino Mendonça', 'SC Beira-Mar', 10, 219, 132, 7),
        ('Zach Smith', 'Juvemaia Mecprec', 10, 182, 44, 39),
        ('Tiago Pires', 'Académico FC', 10, 177, 69, 67),
        ('Elton Mangueira', 'SC Vasco da Gama B', 10, 175, 57, 39)]
# Destaques: (número, título, texto)
DEST = [('9–1', 'CBP–TEB segura o 1.º lugar da Série A', 'Ganhou em Guifões por 86-84 e soma 9 vitórias em 10 jogos. Volta a jogar no domingo, 10 de janeiro, às 11:45, no Porto, com o SC Vasco da Gama B.'),
        ('25,7', 'Paul Johnson é o melhor marcador da CN1', 'O atleta do Gafanha Rascunhos Urbano soma 257 pontos em 10 jogos. No sábado, fez 31 na primeira vitória da equipa.'),
        ('132', 'Os ressaltos de Jacquelino Mendonça', 'O atleta do SC Beira-Mar soma 132 ressaltos em 10 jogos. Só ao FC Gaia, no sábado, foram 19.'),
        ('8–2', 'FC Gaia isolado no topo da Série B', 'Ganhou em Aveiro ao SC Beira-Mar por 70-69 e deixou de partilhar o 1.º lugar. A 9 de janeiro, joga em São João da Madeira.')]

# Coberturas do Norte Basket (fotos da Usina; menores só com autorização)
COBS = [dict(titulo='CD José Régio 64–69 Naval · Taça', quando='Domingo, 29 nov. 2026 · 14:45 · Pavilhão de Desportos de Vila do Conde',
             texto='O Naval venceu por 69-64, na 3.ª eliminatória da Taça de Portugal. O Régio ainda passou para a frente no último período, mas o Naval ganhou nas tabelas (43-18 ressaltos) e no garrafão (40-20). Gonçalo Barbosa fez 32 pontos e Harrison Oriakhi 21; no Régio, Afonso Gonçalves marcou 16, Diego Sousa 14 e Miguel Lessa 13. Fonte: ficha de jogo da FPB.',
             fotos=[('/cdjregio/img/taca-naval-24', 'Jogadores do Naval celebram a vitória junto ao banco'),
                    ('/cdjregio/img/taca-naval-25', 'Lance livre no último período do CD José Régio × Naval'),
                    ('/cdjregio/img/taca-naval-20', 'Mendes, do CD José Régio, ataca o cesto entre a defesa do Naval'),
                    ('/cdjregio/img/taca-naval-21', 'Penetração do CD José Régio no 3.º período'),
                    ('/cdjregio/img/taca-naval-19', 'Lançamento do Naval junto ao cesto no 2.º período'),
                    ('/cdjregio/img/taca-naval-16', 'Ressalto disputado no 2.º período do CD José Régio × Naval'),
                    ('/cdjregio/img/taca-naval-17', 'Base do CD José Régio a organizar o ataque'),
                    ('/cdjregio/img/taca-naval-14', 'O n.º 21 do CD José Régio ataca a defesa do Naval'),
                    ('/cdjregio/img/taca-naval-11', 'Lançamento junto ao cesto do CD José Régio no 2.º período'),
                    ('/cdjregio/img/taca-naval-12', 'Penetração do CD José Régio entre a defesa do Naval'),
                    ('/cdjregio/img/taca-naval-8', 'Cesto no jogo CD José Régio × Naval'),
                    ('/cdjregio/img/taca-naval-9', 'Lance livre do CD José Régio'),
                    ('/cdjregio/img/taca-naval-5', 'Desconto de tempo do CD José Régio no 1.º período'),
                    ('/cdjregio/img/taca-naval-6', 'Ataque do CD José Régio, com o n.º 21 com a bola, frente à defesa do Naval'),
                    ('/cdjregio/img/taca-naval-7', 'Transição no jogo CD José Régio × Naval'),
                    ('/cdjregio/img/taca-naval-1', 'Aquecimento do CD José Régio no Pavilhão de Desportos de Vila do Conde'),
                    ('/cdjregio/img/taca-naval-2', 'Lançamento no aquecimento do CD José Régio'),
                    ('/cdjregio/img/taca-naval-3', 'Aquecimento do Naval, de branco e azul'),
                    ('/cdjregio/img/taca-naval-4', 'Jogadores do Naval no aquecimento')],
             link='https://usinavideos.pt/cdjregio/', story='/web-stories/nb-cdjr-naval-2026-11-29/', galeria='galerias/cdjregio-naval-taca-2026/')]

# Agenda: (dia, hora, casa, fora, competição, local)
AGENDA = [  # jogos em casa das equipas do Norte, 29 dez. a 10 jan. (calendário FPB, confirmado a 28 dez. 2026); Aveiro só nas Ligas Betclic
    ('Ter. 29 dez.', '20:00', 'FC Porto', 'Queluz | O Nosso Prego', 'Liga Betclic Masculina', 'Dragão Arena, Porto'),
    ('Ter. 29 dez.', '21:00', 'CD Póvoa ESC Online', 'Esgueira Aveiro OLI', 'Liga Betclic Masculina', 'Pav. do CD Póvoa, Póvoa de Varzim'),
    ('Ter. 29 dez.', '21:00', 'SC Braga', 'Ovarense GAVEX', 'Liga Betclic Masculina', 'AMCO Arena, Braga'),
    ('Ter. 29 dez.', '21:00', 'Sanjoanense HELIOTEXTIL', 'SL Benfica', 'Liga Betclic Feminina', 'Pav. Mun. Paulo Pinto, São João da Madeira'),
    ('Qua. 30 dez.', '21:00', 'UD Oliveirense', 'Portimonense SC', 'Liga Betclic Masculina', 'Simoldes Arena, Oliveira de Azeméis'),
    ('Qua. 30 dez.', '21:00', 'Esgueira Aveiro ECOVALOR', 'CRC Quinta dos Lombos', 'Liga Betclic Feminina', 'Pav. OLI, Esgueira'),
    ('Dom. 3 jan.', '11:00', 'Vitória SC', 'CAB Madeira', 'Liga Betclic Masculina', 'Pav. Unidade Vimaranense, Guimarães'),
    ('Dom. 3 jan.', '11:30', 'Basquete Barcelos SANCAR', 'Ginásio ANTRIX', 'Proliga', 'Esc. Sec. de Barcelos, Barcelos'),
    ('Dom. 3 jan.', '16:00', 'SC Coimbrões', 'Sporting CP', 'Liga Betclic Feminina', 'Pav. Mun. de Coimbrões, Vila Nova de Gaia'),
    ('Dom. 3 jan.', '18:00', 'Basquete Barcelos GIL VICENTE', 'Esgueira Aveiro ECOVALOR', 'Liga Betclic Feminina', 'Esc. Sec. de Barcelos, Barcelos'),
    ('Qua. 6 jan.', '21:30', 'CLIP Teams B', 'Maia Basket B', '2.ª Divisão Feminina', 'Colégio Luso Internacional do Porto, Porto'),
    ('Sex. 8 jan.', '21:30', 'SC Coimbrões', 'GDESSA Barreiro', 'Liga Betclic Feminina', 'Pav. Mun. de Coimbrões, Vila Nova de Gaia'),
    ('Sáb. 9 jan.', '15:00', 'GD Bolacesto', 'CDE Francisco Franco B', '2.ª Divisão Feminina', 'Pav. Mun. Prof. Miranda de Carvalho, Vilar de Andorinho'),
    ('Sáb. 9 jan.', '16:00', 'Maia Basket', 'Galitos HELIFLEX', 'Proliga', 'Pav. Mun. Nortecoope, Maia'),
    ('Sáb. 9 jan.', '16:30', 'Club 5Basket Gondomar', 'GDAS Basket / Forte Store', 'CN1 Masculina', 'Pav. Mun. São Pedro da Cova, São Pedro da Cova'),
    ('Sáb. 9 jan.', '16:30', 'CLIP Teams', 'Gafanha Reis & Ana', '1.ª Divisão Feminina', 'Colégio Luso Internacional do Porto, Porto'),
    ('Sáb. 9 jan.', '16:30', 'ATC', 'Club Sport Marítimo/CAB', '2.ª Divisão Feminina', 'Pav. de Vermoim, Vermoim'),
    ('Sáb. 9 jan.', '18:00', 'Ovarense GAVEX', 'Vitória SC', 'Liga Betclic Masculina', 'Arena de Ovar, Ovar'),
    ('Sáb. 9 jan.', '18:00', 'SC Braga', 'CPN ANTARTE', '1.ª Divisão Feminina', 'AMCO Arena, Braga'),
    ('Sáb. 9 jan.', '18:15', 'Maia Basket', 'SC Coimbrões B', '1.ª Divisão Feminina', 'Pav. Mun. Nortecoope, Maia'),
    ('Sáb. 9 jan.', '18:30', 'SC Vasco da Gama', 'Clube Basket Queluz', 'Proliga', 'Parque das Camélias, Porto'),
    ('Sáb. 9 jan.', '18:30', 'Académico FC', 'Juvemaia Mecprec', 'CN1 Masculina', 'Pav. Mário Navega, Porto'),
    ('Sáb. 9 jan.', '18:30', 'CLIP Teams B', 'Guifões SC', '2.ª Divisão Feminina', 'Colégio Luso Internacional do Porto, Porto'),
    ('Sáb. 9 jan.', '18:30', 'CBP', 'AD Sanjoanense B', '2.ª Divisão Feminina', 'Pav. Centro Escolar, Penafiel'),
    ('Sáb. 9 jan.', '20:15', 'GDB Leça', 'Mirandela BC / O CERDOURA', '2.ª Divisão Masculina', 'Centro de Desportos e Congressos de Matosinhos, Matosinhos'),
    ('Sáb. 9 jan.', '20:45', 'Juvemaia ACDC', 'NCR Valongo / VALETEL', '2.ª Divisão Feminina', 'Pav. Mun. Nogueira da Maia, Nogueira da Maia'),
    ('Sáb. 9 jan.', '21:00', 'Esgueira Aveiro OLI', 'Sporting CP', 'Liga Betclic Masculina', 'Pav. OLI, Esgueira'),
    ('Sáb. 9 jan.', '21:00', 'FAC - Crédito Agrícola', 'Guifões SC', 'CN1 Masculina', 'Pav. Mun. de Famalicão, Vila Nova de Famalicão'),
    ('Sáb. 9 jan.', '21:00', 'CDJ Régio', 'Monção BC', '2.ª Divisão Masculina', 'Pav. de Desportos de Vila do Conde, Vila do Conde'),
    ('Sáb. 9 jan.', '21:00', 'BC Valença', 'Maia Basket B', '2.ª Divisão Masculina', 'Pav. Mun. de Valença, Valença'),
    ('Sáb. 9 jan.', '21:00', 'BC Limiense', 'UAA Aroso / Empizinhos', '2.ª Divisão Masculina', 'Pav. Mun. de Ponte de Lima, Ponte de Lima'),
    ('Sáb. 9 jan.', '21:00', 'ACR Vigorosa', 'CD Aves', '2.ª Divisão Masculina', 'EB 2/3 Prof. Napoleão de Sousa Marques, Trofa'),
    ('Sáb. 9 jan.', '21:00', 'GDAS Basket', 'CB Viana TINTAS BRICOR', '2.ª Divisão Feminina', 'Pav. Esc. André Soares, Braga'),
    ('Sáb. 9 jan.', '21:00', 'CTM Vila Pouca Aguiar', 'AC Astromil', '2.ª Divisão Feminina', 'Pav. Desp. Dr. Gomes da Costa, Vila Pouca de Aguiar'),
    ('Sáb. 9 jan.', '21:30', 'Académico FC', 'CD Póvoa', '1.ª Divisão Feminina', 'Pav. Mário Navega, Porto'),
    ('Sáb. 9 jan.', '21:30', 'CB Viana NORTALUGA', 'AJCOD', 'CN1 Masculina', 'Pav. Mun. de Santa Maria Maior, Viana do Castelo'),
    ('Dom. 10 jan.', '11:00', 'Vitória SC', 'CPN B ANTARTE', '2.ª Divisão Feminina', 'Pav. Unidade Vimaranense, Guimarães'),
    ('Dom. 10 jan.', '11:45', 'SC Vasco da Gama B', 'CBP - TEB', 'CN1 Masculina', 'Parque das Camélias, Porto'),
    ('Dom. 10 jan.', '16:30', 'Club 5Basket JBL M&PUB', 'SC Braga B', '2.ª Divisão Feminina', 'Pav. Mun. São Pedro da Cova, São Pedro da Cova'),
    ('Dom. 10 jan.', '17:30', 'SC Maria da Fonte', 'BC Limiense', '2.ª Divisão Feminina', 'Esc. Sec. da Póvoa de Lanhoso, Póvoa de Lanhoso'),
    ('Dom. 10 jan.', '18:00', 'GDBL/Pousadinha Paradela', 'AAUTAD', '2.ª Divisão Feminina', 'Centro de Desportos e Congressos de Matosinhos, Matosinhos'),
    ('Dom. 10 jan.', '18:30', 'CAAS Padaria Ribeiro', 'NCR Valongo/Comida c Amor', '2.ª Divisão Masculina', 'Pav. Salesianos do Porto, Porto'),
    ('Dom. 10 jan.', '20:30', 'UAA Aroso / Sporvap Audi', 'Maia Basket B', '2.ª Divisão Feminina', 'EB 2/3 Manoel de Oliveira, Porto'),
    ('Dom. 10 jan.', '21:00', 'Bolacesto / Fullscreen', 'SC Muya', '2.ª Divisão Masculina', 'Pav. Mun. Fernando Gomes, Vila Nova de Gaia'),
]

# Vídeos já publicados pela Usina (canal Dicas do Freire): (id, título, legenda)
VIDEOS = [
    ('jUo3oM6uT3s', 'CDJ Régio 70–56 CD Aves', 'Melhores momentos · 12 dez. 2026'),
    ('W928uxPDX6U', 'CDJ Régio 78–74 Beira-Mar', 'Afundanços e o 3.º lugar · fev. 2026'),
    ('YHqB45YwLjc', 'CDJ Régio 75–73 Benfica OA', 'Apuramento para a 2.ª fase · jan. 2026'),
    ('wd4Ms8ICggc', 'CDJ Régio × GDB Leça', 'Melhores momentos · nov. 2025'),
    ('0zziUdQ3Mw0', 'CD José Régio 63–81 CPN', 'Nacional 1.ª Divisão Feminina · out. 2025'),
]

SERVICOS = [
    ('Highlight reel de atleta', 'Os melhores lances de uma época num vídeo curto, pronto para enviar a treinadores e clubes.'),
    ('Perfil de atleta', 'Página com vídeo, dados do jogador e contactos, para recrutamento.'),
    ('Cobertura de jogo', 'Fotografia, lances em vídeo e resumo publicado no próprio fim de semana.'),
    ('Transmissão em direto', 'Jogo em direto no YouTube, com placar e grafismo do clube.'),
    ('Fotografia', 'Reportagem fotográfica de jogos, apresentações e eventos do clube.'),
    ('Redes sociais do clube', 'Agenda, resultados e vídeos publicados todas as semanas.'),
    ('Vídeo para patrocinadores', 'Peças institucionais que mostram a marca do patrocinador em campo.'),
]

BOX_TACA = dict(
    fonte='https://www.fpb.pt/ficha-de-jogo/?internalID=422687',
    equipas=[
        ('CD José Régio · treinador Hélder Evangelista', [
            ('6', 'Afonso Gonçalves', '33:12', 16, 3, 2, 18), ('11', 'Diego Sousa', '36:55', 14, 4, 5, 18),
            ('44', 'Miguel Lessa', '28:48', 13, 4, 3, 17.5), ('21', 'Diogo Mendes', '40:00', 10, 2, 5, 6),
            ('2', 'Vasco Azevedo', '29:53', 8, 2, 2, 5.5), ('16', 'Pedro Lima', '24:17', 3, 0, 0, -3),
            ('15', 'Aristides Paris', '06:55', 0, 2, 1, 1.5)]),
        ('Naval · treinador Jorge Dias', [
            ('14', 'Gonçalo Barbosa', '33:16', 32, 12, 1, 40.5), ('13', 'Harrison Oriakhi', '29:24', 21, 10, 3, 28),
            ('44', 'José Carvalhal', '32:08', 8, 8, 3, 15.5), ('11', 'Ryan Montoya', '34:48', 6, 3, 6, 9.5),
            ('27', 'Guilherme Aroso', '12:58', 2, 1, 0, -1), ('9', 'Francisco Pinto', '23:43', 0, 2, 3, -1.5),
            ('6', 'Rui Craveiro', '12:10', 0, 2, 0, -3), ('22', 'Martim Carvalhal', '11:04', 0, 1, 0, -3),
            ('7', 'Duarte Gomes', '05:19', 0, 1, 1, 2.5), ('24', 'Rodrigo Pereira', '05:10', 0, 0, 0, -1)]),
    ],
    equipa=[('Ressaltos', 18, 43), ('Ressaltos ofensivos', 6, 16), ('Pontos no garrafão', 20, 40), ('Pontos de 2.ª oportunidade', 5, 16),
            ('Perdas de bola', 13, 25), ('Pontos após perdas de bola', 20, 8), ('Pontos do banco', 16, 2), ('Triplos', '10/28', '5/17')])


def boxscore(bx):
    out = ''
    for nome, js in bx['equipas']:
        rows = ''.join(f'<tr><td class="p">{n}</td><td class="e">{e(j)}</td><td class="hide">{m}</td><td class="pts">{pt}</td><td>{tr}</td><td>{a}</td>'
                       f'<td class="hide">{str(v).replace(".", ",")}</td></tr>' for n, j, m, pt, tr, a, v in js)
        out += (f'<div class="scroll" style="margin-top:24px"><table class="cls"><caption>{e(nome)}</caption><thead><tr><th>#</th><th>Atleta</th>'
                f'<th class="hide">Min</th><th>Pts</th><th>Ress</th><th>Ast</th><th class="hide">Val</th></tr></thead><tbody>{rows}</tbody></table></div>')
    rows = ''.join(f'<tr><td class="e">{e(k)}</td><td class="pts">{a}</td><td>{b}</td></tr>' for k, a, b in bx['equipa'])
    out += (f'<div class="scroll" style="margin-top:24px"><table class="cls"><caption>Números das equipas</caption><thead><tr><th>Estatística</th>'
            f'<th>Régio</th><th>Naval</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="src">Fonte: <a href="{bx["fonte"]}">ficha oficial do jogo, FPB</a></p>')
    return out


GAL_TACA = [('/cdjregio/img/taca-naval-24', 'Jogadores do Naval celebram a vitória junto ao banco'),
    ('/cdjregio/img/taca-naval-66', 'Afundanço de Harrison Oriakhi, n.º 13 do Naval, por cima da defesa do CD José Régio, com Ryan Montoya (11) a acompanhar'),
    ('/cdjregio/img/taca-naval-34', 'Harrison Oriakhi, n.º 13 do Naval, finaliza junto ao cesto na 1.ª parte'),
    ('/cdjregio/img/taca-naval-28', 'Harrison Oriakhi, n.º 13 do Naval, lança sobre a defesa do CD José Régio na 1.ª parte'),
    ('/cdjregio/img/taca-naval-29', 'A bola a caminho do cesto e a luta pelo ressalto entre Oriakhi e a defesa do CD José Régio'),
    ('/cdjregio/img/taca-naval-30', 'Harrison Oriakhi, n.º 13 do Naval, solta a bola por cima da defesa do CD José Régio'),
    ('/cdjregio/img/taca-naval-31', 'Lançamento exterior do Naval sobre a defesa do CD José Régio'),
    ('/cdjregio/img/taca-naval-32', 'Ryan Montoya, n.º 11 do Naval, lança de longe; Oriakhi (13) e Francisco Pinto (9) lutam pela posição no garrafão'),
    ('/cdjregio/img/taca-naval-33', 'A bola a entrar no cesto, com Gonçalo Barbosa (14) e Ryan Montoya (11) a acompanhar o lance'),
    ('/cdjregio/img/taca-naval-27', 'Placar final no Pavilhão de Desportos de Vila do Conde: CD José Régio 64, Naval 69'),
    ('/cdjregio/img/taca-naval-20', 'Mendes, do CD José Régio, ataca o cesto entre a defesa do Naval'),
    ('/cdjregio/img/taca-naval-12', 'Penetração do CD José Régio entre a defesa do Naval'),
    ('/cdjregio/img/taca-naval-21', 'Penetração do CD José Régio no 3.º período'),
    ('/cdjregio/img/taca-naval-13', 'Transição do Naval no 2.º período'),
    ('/cdjregio/img/taca-naval-23', 'Lançamento do Naval no último período'),
    ('/cdjregio/img/taca-naval-17', 'Base do CD José Régio a organizar o ataque'),
    ('/cdjregio/img/taca-naval-14', 'O n.º 21 do CD José Régio ataca a defesa do Naval'),
    ('/cdjregio/img/taca-naval-6', 'Ataque do CD José Régio frente à defesa do Naval'),
    ('/cdjregio/img/taca-naval-26', 'Desconto de tempo do CD José Régio no último período'),
    ('/cdjregio/img/taca-naval-19', 'Lançamento do Naval junto ao cesto no 2.º período'),
    ('/cdjregio/img/taca-naval-35', 'Diego Sousa, n.º 11 do CD José Régio, lança de longe sobre Rui Craveiro (6), do Naval'),
    ('/cdjregio/img/taca-naval-36', 'A bola de Diego Sousa (11) a caminho do cesto, com o relógio de posse nos 9 segundos'),
    ('/cdjregio/img/taca-naval-37', 'Lance livre do CD José Régio, com Gonçalo Barbosa (14) e Rui «Ruca» Craveiro (6) à espera do ressalto'),
    ('/cdjregio/img/taca-naval-38', 'O lance livre do CD José Régio entra; Barbosa (14), Martim Carvalhal (22), Ruca (6) e Diogo Mendes (21) no garrafão'),
    ('/cdjregio/img/taca-naval-39', 'Penetração do CD José Régio entre a defesa do Naval, com Oriakhi (13) e Martim Carvalhal (22); Miguel Lessa (44) e Diogo Mendes (21) acompanham'),
    ('/cdjregio/img/taca-naval-40', 'Diego Sousa, n.º 11 do CD José Régio, lança no limite da posse, com 3,1 segundos no relógio'),
    ('/cdjregio/img/taca-naval-41', 'Miguel Lessa, n.º 44 do CD José Régio, finaliza junto ao cesto, com Aristides Paris (15) e Diego Sousa (11) a acompanhar'),
    ('/cdjregio/img/taca-naval-42', 'Ryan Montoya, n.º 11 do Naval, lança o contra-ataque; Afonso Gonçalves, o «Pikachu» (6), e Diogo Mendes (21) recuam na defesa do CD José Régio'),
    ('/cdjregio/img/taca-naval-43', 'Ryan Montoya, n.º 11 do Naval, procura o passe sobre Afonso Gonçalves (6); Oriakhi (13) luta pela posição com Miguel Lessa (44), do CD José Régio'),
    ('/cdjregio/img/taca-naval-44', 'Harrison Oriakhi, do Naval, lança por cima da defesa do CD José Régio, com Aristides Paris (15) e Diogo Mendes (21) a acompanhar'),
    ('/cdjregio/img/taca-naval-45', 'Ryan Montoya, n.º 11 do Naval, na defesa individual ao base do CD José Régio'),
    ('/cdjregio/img/taca-naval-46', 'Ryan Montoya (11) passa pelo Pikachu (6) em drible, com Harrison Oriakhi (13) a dar apoio no ataque do Naval'),
    ('/cdjregio/img/taca-naval-47', 'Vasco Azevedo, n.º 2 do CD José Régio, ataca o cesto entre Oriakhi (13), Francisco Pinto (9) e Barbosa (14)'),
    ('/cdjregio/img/taca-naval-48', 'Gonçalo Barbosa, n.º 14 do Naval, sobe à bola entre Pedro Lima (16), Miguel Lessa (44) e o Pikachu (6), do CD José Régio'),
    ('/cdjregio/img/taca-naval-49', 'Gonçalo Barbosa, n.º 14 do Naval, finaliza na passada perante Vasco Azevedo (2), Afonso Gonçalves (6) e a defesa do CD José Régio'),
    ('/cdjregio/img/taca-naval-50', 'A bola de Gonçalo Barbosa (14) entra no cesto; Vasco Azevedo (2), Afonso Gonçalves (6) e Oriakhi acompanham o lance'),
    ('/cdjregio/img/taca-naval-51', 'Desconto de tempo do Naval: o treinador Jorge Dias com Guilherme Aroso (27), Gonçalo Barbosa (14) e Ryan Montoya (11)'),
    ('/cdjregio/img/taca-naval-52', 'Ryan Montoya, n.º 11 do Naval, ataca em drible perante a defesa do CD José Régio'),
    ('/cdjregio/img/taca-naval-53', 'Lançamento de três do CD José Régio, contestado por Ryan Montoya (11); Barbosa (14), Oriakhi (13) e José Carvalhal (44) acompanham'),
    ('/cdjregio/img/taca-naval-54', 'Afonso Gonçalves, o «Pikachu» (6), passa a bola perante a defesa de Ryan Montoya (11)'),
    ('/cdjregio/img/taca-naval-55', 'Gonçalo Barbosa, n.º 14 do Naval, lança por cima da defesa do CD José Régio, com 4:22 no relógio'),
    ('/cdjregio/img/taca-naval-56', 'Afonso Gonçalves, o «Pikachu» (6), passa por cima da defesa de Ryan Montoya (11)'),
    ('/cdjregio/img/taca-naval-57', 'Lançamento de três do CD José Régio por cima de Ryan Montoya (11), com Barbosa (14) e Vasco Azevedo (2) a acompanhar'),
    ('/cdjregio/img/taca-naval-58', 'Ryan Montoya, n.º 11 do Naval, na linha de lance livre, com Ruca (6), Vasco Azevedo (2) e Diego Sousa (11) do CD José Régio à espera'),
    ('/cdjregio/img/taca-naval-59', 'Afonso Gonçalves, o «Pikachu» (6), na linha de lance livre; Vasco Azevedo (2), Diogo Mendes (21), Martim Carvalhal (22), Barbosa (14) e Aroso (27) à espera'),
    ('/cdjregio/img/taca-naval-60', 'Diogo Mendes, n.º 21 do CD José Régio, ataca o cesto entre Ryan Montoya (11), Martim Carvalhal (22) e Rodrigo Pereira (24), do Naval'),
    ('/cdjregio/img/taca-naval-61', 'Desconto de tempo do CD José Régio: o treinador Hélder Evangelista desenha a jogada para Pedro Lima (16), Pikachu (6), Vasco Azevedo (2), Diogo Mendes (21) e Diego Sousa (11)'),
    ('/cdjregio/img/taca-naval-62', 'Os últimos lances livres do Naval, com 64-67 no marcador e 0,8 segundos para o fim, no Pavilhão de Desportos de Vila do Conde'),
    ('/cdjregio/img/taca-naval-63', 'A bola a caminho do cesto no último lance livre do Naval; Diego Sousa (11), Diogo Mendes (21), Aristides Paris (15) e Pikachu (6) acompanham'),
    ('/cdjregio/img/taca-naval-64', 'O marcador eletrónico no fim: CD José Régio 64, Naval 69, com os pontos de cada atleta'),
    ('/cdjregio/img/taca-naval-65', 'Ryan Montoya (11) e Harrison Oriakhi (13), do Naval, no fim do jogo, com o 64-69 no marcador'),
    ('/cdjregio/img/taca-naval-67', 'Harrison Oriakhi (13) e Miguel Lessa (44) disputam a bola no ar, o duelo mais forte do jogo; Pedro Lima (16) e Diego Sousa (11) acompanham'),
    ('/cdjregio/img/taca-naval-68', 'A bola a caminho do cesto, vista do campo inteiro: Barbosa (14), Duarte Gomes (7), José Carvalhal (44) e Ryan Montoya (11), do Naval, e Diogo Mendes (21), do CD José Régio'),
    ('/cdjregio/img/taca-naval-69', 'Lançamento em flutuação do CD José Régio por cima de Rui Craveiro (6), com Aristides Paris (15), Barbosa (14) e Martim Carvalhal (22) a acompanhar'),
    ('/cdjregio/img/taca-naval-70', 'Harrison Oriakhi (13) lança de meia distância por cima de Miguel Lessa (44); Martim Carvalhal (22) acompanha'),
    ('/cdjregio/img/taca-naval-71', 'Miguel Lessa, n.º 44 do CD José Régio, lança em suspensão por cima de Francisco Pinto (9), do Naval; Barbosa (14), Oriakhi e José Carvalhal (44) acompanham'),
    ('/cdjregio/img/taca-naval-72', 'Afonso Gonçalves, o «Pikachu», ataca em velocidade perseguido por Ryan Montoya (11); Miguel Lessa (44) acompanha'),
    ('/cdjregio/img/taca-naval-73', 'Harrison Oriakhi (13) afunda por cima de Miguel Lessa (44); Barbosa (14), Diego Sousa (11) e Diogo Mendes (21) no garrafão'),
    ('/cdjregio/img/taca-naval-74', 'Harrison Oriakhi (13) afunda por cima de Aristides Paris (15); Diego Sousa (11), Pikachu (6) e Francisco Pinto (9) acompanham'),
    ('/cdjregio/img/taca-naval-75', 'Interceção de Ryan Montoya (11): o base do Naval estica-se e rouba a bola; Oriakhi (13), Barbosa (14), Diogo Mendes (21) e Vasco Azevedo (2) acompanham'),
    ('/cdjregio/img/taca-naval-76', 'Harrison Oriakhi (13) finaliza em bandeja entre Diego Sousa (11), Miguel Lessa (44) e Diogo Mendes (21); José Carvalhal (44) e Ryan Montoya (11) acompanham'),
    ('/cdjregio/img/taca-naval-77', 'Vasco Azevedo (2), do CD José Régio, finaliza em bandeja por cima de Barbosa (14); Ruca (6) e Ryan Montoya (11) acompanham'),
    ('/cdjregio/img/taca-naval-78', 'Miguel Lessa (44) lança em gancho no garrafão, com Aristides Paris (15); Ruca (6), Ryan Montoya (11) e Guilherme Aroso (27) acompanham'),
    ('/cdjregio/img/taca-naval-79', 'Vasco Azevedo (2) lança de três por cima de Rodrigo Pereira (24); Ruca (6), Pedro Lima (16), Diogo Mendes (21) e Martim Carvalhal (22) acompanham'),
    ('/cdjregio/img/taca-naval-80', 'Mais um ressalto na conta de Harrison Oriakhi (13), que fechou com 10; Barbosa (14) e José Carvalhal (44) acompanham')]


TACA_29 = dict(titulo='Taça de Portugal · 3.ª eliminatória', quando='29 nov. 2026 · Vila do Conde', fonte=('ficha de jogo FPB', 'https://www.fpb.pt/ficha-de-jogo/?internalID=422687'),
               jogos=[('CD José Régio', 64, 'Naval', 69)])

LB_J8 = dict(titulo='Liga Betclic Masculina · 8.ª jornada', quando='28 e 29 nov. 2026 · equipas da casa à esquerda',
             fonte=('notícias FPB', 'https://www.fpb.pt/noticia/sl-benfica-e-fc-porto-triunfam-em-casa-no-fecho-da-8-a-jornada-da-liga-betclic-masculina/'),
             jogos=[('FC Porto', 83, 'CD Póvoa / ESC Online', 74), ('UD Oliveirense', 84, 'Vitória SC', 85),
                    ('Queluz O Nosso Prego', 82, 'SC Braga', 76), ('Esgueira Aveiro OLI', 82, 'CAB Madeira', 86),
                    ('SL Benfica', 88, 'Ovarense GAVEX', 85)])

LB_CLASS = [('FC Porto', 11, 10, 1, 1018, 876, 21),
            ('SL Benfica', 11, 10, 1, 985, 825, 21),
            ('Ovarense GAVEX', 11, 9, 2, 997, 858, 20),
            ('UD Oliveirense', 11, 7, 4, 995, 959, 18),
            ('Sporting CP', 11, 6, 5, 928, 860, 17),
            ('SC Braga', 11, 6, 5, 972, 914, 17),
            ('Queluz | O Nosso Prego', 11, 6, 5, 940, 966, 17),
            ('CD Póvoa ESC Online', 11, 4, 7, 792, 862, 15),
            ('Vitória SC', 11, 4, 7, 808, 926, 15),
            ('CAB Madeira', 11, 3, 8, 903, 944, 14),
            ('Portimonense SC', 11, 1, 10, 849, 1011, 12),
            ('Esgueira Aveiro OLI', 11, 0, 11, 883, 1069, 11)]
LB_PROX = [('Ter. 29 dez.', '20:00', 'FC Porto', 'Queluz | O Nosso Prego', 'casa'), ('Ter. 29 dez.', '21:00', 'CD Póvoa ESC Online', 'Esgueira Aveiro OLI', 'casa'),
           ('Sáb. 9 jan.', '15:00', 'SL Benfica', 'FC Porto', 'fora'), ('Sáb. 9 jan.', '16:00', 'CAB Madeira', 'CD Póvoa ESC Online', 'fora')]


def liga_betclic():
    dest = ('FC Porto', 'CD Póvoa ESC Online')
    rows = ''.join(f'<tr{" class=\"hl\"" if t in dest else ""}><td class="p">{i}</td><td class="e">{e(t)}</td><td>{j}</td><td>{v}</td><td>{d}</td>'
                   f'<td class="hide">{pm - ps:+d}</td><td class="pts">{pt}</td></tr>' for i, (t, j, v, d, pm, ps, pt) in enumerate(LB_CLASS, 1))
    tab = ('<div class="scroll"><table class="cls"><caption>Liga Betclic Masculina · após 11 jornadas</caption>'
           '<thead><tr><th>#</th><th>Equipa</th><th>J</th><th>V</th><th>D</th><th class="hide">Dif.</th><th>Pts</th></tr></thead>'
           f'<tbody>{rows}</tbody></table></div>')
    prox = ''.join(f'<li{" class=\"casa\"" if c == "casa" else ""}><span class="d">{e(d)}<span>{e(h)}</span></span><span><span class="j">{e(a)} × {e(b)}</span>'
                   f'<span class="meta" style="display:block">{"Jogo em casa no Norte" if c == "casa" else "Fora"}</span></span></li>' for d, h, a, b, c in LB_PROX)
    return f"""<section id="liga-betclic"><div class="wrap">
<div class="head"><h2>FC Porto e CD Póvoa na Liga Betclic</h2></div>
<p class="mut" style="margin-top:8px">O FC Porto lidera a Liga Betclic Masculina, com 10 vitórias em 11 jogos e os mesmos pontos do SL Benfica, depois de ganhar à UD Oliveirense por 94-60. O CD Póvoa ESC Online perdeu em Lisboa com o SL Benfica (89-71) e é 8.º, com 4 vitórias. Classificação e calendário da FPB, atualizados a {ATUALIZADO}.</p>
<div class="duo" style="margin-top:24px"><div>{tab}</div>
<div><h3 style="margin-bottom:12px">Próximos jogos</h3><ul class="agenda prox">{prox}</ul>
<p class="src">Fonte: <a href="https://www.fpb.pt/calendario/11440/">calendário FPB</a> · <a href="https://www.fpb.pt/classificacao/11440/">classificação FPB</a></p>
<p style="margin-top:16px"><a class="btn s" href="equipas/">Ver todas as equipas do Norte, masculino e feminino</a></p></div></div>
</div></section>
"""

SEL_GEO = dict(titulo='Qualificação Mundial 2027 · Grupo I · 4.ª jornada', quando='29 nov. 2026 · Tbilisi',
             fonte=('Lusa / RTP', 'https://www.rtp.pt/noticias/mundo/portugal-perde-na-georgia-e-fica-ainda-mais-distante-do-mundial2027-de-basquetebol_d1782397'),
             jogos=[('Geórgia', 92, 'Portugal', 78)])

SEMANA_1DEZ = dict(titulo='Resultados da semana · equipas do Norte', quando='Terça, 1 dez. 2026 · equipa da casa à esquerda',
             fonte=('resultados FPB', 'https://www.fpb.pt/resultados/11443/'),
             jogos=[('CDJ Régio', 93, 'SC Muya', 54), ('UAA Aroso / Empizinhos', 63, 'CAAS Padaria Ribeiro', 57), ('NCR Valongo', 81, 'Maia Basket B', 80),
                    ('BC Valença', 92, 'Mirandela BC', 66), ('ACR Vigorosa', 55, 'GDB Leça', 84), ('BC Limiense', 62, 'Bolacesto', 78),
                    ('FC Porto B', 87, 'ACR Vale Cambra', 58), ('Naval', 90, 'ASSSCC', 48), ('AD Sanjoanense B', 60, 'GRIB', 102),
                    ('Gafanha Rascunhos Urbano', 72, 'FC Gaia', 103), ('GDAS Basket', 86, 'AD Sanjoanense', 75),
                    ('Esgueira Aveiro (F)', 73, 'CAB Madeira (F)', 106), ('Sanjoanense (F)', 59, 'União Sportiva (F)', 88), ('Beira-Mar (F)', 60, 'CBP (F)', 38)])

DOM_6DEZ = dict(titulo='Resultados de domingo e os que faltavam · equipas do Norte', quando='5 a 7 dez. 2026 · resultados finais · equipa da casa à esquerda',
             fonte=('resultados FPB', 'https://www.fpb.pt/resultados/11446/'),
             jogos=[('Basquete Barcelos (F)', 97, 'Sanjoanense (F)', 74), ('Esgueira Aveiro (F)', 86, 'Francisco Franco (F)', 80),
                    ('CD Póvoa (F)', 79, 'CPN ANTARTE (F)', 87), ('Académico FC (F)', 41, 'SC Braga (F)', 75), ('Galitos FFONSECA (F)', 85, 'Gafanha (F)', 51),
                    ('UAA Aroso / Empizinhos', 65, 'CDJ Régio', 58), ('NCR Valongo', 80, 'Bolacesto', 74), ('CD Aves', 50, 'CAAS Padaria Ribeiro', 70),
                    ('Maia Basket B', 63, 'Monção BC', 75), ('Mirandela BC', 76, 'ACR Vigorosa', 63), ('CD Gumirães', 56, 'GRIB', 73),
                    ('SC Vasco da Gama B', 71, 'CB Viana NORTALUGA', 66), ('GDAS Basket', 65, 'CBP - TEB', 78),
                    ('Club 5Basket JBL (F)', 87, 'GD Bolacesto (F)', 65), ('Francisco Franco B (F)', 55, 'Vitória SC (F)', 61), ('CB Viana (F)', 76, 'ATC (F)', 23),
                    ('SC Maria da Fonte (F)', 61, 'SC Braga B (F)', 41), ('Juvemaia ACDC (F)', 74, 'GDBL Paradela (F)', 38), ('Galitos B (F)', 72, 'Ovarense (F)', 52)])

RA_1212 = dict(titulo='2.ª Divisão Masculina · 1.ª fase, Série A · 11.ª jornada', quando='12 dez. 2026 · Vila do Conde · resultado final · períodos 20-13, 10-13, 20-9, 20-21',
               fonte=('ficha de jogo FPB', 'https://www.fpb.pt/ficha-de-jogo/?internalID=415739'),
               jogos=[('CDJ Régio', 70, 'CD Aves', 56)])

D_RA = '/nortebasket/img/fotos/regio-aves-20261212/'
D_TP = '/nortebasket/img/fotos/torneio-pequenino-2026/'
GAL_TP = [(D_TP + '11', 'Os atletas do CDJ Régio reunidos no fim do Torneio de Pequenino 2026'),
    (D_TP + '02', 'Vencedores do Skills Challenge do torneio, com os treinadores do CDJ Régio'),
    (D_TP + '00', 'Equipa do CDJ Régio reunida com o treinador durante um desconto de tempo'),
    (D_TP + '12', 'Lance de um dos jogos do torneio, no Pavilhão de Mindelo'),
    (D_TP + '13', 'Atleta do Esgueira em contra-ataque'),
    (D_TP + '03', 'A equipa do Guifões SC'),
    (D_TP + '04', 'A equipa do Esgueira'),
    (D_TP + '05', 'A equipa do BC Limiense'),
    (D_TP + '06', 'A equipa da ADS'),
    (D_TP + '07', 'A equipa do CPN'),
    (D_TP + '08', 'A equipa do Académico FC'),
    (D_TP + '09', 'A equipa do SC Braga'),
    (D_TP + '10', 'A equipa do Desportivo de Leça')]

GAL_RA = [(D_RA + '10', 'Diogo Mendes (21) conduz o ataque do CDJ Régio, com Afonso Gonçalves (6) em primeiro plano'),
    (D_RA + '29', 'Rodrigo Almeida (5) sobe para contestar o lançamento de Afonso Pinto (5), do CD Aves'),
    (D_RA + '24', 'Bandeja do CDJ Régio em contra-ataque'),
    (D_RA + '12', 'Faria (10), do CD Aves, tenta passar por Afonso Gonçalves (6), do CDJ Régio'),
    (D_RA + '11', 'Lançamento do CD Aves junto ao cesto, com Mendes (21) e a defesa do Régio a fechar'),
    (D_RA + '23', 'A bola entra no cesto, com Ucuahamba (23) e Afonso Gonçalves (6) na luta pelo ressalto'),
    (D_RA + '14', 'Faria (10) arranca para o cesto pelo CD Aves'),
    (D_RA + '13', 'Lançamento exterior do CD Aves perante a defesa do CDJ Régio'),
    (D_RA + '32', 'Lançamento exterior do CD Aves, com Afonso Pinto (5) e Rúben Fernandes (44) em campo'),
    (D_RA + '25', 'O CDJ Régio lança o contra-ataque, com Sousa (11) a acompanhar'),
    (D_RA + '31', 'Azevedo (2) e Mendes (21) sobem o campo'),
    (D_RA + '22', 'Faria (10), do CD Aves, ataca Afonso Gonçalves (6)'),
    (D_RA + '21', 'Um jogador do CD Aves protege a bola perante a defesa do CDJ Régio'),
    (D_RA + '15', 'Faria (10) conduz a bola diante da defesa do CDJ Régio'),
    (D_RA + '30', 'Lançamento do CD Aves e a luta pelo ressalto, com Sousa (11) e Azevedo (2) do Régio'),
    (D_RA + '28', 'Lance livre do CD Aves, com Gerson (20) e o n.º 44 do Régio no ressalto'),
    (D_RA + '06', 'Passe do CDJ Régio no meio da defesa do CD Aves'),
    (D_RA + '02', 'A bola no aro e a luta pelo ressalto entre o CDJ Régio e o CD Aves'),
    (D_RA + '03', 'Bandeja do CD Aves sobre a defesa do CDJ Régio'),
    (D_RA + '04', 'Lance livre no 2.º período, com Ucuahamba (23), do CD Aves, e o n.º 44 do Régio à espera do ressalto'),
    (D_RA + '01', 'Lançamento do CD Aves, com G. Barbosa (9) e Ucuahamba (23) junto ao garrafão'),
    (D_RA + '07', 'Finalização do CD Aves com a marcação do CDJ Régio'),
    (D_RA + '19', 'Fim de jogo: a equipa do CDJ Régio agradece o apoio das bancadas'),
    (D_RA + '20', 'A roda final do CDJ Régio depois da vitória'),
    (D_RA + '16', 'Desconto de tempo do CDJ Régio'),
    (D_RA + '26', 'O treinador do CDJ Régio dá indicações durante o jogo'),
    (D_RA + '27', 'O treinador do CDJ Régio dá indicações a Sousa (11)'),
    (D_RA + '05', 'O banco do CDJ Régio segue o jogo, com o treinador de pé'),
    (D_RA + '08', 'O n.º 16 do CDJ Régio acompanha o lance'),
    (D_RA + '09', 'O placar a meio do 2.º período: CDJ Régio 23, CD Aves 17'),
    (D_RA + '17', 'O placar no 4.º período: CDJ Régio 57, CD Aves 45'),
    (D_RA + '18', 'O placar final no Pavilhão de Desportos de Vila do Conde: CDJ Régio 70, CD Aves 56')]

SAB_5DEZ = dict(titulo='Resultados de sexta e sábado · equipas do Norte', quando='4 e 5 dez. 2026 · resultados finais · equipa da casa à esquerda',
             fonte=('resultados FPB', 'https://www.fpb.pt/resultados/11440/'),
             jogos=[('Sporting CP', 83, 'FC Porto', 90), ('SC Braga', 82, 'SL Benfica', 103), ('Ovarense GAVEX', 105, 'Esgueira Aveiro OLI', 71),
                    ('CD Póvoa ESC Online', 68, 'UD Oliveirense', 81), ('Vitória SC', 79, 'Queluz', 90), ('Maia Basket', 92, 'Académica', 77), ('SC Vasco da Gama', 82, 'Sangalhos', 98),
                    ('BSA-GALP', 77, 'Galitos HELIFLEX', 81), ('Basquete Barcelos', 78, 'Sampaense', 67), ('Juvemaia', 66, 'SC Beira-Mar', 78),
                    ('AD Sanjoanense', 82, 'Académico FC', 90), ('FIDES', 66, 'FC Gaia', 76), ('Club 5Basket Gondomar', 71, 'FAC', 66), ('Gafanha', 62, 'Olivais FC', 92),
                    ('SC Muya', 61, 'BC Valença', 76), ('ACR Vale Cambra', 74, 'Febres', 70), ('GDB Leça', 93, 'BC Limiense', 36), ('Esc. Mod. SLBenfica OAZ', 70, 'AD Sanjoanense B', 55), ('SC Conimbricense', 73, 'FC Porto B', 59), ('Campinho', 73, 'Naval', 77),
                    ('SC Coimbrões (F)', 76, 'GDRAR (F)', 85), ('Maia Basket (F)', 31, 'CLIP Teams (F)', 82), ('CPN B (F)', 77, 'GDAS Basket (F)', 30)])

MEIO_10DEZ = dict(titulo='Resultados de meio da semana · equipas do Norte', quando='8 e 9 dez. 2026 · resultados finais',
             fonte=('resultados FPB', 'https://www.fpb.pt/resultados/11445/'),
             jogos=[('Sporting CP (F)', 74, 'Basquete Barcelos (F)', 70), ('SC Coimbrões (F)', 70, 'SL Benfica (F)', 85),
                    ('Mirandela BC', 69, 'SC Muya', 56), ('Campinho', 76, 'Esc. Mod. SLBenfica OAZ', 56),
                    ('Maia Basket B (F)', 53, 'CTM Vila Pouca Aguiar (F)', 48), ('SC Maria da Fonte (F)', 59, 'Marítimo/CAB (F)', 65)])

MEIO_17DEZ = dict(titulo='Resultado de meio da semana · Liga Betclic', quando='15 dez. 2026 · Simoldes Arena · resultado final',
                  fonte=('ficha de jogo FPB', 'https://www.fpb.pt/ficha-de-jogo?internalID=414096'),
                  jogos=[('UD Oliveirense', 111, 'Queluz | O Nosso Prego', 82)])

RES_14DEZ = dict(titulo='Resultados do fim de semana · equipas do Norte', quando='11 a 13 dez. 2026 · resultados finais',
                 fonte=('resultados FPB', 'https://www.fpb.pt/resultados/11440/'),
                 jogos=[('Portimonense SC', 88, 'FC Porto', 110), ('Queluz | O Nosso Prego', 82, 'CD Póvoa ESC Online', 54),
                        ('UD Oliveirense', 106, 'Sporting CP', 90), ('Esgueira Aveiro OLI', 90, 'SC Braga', 103),
                        ('CAB Madeira', 76, 'Ovarense GAVEX', 103), ('SL Benfica', 87, 'Vitória SC', 72),
                        ('Boa Viagem Angra (F)', 59, 'CD Póvoa (F)', 72), ('CLIP Teams (F)', 94, 'CPN ANTARTE (F)', 62),
                        ('Maia Basket (F)', 72, 'SC Braga (F)', 77), ('União Sportiva (F)', 57, 'Basquete Barcelos (F)', 81),
                        ('CDJ Régio', 70, 'CD Aves', 56)])


def _bd(titulo, quando, fonte, jogos):
    linhas = ''.join(
        f'<tr><td class="t{" v" if a > b else ""}">{e(x)}</td><td class="n{" v" if a > b else ""}">{a}</td><td class="x" aria-hidden="true">–</td>'
        f'<td class="n{" v" if b > a else ""}">{b}</td><td class="t{" v" if b > a else ""}" style="text-align:right;padding:10px 0 10px 12px">{e(y)}</td></tr>'
        for x, a, y, b in jogos)
    return (f'<div><table class="board"><caption><b>{e(titulo)}</b><span>{e(quando)} · equipas da casa à esquerda</span></caption>'
            f'<tbody>{linhas}</tbody></table><p class="src">Fonte: <a href="{fonte}">resultados FPB</a></p></div>')


_NUM14 = [('Portimonense 88-110 FC Porto', 'Tanner Omlid 16 pts (4/5 triplos) · Corey Allen-Williams 16 · James Woodard 14 · FC Porto: 18/28 triplos, 36 assist.'),
          ('Queluz 82-54 CD Póvoa ESC Online', 'Abdulrahman Bah 14 · Brody Whitaker 13 · Póvoa: 6/29 triplos, 20 perdas de bola · 3.º período 34-8'),
          ('UD Oliveirense 106-90 Sporting CP', 'Malik Morgan 23 pts, 6 assist. · Jay Turner 20 · Prentiss Nixon 19'),
          ('Esgueira 90-103 SC Braga', 'Abou Gakou 29 pts · Amadou Sibide 18 pts, 8 ress. · Kendall Arcuri 24 (Esgueira)'),
          ('SC Vasco da Gama 103-94 SL Benfica B', 'Jacob Morales 27 pts, 8 ress. · Matthias Klim 19 pts, 12 ress. · Rúben Nobre 9 assist.'),
          ('Guifões SC 81-79 SC Vasco da Gama B', 'Gustavo Nunes 22 pts, 25 ress., 44 val. · Pedro Oliveira 28 · Elton Mangueira 31 (Vasco B)'),
          ('FC Gaia 79-54 Juvemaia Mecprec', 'Zekiah Owens 30 pts, 11 ress., 50 val. · Tyler Harris 13 pts, 18 ress. (Juvemaia)'),
          ('Académico FC 97-94 Gafanha', 'Tiago Pires 32 pts, 8 assist. · Paul Johnson 28 pts, 10 assist., 8 ress. (Gafanha)'),
          ('CLIP Teams 94-62 CPN (F)', 'Jaelyn Glenn 29 pts, 14 ress., 43 val. · Brylee Glenn 29 pts, 10 ress. · Tatum Thompson 26 pts, 10 ress. (CPN)'),
          ('União Sportiva 57-81 Basquete Barcelos (F)', 'Vânia Sengo 26 pts, 11 ress. · Sydney Harris 25 pts (7/9 triplos) · Rebecca Taylor 17 pts, 12 ress.')]

FICHA_14DEZ = ('<h2>Os outros resultados</h2><div class="grid2">'
    + _bd('Proliga', '12 e 13 dez. 2026', 'https://www.fpb.pt/resultados/11441/',
          [('SC Vasco da Gama', 103, 'SL Benfica B', 94), ('Galitos HELIFLEX', 79, 'Basquete Barcelos SANCAR', 85),
           ('Clube Basket Queluz', 81, 'Maia Basket', 74), ('ILLIABUM CLUBE/MARGRES', 71, 'FC Barreirense', 58),
           ('Sangalhos DC / CRB', 71, 'BSA-GALP', 73)])
    + _bd('CN1 Masculina', '12 dez. 2026 · Séries A e B', 'https://www.fpb.pt/resultados/11442/',
          [('CBP - TEB', 110, 'AJCOD', 70), ('Guifões SC', 81, 'SC Vasco da Gama B', 79), ('FAC - Crédito Agrícola', 64, 'GDAS Basket', 97),
           ('CB Viana NORTALUGA', 83, 'Club 5Basket Gondomar', 65), ('FC Gaia', 79, 'Juvemaia Mecprec', 54),
           ('SC Beira-Mar', 83, 'AD Sanjoanense', 48), ('Académico FC', 97, 'Gafanha Rascunhos Urbano', 94), ('Olivais FC', 98, 'FIDES', 80)])
    + _bd('2.ª Divisão Masculina', '12 e 13 dez. 2026 · Zona Norte', 'https://www.fpb.pt/resultados/11443/',
          [('CDJ Régio', 70, 'CD Aves', 56), ('BC Valença', 83, 'UAA Aroso / Empizinhos', 89), ('Monção BC', 74, 'NCR Valongo', 78),
           ('BC Limiense', 66, 'Mirandela BC', 80), ('ACR Vigorosa', 80, 'SC Muya', 60), ('CAAS Padaria Ribeiro', 67, 'Maia Basket B', 75),
           ('Bolacesto / Fullscreen', 79, 'GDB Leça', 91), ('FC Porto B', 89, 'CD Gumirães', 67), ('GRIB', 76, 'Esc. Mod. SLBenfica OAZ', 65)])
    + _bd('Ligas femininas', '11 a 13 dez. 2026 · Liga Betclic e 1.ª Divisão', 'https://www.fpb.pt/resultados/11446/',
          [('Sanjoanense HELIOTEXTIL', 65, 'Sporting CP', 78), ('GDESSA Barreiro', 82, 'Esgueira Aveiro ECOVALOR', 58),
           ('CRC Quinta dos Lombos', 74, 'SC Coimbrões', 49), ('Académico FC', 60, 'Gafanha Reis & Ana', 68),
           ('Galitos FFONSECA', 92, 'SC Coimbrões B', 41)])
    + _bd('2.ª Divisão Feminina', '11 a 13 dez. 2026', 'https://www.fpb.pt/resultados/11447/',
          [('GDAS Basket', 26, 'Club 5Basket JBL M&PUB', 104), ('Guifões SC', 116, 'Macedo Academy', 16), ('AAUTAD', 37, 'Juvemaia ACDC', 81),
           ('SC Braga B', 56, 'CB Viana TINTAS BRICOR', 66), ('Vitória SC', 69, 'SC Maria da Fonte', 36), ('NCR Valongo / VALETEL', 61, 'UAA Aroso / Sporvap Audi', 58),
           ('UD Oliveirense', 88, 'CBP', 38), ('GD Bolacesto', 59, 'Club Sport Marítimo/CAB', 38), ('ATC', 44, 'CDE Francisco Franco B', 71),
           ('BC Limiense', 77, 'CPN B ANTARTE', 70), ('AC Astromil', 27, 'CLIP Teams B', 95), ('SC Vasco da Gama', 44, 'Galitos QVIAGEM B', 57)])
    + '</div><h2>Os números das fichas oficiais</h2><div style="overflow-x:auto"><table class="box"><thead><tr><th>Jogo</th><th>Destaques</th></tr></thead><tbody>'
    + ''.join(f'<tr><td><b>{e(j)}</b></td><td>{e(d)}</td></tr>' for j, d in _NUM14)
    + '</tbody></table></div><p class="src">Fonte: fichas de jogo da FPB (pontos, ressaltos, assistências e valorização). '
      'Os jogos Boa Viagem × CD Póvoa, Maia Basket × SC Braga (F), BC Valença × UAA Aroso e CDJ Régio × CD Aves ainda não têm estatísticas individuais no site da FPB.</p>\n')

FICHA_ANT1920 = '<h2>Classificação (8 primeiros)</h2><div style="overflow-x:auto"><table class="box"><thead><tr><th>#</th><th>Equipa</th><th>J</th><th style="white-space:nowrap">V-D</th><th>Pts</th></tr></thead><tbody><tr><td>1</td><td>UAA Aroso / Empizinhos</td><td>11</td><td>11-0</td><td><b>22</b></td></tr><tr><td>2</td><td>BC Valença</td><td>11</td><td>9-2</td><td><b>20</b></td></tr><tr><td>3</td><td>NCR Valongo</td><td>11</td><td>9-2</td><td><b>20</b></td></tr><tr style=\\"font-weight:700\\"><td>4</td><td>CDJ Régio</td><td>11</td><td>8-3</td><td><b>19</b></td></tr><tr style=\\"font-weight:700\\"><td>5</td><td>Maia Basket B</td><td>11</td><td>7-4</td><td><b>18</b></td></tr><tr><td>6</td><td>CAAS Padaria Ribeiro</td><td>11</td><td>7-4</td><td><b>18</b></td></tr><tr><td>7</td><td>Monção BC</td><td>10</td><td>7-3</td><td><b>17</b></td></tr><tr><td>8</td><td>GDB Leça</td><td>11</td><td>6-5</td><td><b>17</b></td></tr></tbody></table></div><p class="src">Classificação FPB consultada a 19 dez. 2026, antes dos jogos do fim de semana. Vitória vale 2 pontos e derrota 1. Fonte: fpb.pt.</p>\n'

# First Step (21/12): retirado a 22/12 a pedido do Freire (alguns pais não autorizam a divulgação). Não voltar a publicar fotos de atletas.

NOTICIAS = [dict(
    slug='cdj-regio-moncao-bc-ao-minuto',
    data='2027-01-04', data_txt='4 jan. 2027',
    etiqueta='Jogos · 2.ª Divisão Masculina',
    titulo='CDJ Régio × Monção BC: fotos, vídeos e comentários ao minuto no sábado',
    resumo='O Norte Basket acompanha o CDJ Régio × Monção BC, sábado, 9 de janeiro, às 21:00, em Vila do Conde. Jogadores e clubes podem pedir fotos e highlights.',
    lead=('No sábado, 9 de janeiro, às 21:00, o CDJ Régio recebe o Monção BC no Pavilhão de Desportos de Vila do Conde. '
          'O Norte Basket vai lá estar e publica fotografias, vídeos curtos e comentários enquanto o jogo decorre.'),
    corpo=[
        ('Dois pontos separam as equipas', [
            'O CDJ Régio chega em 5.º lugar, com 8 vitórias e 4 derrotas. O Monção BC é 8.º, com 7 vitórias e 4 derrotas e um jogo a menos.',
            'As quatro derrotas do Monção foram todas por 11 pontos ou menos. Frente ao GDB Leça, adversário que as duas equipas já defrontaram, o Monção ganhou por 93-75 e o Régio perdeu por 70-76.']),
        ('Como seguir o jogo', [
            'A página do jogo abre com a hora e a classificação. A partir das 20:30 entram as primeiras imagens do aquecimento; durante o jogo, o resultado, os lances e as fotografias aparecem sem ser preciso atualizar a página.']),
    ],
    ficha=('<p><a class="btn p" href="../../coberturas/cdj-regio-moncao-9-janeiro-2027/">Abrir a página do jogo</a></p>' + pedir_html('CDJ Régio × Monção BC')),
    proximo=('Depois deste jogo, o CDJ Régio recebe o CAAS Padaria Ribeiro a 16 de janeiro, às 21:00. No mesmo dia, às 19:00, o Monção BC joga em Valença. Fonte: classificação da FPB a 28 de dezembro e calendário da FPB.'),
    fotos=[(D_RA + '24', 'Bandeja do CDJ Régio em contra-ataque, no jogo com o CD Aves, a 12 de dezembro')],
), dict(
    slug='torneio-de-pequenino-2026-cdj-regio',
    data='2026-12-21', data_txt='21 dez. 2026',
    etiqueta='Formação · Torneio',
    titulo='Torneio de Pequenino 2026 junta mais de 140 atletas no Pavilhão de Mindelo',
    resumo='O CDJ Régio organizou o Torneio de Pequenino 2026: dois dias de minibasquete no Pavilhão de Mindelo, com 10 equipas e mais de 140 atletas.',
    lead=('O Pavilhão de Mindelo recebeu o Torneio de Pequenino 2026, organizado pelo Clube Desportivo José Régio. '
          'Segundo o clube, foram dois dias de jogos, com 10 equipas inscritas e mais de 140 atletas.'),
    corpo=[
        ('Uma festa da formação', [
            'Mais do que os resultados, o torneio foi pensado para os mais novos jogarem, aprenderem e conviverem. '
            'Ao longo dos dois dias houve jogos disputados, bons momentos em campo e novas amizades.',
            'Para o CDJ Régio, iniciativas como esta servem para fazer crescer a modalidade e passar aos atletas os valores do desporto: espírito de equipa, respeito e entreajuda.',
            'O clube agradeceu às equipas participantes, atletas, treinadores, famílias, voluntários e parceiros que tornaram o torneio possível.']),
    ],
    proximo=('Texto com base na informação enviada pelo CDJ Régio. Fotos: Laura Maia / CDJ Régio, cedidas pelo clube ao Norte Basket. '
             'O Norte Basket não fez a cobertura deste torneio.'),
    fotos=GAL_TP, credito='Laura Maia / CDJ Régio',
), dict(
    slug='resultados-fim-de-semana-19-21-dezembro',
    data='2026-12-21', data_txt='21 dez. 2026',
    etiqueta='Resultados · fim de semana 19 a 21 dez.',
    titulo='SC Braga trava o CLIP, FC Porto goleia a Oliveirense e o Régio perde na Maia',
    resumo='O SC Braga deu ao CLIP a primeira derrota na 1.ª Divisão Feminina, o FC Porto bateu a Oliveirense por 94-60 e o Maia Basket B ganhou ao CDJ Régio por 67-61.',
    lead=('O SC Braga ganhou ao CLIP Teams por 73-68 na AMCO Arena e tirou-lhe a invencibilidade na 1.ª Divisão Feminina. '
          'Na Liga Betclic Masculina, o FC Porto bateu a UD Oliveirense por 94-60 no Dragão Arena e, na 2.ª Divisão, o CDJ Régio perdeu na Maia com o Maia Basket B por 67-61.'),
    corpo=[
        ('Liga Betclic Masculina', [
            'O FC Porto venceu a UD Oliveirense por 94-60. A Ovarense bateu o Portimonense por 113-85, o SC Braga ganhou ao CAB Madeira por 94-71 e o Vitória SC venceu o Esgueira por 91-78.',
            'Em Lisboa, o CD Póvoa ESC Online perdeu com o SL Benfica por 89-71, e o Sporting ganhou ao Queluz por 96-77.']),
        ('Proliga', [
            'O Maia Basket perdeu em casa com o Galitos Barreiro por 70-82, o SC Vasco da Gama perdeu no Parque das Camélias com o ILLIABUM por 81-108 '
            'e o Basquete Barcelos SANCAR perdeu com o BSA por 67-77. O líder Sangalhos ganhou ao SL Benfica B por 80-57.']),
        ('CN1', [
            'O FC Gaia ganhou em Aveiro ao SC Beira-Mar por 70-69, num dos jogos mais apertados do fim de semana, e o Guifões perdeu em casa com o CBP–TEB por 84-86.',
            'O GDAS bateu o CB Viana por 67-55 em Braga, o Club 5Basket Gondomar venceu o SC Vasco da Gama B por 82-71, o FIDES ganhou ao Académico por 102-94, '
            'a Gafanha bateu a AD Sanjoanense por 83-81 e o Juvemaia perdeu com o Olivais por 52-81.']),
        ('2.ª Divisão Masculina: o Aroso chega aos 12-0', [
            'Na Maia, o Maia Basket B ganhou ao CDJ Régio por 67-61. O UAA Aroso / Empizinhos bateu a ACR Vigorosa por 91-59 e continua só com vitórias (12-0). '
            'O BC Valença ganhou na Vila das Aves ao CD Aves por 75-67, o CAAS Padaria Ribeiro venceu em Monção por 68-65 e o GDB Leça bateu o NCR Valongo por 73-66. '
            'O Mirandela ganhou ao Bolacesto por 91-69 e, na outra série, o FC Porto B bateu o Febres por 89-54.',
            'Na classificação da Série A, o Aroso lidera com 24 pontos, à frente do Valença (22) e do NCR Valongo (21). Maia Basket B, CDJ Régio e CAAS somam 20 pontos cada, com 8 vitórias e 4 derrotas.']),
        ('Nas senhoras', [
            'Na 1.ª Divisão Feminina, além da vitória do SC Braga sobre o CLIP, o CPN ganhou ao Boa Viagem por 70-56 em Ermesinde e o Maia Basket venceu na Gafanha por 82-54. '
            'O CD Póvoa perdeu em casa com o Galitos por 67-86 e o Académico bateu o SC Coimbrões B por 54-47.',
            'Na Liga Betclic Feminina, o Basquete Barcelos Gil Vicente perdeu no Funchal com o CAB Madeira por 87-80 e a Sanjoanense perdeu em casa com o GDRAR Évora por 68-77. '
            'Na 2.ª Divisão Feminina, o Vitória SC ganhou ao SC Braga B por 71-61 e o CLIP Teams B venceu em Macedo de Cavaleiros por 76-19.']),
    ],
    proximo=('Hoje, às 16:30, o Basquete Barcelos joga no Funchal com o CDE Francisco Franco (Liga Betclic Feminina). A 23 de dezembro, às 21:15, há SC Coimbrões × Esgueira. '
             'Na Liga Betclic Masculina, a 29 de dezembro, jogam FC Porto × Queluz (20:00), SC Braga × Ovarense e CD Póvoa × Esgueira (21:00). '
             'A 9 de janeiro, às 21:00, o CDJ Régio recebe o Monção BC em Vila do Conde. Fonte: resultados e calendário da FPB.'),
), dict(
    slug='taca-cdjregio-naval',
    data='2026-11-29', data_txt='29 nov. 2026',
    etiqueta='Taça de Portugal · 3.ª eliminatória',
    titulo='Taça: Naval vence a batalha de Vila do Conde, 69-64, com 32 pontos de Barbosa',
    resumo='O Naval ganhou ao CD José Régio por 69-64 na 3.ª eliminatória da Taça de Portugal, num jogo decidido nos detalhes e dentro do garrafão.',
    lead=('O Naval venceu o CD José Régio por 69-64, este domingo, no Pavilhão de Desportos de Vila do Conde, na 3.ª eliminatória da Taça de Portugal (Zona Norte 1). '
          'Foi um jogo disputado e decidido nos detalhes: o Naval dominou os ressaltos por 43-18 e fez 40 pontos dentro do garrafão, o dobro do Régio.'),
    corpo=[
        ('Como foi o jogo', [
            ('O Régio entrou melhor e ganhou o 1.º período por 18-16, mas Harrison Oriakhi começou cedo a impor-se perto do cesto.', 34),
            ('No 2.º período, o Naval fez um parcial de 25-14 e foi para o intervalo a vencer por 41-32. Miguel Lessa ainda foi das referências do Régio no ataque.', 41),
            ('A equipa da casa respondeu com um 3.º período de 19-12 e reduziu para 51-53, a atacar o cesto com mais decisão.', 21),
            ('No arranque do último período, um triplo de Vasco Azevedo pôs o Régio na frente. A 6:02 do fim, a equipa da casa vencia por 58-56.', 23),
            ('O Naval voltou à frente (60-62 a 2:58 do fim) e fechou o jogo com um parcial de 7-4. O marcador teve 6 empates e 10 mudanças de liderança.', 62)]),
        ('A análise de Freire Neto', [
            ('Enquanto estiveram os dois em campo, o duelo entre Harrison Oriakhi e Miguel Lessa foi o mais forte e equilibrado da partida, '
             'com o capitão do CD José Régio a segurar o poste do Naval dentro do garrafão.', 67),
            ('Quando Lessa se ressentiu de uma lesão muscular, a equipa da casa passou a ter dificuldade na marcação e dentro do garrafão. '
             'Melhor para o Naval, que, com a imposição física de Oriakhi e Gonçalo Barbosa, venceu a batalha de Vila do Conde.', 66),
            ('Os números confirmam-no: 40-20 em pontos no garrafão, 16-6 em ressaltos ofensivos e 16-5 em pontos de segunda oportunidade. '
             'O Régio só não perdeu por mais porque obrigou o Naval a 25 perdas de bola e fez 20 pontos a partir delas.', 29)]),
        ('Os destaques', [
            ('Gonçalo Barbosa (n.º 14) foi o melhor em campo: 32 pontos, 12 ressaltos, 10 em 13 lançamentos de dois e 6 em 8 lances livres, com 40,5 de valorização. '
             'Harrison Oriakhi (n.º 13) juntou 21 pontos e 10 ressaltos, com 10 em 13 de dois. Ryan Montoya fez 6 assistências.', 49),
            ('No CD José Régio, Afonso Gonçalves, o «Pikachu», foi o melhor marcador, com 16 pontos e 2 triplos. '
             'Diego Sousa marcou 14, com 4 triplos em 7 tentativas e 5 assistências, e Miguel Lessa fez 13, com 5 em 6 de dois.', 54)]),
    ],
    proximo=('As duas equipas voltam à 2.ª Divisão Masculina. O CD José Régio recebe o SC Muya na terça-feira, 1 de dezembro, às 15:00, '
             'joga no domingo, 6, com a UAA Aroso / Empizinhos, no Porto (20:30), e recebe o CD Aves no sábado, 12 (15:00). '
             'O Naval recebe a ASSSCC também na terça, 1, às 17:00, na Figueira da Foz, visita o Campinho na sexta, 4 (21:45, Albergaria-a-Velha), '
             'e recebe os Atómicos Farmácia Sanal no domingo, 13 (15:00). Estatísticas: ficha oficial do jogo, FPB.'),
    resultados=TACA_29, box=BOX_TACA, fotos=GAL_TACA, galeria='cdjregio-naval-taca-2026', reel='/nortebasket/video/taca-cdjr-naval', lances=[('/nortebasket/video/taca-cdjr-naval-lance1', 'Mendes e Pikachu on fire: o ataque do CD José Régio'), ('/nortebasket/video/taca-cdjr-naval-lance2', 'Luta no garrafão entre o CD José Régio e o Naval')],
), dict(
    slug='pausa-de-natal-classificacoes-28-dezembro',
    data='2026-12-28', data_txt='28 dez. 2026',
    etiqueta='Resultados · pausa de Natal',
    titulo='Pausa de Natal: Barcelos marca 101 no Funchal, Esgueira vira em Gaia e o FC Porto lidera',
    resumo='Sem jogos no fim de semana de 26 e 27 de dezembro, os últimos resultados do Norte foram nas senhoras: Barcelos ganhou por 101-78 no Funchal e o Esgueira venceu em Gaia por 84-63. A competição volta na terça-feira.',
    lead=('Não houve jogos das provas nacionais no fim de semana de 26 e 27 de dezembro, segundo o calendário da FPB. '
          'Os últimos resultados das equipas do Norte foram na Liga Betclic Feminina: o Basquete Barcelos Gil Vicente ganhou no Funchal ao CDE Francisco Franco por 101-78, a 21 de dezembro, '
          'e o Esgueira venceu o SC Coimbrões em Gaia por 84-63, a 23. A competição volta na terça-feira, 29, com FC Porto × Queluz no Dragão Arena.'),
    corpo=[
        ('Barcelos resolve na primeira parte', [
            'O Basquete Barcelos ganhou os dois primeiros períodos por 29-19 e 32-18 e foi para o intervalo a vencer por 61-37. '
            'Sydney Harris foi a melhor marcadora do jogo, com 27 pontos, e Rebecca Taylor fez 15 pontos, 15 ressaltos e 7 assistências, com 35 de valorização. Tainá Paixão roubou 6 bolas.',
            'A equipa de Barcelos ganhou os ressaltos por 38-26 e acertou 37% dos triplos. No Francisco Franco, Anna Hager marcou 21 pontos. '
            'Dois dias antes, a 19, o Barcelos tinha perdido no Funchal com o CAB Madeira por 87-80. É 5.º, com 6 vitórias em 13 jogos.']),
        ('Esgueira dá a volta no 3.º período', [
            'O SC Coimbrões foi para o intervalo a ganhar por 40-37, mas o Esgueira venceu o 3.º período por 26-11 e o último por 21-12. '
            'Gabriela Raimundo fez 26 pontos, 10 ressaltos, 8 assistências e 7 roubos de bola, com 41 de valorização.',
            'No Coimbrões, Anasia Staton marcou 19 pontos e Lauren Golding fez 15 pontos e 14 ressaltos. A equipa de Gaia perdeu 25 bolas, contra 14 do Esgueira. '
            'O Esgueira é 8.º (5-7) e o SC Coimbrões continua sem vitórias, com 12 derrotas.']),
        ('As classificações na pausa', [
            'Liga Betclic Masculina: o FC Porto é 1.º, com 10 vitórias em 11 jogos e os mesmos 21 pontos do SL Benfica. A Ovarense é 3.ª (9-2), a UD Oliveirense 4.ª (7-4) e o SC Braga 6.º (6-5). '
            'O CD Póvoa ESC Online é 8.º, com 4 vitórias e 7 derrotas, o mesmo registo do Vitória SC, 9.º. O Esgueira Aveiro OLI é 12.º e ainda não ganhou (0-11).',
            'Proliga: o Sangalhos lidera (10-2) e o Galitos HELIFLEX é 5.º (8-4). O Maia Basket é 8.º (6-6), o Basquete Barcelos SANCAR 10.º (5-7) e o SC Vasco da Gama 14.º (4-7, com menos um jogo). '
            'Na CN1, o CBP–TEB lidera a Série A (9-1) e o FC Gaia a Série B (8-2).',
            '2.ª Divisão Masculina, Série 1 da Zona Norte: o UAA Aroso / Empizinhos continua só com vitórias (12-0), à frente do BC Valença (10-2) e do NCR Valongo (9-3). '
            'O CDJ Régio é 5.º, com 8 vitórias e 4 derrotas, os mesmos 20 pontos do Maia Basket B e do CAAS Padaria Ribeiro.',
            'Nas senhoras, o CLIP Teams e o SC Braga lideram a 1.ª Divisão Feminina com 10-1, e o CD Póvoa é 6.º (4-7). Na Liga Betclic Feminina, o CAB Madeira lidera (12-1); '
            'Barcelos é 5.º, Esgueira 8.º e Sanjoanense 11.º.']),
    ],
    proximo=('Terça, 29 dez.: FC Porto × Queluz (20:00, Dragão Arena), SC Braga × Ovarense (21:00, AMCO Arena) e CD Póvoa ESC Online × Esgueira (21:00, Póvoa de Varzim), na Liga Betclic Masculina; '
             'Sanjoanense × SL Benfica (21:00, São João da Madeira), na Feminina. Quarta, 30: UD Oliveirense × Portimonense (21:00) e Esgueira × Quinta dos Lombos (F, 21:00). '
             'Domingo, 3 jan.: Vitória SC × CAB Madeira (11:00, Guimarães), Basquete Barcelos SANCAR × Ginásio (Proliga, 11:30), SC Coimbrões × Sporting (F, 16:00) e Basquete Barcelos Gil Vicente × Esgueira (F, 18:00). '
             'Sábado, 9 jan.: SL Benfica × FC Porto (15:00, Lisboa), CAB Madeira × CD Póvoa ESC Online (16:00, Funchal), CDJ Régio × Monção BC (21:00, Vila do Conde) e Académico × CD Póvoa (F, 21:30, Porto). '
             'Horários e classificações da FPB, a 28 de dezembro, sujeitos a alteração.'),
    resultados=dict(titulo='Liga Betclic Feminina · equipas do Norte', quando='21 e 23 dez. 2026', fonte=('FPB', 'https://www.fpb.pt/resultados/11445/'),
                    jogos=[('CDE Francisco Franco CUF', 78, 'Basquete Barcelos GIL VICENTE', 101), ('SC Coimbrões', 63, 'Esgueira Aveiro ECOVALOR', 84)]),
    ficha=('<h2>Os números das fichas oficiais</h2><div style="overflow-x:auto"><table class="box"><thead><tr><th>Jogo</th><th>Destaques</th></tr></thead><tbody>'
           '<tr><td><b>Francisco Franco 78-101 Basquete Barcelos</b></td><td>Por períodos: 19-29 · 18-32 · 17-23 · 24-17. Sydney Harris 27 pts · Rebecca Taylor 15 pts, 15 ress., 7 assist., 35 val. · Tainá Paixão 6 roubos · Anna Hager 21 pts (Francisco Franco) · ressaltos 26-38</td></tr>'
           '<tr><td><b>SC Coimbrões 63-84 Esgueira</b></td><td>Por períodos: 23-24 · 17-13 · 11-26 · 12-21. Gabriela Raimundo 26 pts, 10 ress., 8 assist., 7 roubos, 41 val. · Anasia Staton 19 pts · Lauren Golding 15 pts, 14 ress. (Coimbrões) · perdas de bola 25-14</td></tr>'
           '</tbody></table></div><p class="src">Fonte: fichas de jogo da FPB (<a href="https://www.fpb.pt/ficha-de-jogo/?internalID=414026">Francisco Franco × Barcelos</a> e '
           '<a href="https://www.fpb.pt/ficha-de-jogo/?internalID=414024">SC Coimbrões × Esgueira</a>).</p>\n'
           '<h2>Os nossos destaques na tabela</h2><div style="overflow-x:auto"><table class="box"><thead><tr><th>Equipa</th><th>Prova</th><th>Lugar</th><th style="white-space:nowrap">V-D</th><th>Pts</th></tr></thead><tbody>'
           '<tr><td>FC Porto</td><td>Liga Betclic Masculina</td><td>1.º</td><td>10-1</td><td><b>21</b></td></tr>'
           '<tr><td>CD Póvoa ESC Online</td><td>Liga Betclic Masculina</td><td>8.º</td><td>4-7</td><td><b>15</b></td></tr>'
           '<tr><td>CD Póvoa</td><td>1.ª Divisão Feminina</td><td>6.º</td><td>4-7</td><td><b>15</b></td></tr>'
           '<tr><td>CDJ Régio</td><td>2.ª Divisão Masculina · Série 1</td><td>5.º</td><td>8-4</td><td><b>20</b></td></tr>'
           '</tbody></table></div><p class="src">Classificações FPB a 28 dez. 2026. Vitória vale 2 pontos e derrota 1.</p>\n'),
), dict(
    slug='antevisao-maia-basket-b-cdj-regio',
    data='2026-12-19', data_txt='19 dez. 2026',
    etiqueta='2.ª Divisão Masculina · Série A · Antevisão',
    titulo='Antevisão: CDJ Régio visita o Maia Basket B no domingo, num duelo do topo da tabela',
    resumo='O CDJ Régio joga no domingo, 20 de dezembro, às 20:30, no Pavilhão Municipal Nortecoope, com o Maia Basket B. É o 4.º contra o 5.º na tabela da FPB.',
    lead=('O CDJ Régio joga no domingo, 20 de dezembro, às 20:30, no Pavilhão Municipal Nortecoope, na Maia, com o Maia Basket B. '
          'Na classificação da FPB, o Régio é 4.º, com 8 vitórias e 3 derrotas, e o Maia Basket B é 5.º, com 7-4: é um jogo entre equipas separadas por um ponto.'),
    corpo=[
        ('Como chega o Régio', [
            ('No último jogo, a 12 de dezembro, o CDJ Régio venceu o CD Aves por 70-56, em Vila do Conde. Diego Sousa marcou 18 pontos, Diogo Mendes 14 e Afonso Gonçalves 10. '
             'Diogo Mendes aparece em 1.º na valorização no Top 5 de estatísticas da FPB.', D_RA + '24')]),
        ('Os outros jogos da jornada', [
            'No sábado, o UAA Aroso / Empizinhos, 1.º e ainda sem derrotas (11-0), recebe a ACR Vigorosa às 20:30; o CD Aves recebe o BC Valença, 2.º, às 21:00; '
            'o Monção BC recebe o CAAS Padaria Ribeiro às 21:15; e o GDB Leça recebe o NCR Valongo, 3.º, às 21:30.',
            'No domingo às 15:00 joga-se o Mirandela BC × Bolacesto. O SC Muya × BC Limiense foi adiado.']),
        ('O Régio em casa em janeiro', [
            'Depois da pausa de Natal, o CDJ Régio tem dois jogos seguidos no Pavilhão de Desportos de Vila do Conde, ambos às 21:00: '
            'recebe o Monção BC a 9 de janeiro e o CAAS Padaria Ribeiro a 16 de janeiro.',
            'O CB Viana (2.ª Divisão Feminina) também está em pausa e volta a 9 de janeiro, às 21:00, em Braga, com o GDAS Basket, no Pavilhão da Escola André Soares. '
            'A 16 de janeiro, às 21:00, recebe o Club 5Basket no Pavilhão Municipal de Santa Maria Maior, em Viana do Castelo.']),
    ],
    proximo=('O seu clube joga em casa e quer o jogo filmado, com fotografia e resumo no próprio fim de semana? Fale com o Norte Basket pelo WhatsApp +351 912 988 971 ou para freireneto@me.com. '
             'Horários e classificação da FPB, a 19 de dezembro, sujeitos a alteração.'),
    fotos=GAL_RA[:4], ficha=FICHA_ANT1920,
), dict(
    slug='agenda-fim-de-semana-18-20-dezembro',
    data='2026-12-17', data_txt='17 dez. 2026',
    etiqueta='Agenda do fim de semana · 18 a 20 dez.',
    titulo='Agenda do fim de semana: SC Braga × CLIP pelo topo feminino e FC Porto recebe a Oliveirense',
    resumo='Os jogos das equipas do Norte de sexta a domingo, com horários, pavilhões e a posição de cada equipa na classificação da FPB.',
    lead=('O fim de semana de 18 a 20 de dezembro junta primeiro e segundo classificados em dois jogos: SC Braga × CLIP Teams, na 1.ª Divisão Feminina, e SC Beira-Mar × FC Gaia, na Série B da CN1. '
          'O FC Porto, líder da Liga Betclic, recebe no sábado a UD Oliveirense, 4.ª, e o CD Póvoa vai a casa do Benfica. '
          'O CDJ Régio joga na Maia no domingo à noite.'),
    corpo=[
        ('O resultado de meio da semana', [
            'A UD Oliveirense venceu o Queluz por 111-82 na terça-feira, 15, na Simoldes Arena, e subiu a 7 vitórias em 10 jogos. '
            'O 2.º período, ganho por 36-17, abriu a diferença. Gyasi Powell marcou 32 pontos, com 7 triplos em 12, Jay Turner fez 17 e a equipa acertou 17 dos 35 triplos que tentou.']),
        ('Liga Betclic: Porto em casa, Póvoa em Lisboa', [
            'O FC Porto, 1.º com 9 vitórias em 10 jogos, recebe a UD Oliveirense, 4.ª (7-3), no sábado às 18:00, na Dragão Arena.',
            'O CD Póvoa ESC Online, 8.º (4-6), joga às 15:00 no Pavilhão Fidelidade com o SL Benfica, 2.º, que tem os mesmos 19 pontos do FC Porto.',
            'Também no sábado, o SC Braga, 6.º, recebe o CAB Madeira, 10.º, às 15:00; a Ovarense, 3.ª (8-2), recebe o Portimonense, 11.º, às 16:00; '
            'e o Vitória SC, 9.º, recebe o Esgueira, 12.º e ainda sem vitórias, às 17:00, em Guimarães.']),
        ('1.ª Divisão Feminina: o 2.º recebe o 1.º em Braga', [
            'O jogo do fim de semana nas senhoras é no domingo às 15:00, na AMCO Arena: o SC Braga, 2.º com 9 vitórias em 10 jogos, recebe o CLIP Teams, 1.º com 10-0.',
            'Meia hora depois, o CD Póvoa, 6.º (4-6), recebe o Galitos, 5.º (6-4), no pavilhão do clube. '
            'O CPN, 3.º (7-3), recebe o Boa Viagem, 8.º, às 11:00, em Ermesinde.',
            'No sábado, o Maia Basket, 4.º, joga às 21:00 na Gafanha da Nazaré, com o 7.º, e o Académico, 10.º, recebe o SC Coimbrões B, 9.º, às 21:30: têm ambos uma vitória em 10 jogos.']),
        ('CN1: Beira-Mar e FC Gaia empatados no topo', [
            'Na Série B, o SC Beira-Mar, 1.º, e o FC Gaia, 2.º, têm 7 vitórias em 9 jogos e defrontam-se no sábado às 18:30, em Aveiro. '
            'À mesma hora, o Juvemaia, 3.º (6-3), recebe o Olivais, 4.º (6-2), em Nogueira da Maia, e a Gafanha, 8.ª, recebe a AD Sanjoanense, 6.ª. '
            'Às 20:45, o FIDES, 7.º, recebe o Académico, 5.º, em Valbom.',
            'Na Série A, o líder CBP–TEB (8-1) joga no sábado às 18:00 em casa do Guifões, 5.º (5-3). Às 21:00, em Braga, o GDAS, 4.º, recebe o CB Viana, 6.º. '
            'No domingo, o AJCOD, 8.º, recebe o FAC, 7.º, às 11:30, e o Gondomar, 2.º (6-3), recebe o SC Vasco da Gama B, 3.º (5-4), às 16:30, em São Pedro da Cova.']),
        ('Proliga: três jogos em casa no Norte', [
            'No sábado às 16:00, o Maia Basket, 8.º (6-5), recebe o Galitos do Barreiro, 2.º (8-3). Às 18:30, no Parque das Camélias, o SC Vasco da Gama, 12.º, recebe o ILLIABUM, 11.º. '
            'Às 20:30, o Basquete Barcelos, 10.º, recebe o BSA, 5.º.',
            'O líder Sangalhos (9-2) recebe o SL Benfica B, último, às 18:00, e o Galitos de Aveiro, 3.º, joga em Olhão com o Ginásio às 16:30.']),
        ('2.ª Divisão: o Régio na Maia e o Valongo em Leça', [
            'O CDJ Régio, 4.º, visita o Maia Basket B, 5.º (7-4), no domingo às 20:30, no Pavilhão Municipal Nortecoope. '
            'A tabela da FPB dá 8-3 ao Régio, já com a vitória por 70-56 sobre o CD Aves, a 12 de dezembro. O próximo jogo em Vila do Conde é a 9 de janeiro, às 21:00, com o Monção.',
            'No sábado, o UAA Aroso, 1.º com 11-0, recebe a ACR Vigorosa, 12.ª, às 20:30, no Porto. O BC Valença, 2.º (9-2), joga na Vila das Aves às 21:00, com o CD Aves, 10.º; '
            'o Monção, 7.º (7-3), recebe o CAAS, 6.º (7-4), às 21:15; e o GDB Leça, 8.º (6-5), recebe o NCR Valongo, 3.º (9-2), às 21:30, em Leça da Palmeira.',
            'No domingo às 15:00, o Mirandela, 9.º, recebe o Bolacesto, 11.º. O SC Muya × BC Limiense, que estava marcado para sábado, foi adiado e não tem nova data no calendário da FPB.',
            'Na Série 2, o líder Campinho (9-1) recebe a AD Sanjoanense B na sexta às 21:15, em Albergaria-a-Velha. O GRIB, 3.º, joga em Cantanhede com a ASSSCC, 7.ª, no sábado às 21:00, '
            'e o FC Porto B, 5.º (6-5), recebe o Febres, 11.º, no domingo às 15:00, no Viso.']),
        ('Liga Betclic Feminina e 2.ª Divisão Feminina', [
            'O Basquete Barcelos, 6.º, tem dois jogos no Funchal: sábado às 18:00 com o CAB Madeira, 1.º (10-1), e segunda-feira às 16:30 com o CDE Francisco Franco, 8.º. '
            'A Sanjoanense, 10.ª, recebe o GDRAR, 11.º, no domingo às 16:00: têm ambos 3 vitórias em 11 jogos. '
            'Na quarta-feira, 23, às 21:15, o SC Coimbrões, 12.º, recebe o Esgueira, 9.º, em Gaia.',
            'Na 2.ª Divisão Feminina, o Vitória SC, 7.º da Série 1, recebe o SC Braga B, 11.º, no sábado às 15:00, em Azurém, e o SC Maria da Fonte, 9.º, recebe o CDE Francisco Franco B, 8.º, no domingo às 15:00. '
            'Na Série 2, o Macedo Academy recebe o CLIP Teams B, 4.º, no sábado às 21:30; na Série 3, a Ovarense recebe às 21:00 a AFM, 3.ª e com 7 vitórias em 7 jogos.']),
        ('Os jogos no Grande Porto e na Póvoa', [
            'Estes são os jogos ao alcance da equipa da Usina Vídeos no fim de semana. O CDJ Régio joga fora e não há jogos destas provas em Vila do Conde.',
            'Sábado: Maia Basket × Galitos Barreiro (16:00, Maia), FC Porto × UD Oliveirense (18:00, Dragão Arena), Guifões × CBP–TEB (18:00, Guifões), Juvemaia × Olivais (18:30, Nogueira da Maia), '
            'SC Vasco da Gama × ILLIABUM (18:30, Porto), UAA Aroso × ACR Vigorosa (20:30, Porto), FIDES × Académico (20:45, Valbom), Académico × SC Coimbrões B (F, 21:30, Porto) e GDB Leça × NCR Valongo (21:30, Leça da Palmeira).',
            'Domingo: CPN × Boa Viagem (F, 11:00, Ermesinde), FC Porto B × Febres (15:00, Porto), CD Póvoa × Galitos (F, 15:30, Póvoa de Varzim), '
            'Gondomar × SC Vasco da Gama B (16:30, São Pedro da Cova) e Maia Basket B × CDJ Régio (20:30, Maia).',
            'O seu clube joga em casa e quer o jogo filmado, com fotografia e resumo no próprio fim de semana? Fale com o Norte Basket pelo WhatsApp +351 912 988 971 ou para freireneto@me.com.']),
    ],
    proximo=('Depois do fim de semana, a Liga Betclic Masculina volta a 29 de dezembro: o FC Porto recebe o Queluz às 20:00, e às 21:00 jogam CD Póvoa × Esgueira e SC Braga × Ovarense. '
             'Horários, locais e classificações da FPB, a 17 de dezembro, sujeitos a alteração.'),
    resultados=MEIO_17DEZ,
), dict(
    slug='resultados-fim-de-semana-12-13-dezembro',
    data='2026-12-14', data_txt='14 dez. 2026',
    etiqueta='Resultados · fim de semana 11 a 13 dez.',
    titulo='FC Porto marca 110 em Portimão, CD Póvoa feminino ganha nos Açores e o CLIP segue invicto',
    resumo='O FC Porto ganhou por 110-88 e segue no topo da Liga Betclic, o CD Póvoa perdeu em Queluz, as senhoras da Póvoa venceram em Angra e o CLIP bateu o CPN por 94-62.',
    lead=('O FC Porto ganhou em Portimão por 110-88, com 18 triplos em 28 tentativas, e continua no 1.º lugar da Liga Betclic Masculina, com os mesmos 19 pontos do SL Benfica. '
          'No mesmo sábado, o CD Póvoa ESC Online perdeu em Queluz por 82-54. Nas senhoras, o CD Póvoa venceu o Boa Viagem em Angra do Heroísmo por 72-59 '
          'e o CLIP Teams bateu o CPN por 94-62 e continua só com vitórias na 1.ª Divisão Feminina.'),
    corpo=[
        ('Liga Betclic: o FC Porto a 64% nos triplos', [
            'O FC Porto ganhou os quatro períodos em Portimão (24-22, 29-20, 26-19 e 31-27) e fez 36 assistências. Tanner Omlid e Corey Allen-Williams marcaram 16 pontos cada, '
            'James Woodard fez 14, com 4 triplos em 6, e Childe Dundão juntou 14 pontos e 5 assistências. No Portimonense, Mason Landdeck foi o melhor marcador do jogo, com 23 pontos.',
            'Em Queluz, o CD Póvoa ESC Online foi para o intervalo a ganhar por 36-33, mas sofreu um parcial de 34-8 no 3.º período e perdeu por 82-54. '
            'A equipa da Póvoa acertou 6 em 29 triplos e fez 20 perdas de bola; Abdulrahman Bah marcou 14 pontos e Brody Whitaker 13. No Queluz, Donte Bacchus fez 20 pontos e 8 ressaltos. '
            'O CD Póvoa é 8.º, com 4 vitórias em 10 jogos.',
            'A UD Oliveirense bateu o Sporting por 106-90, com 23 pontos e 6 assistências de Malik Morgan, 20 de Jay Turner e 19 de Prentiss Nixon, e é 4.ª (6-3). '
            'O SC Braga ganhou em Esgueira por 103-90, com 29 pontos de Abou Gakou e 18 pontos e 8 ressaltos de Amadou Sibide, e a Ovarense venceu o CAB Madeira no Funchal por 103-76, com 22 pontos de Leon Ayres. '
            'O Vitória SC perdeu em Lisboa com o SL Benfica (87-72).']),
        ('Proliga: o Vasco passa os 100 e o Barcelos ganha em Aveiro', [
            'No Parque das Camélias, o SC Vasco da Gama venceu o SL Benfica B por 103-94, com 27 pontos e 8 ressaltos de Jacob Morales, 19 pontos e 12 ressaltos de Matthias Klim e 9 assistências de Rúben Nobre. '
            'O Basquete Barcelos SANCAR ganhou em Aveiro ao Galitos por 85-79 e o ILLIABUM bateu o FC Barreirense por 71-58.',
            'O Maia Basket perdeu em Queluz por 81-74, apesar dos 24 pontos de Mekhi Cameron, e é 8.º (6-5). O líder, Sangalhos, perdeu em casa com o BSA por 73-71 e tem agora 9-2, '
            'com quatro equipas a uma vitória de distância.']),
        ('CN1: os 25 ressaltos de Gustavo Nunes', [
            'Na Série A, o Guifões perdia por 63-52 à entrada para o último período, ganhou-o por 29-16 e venceu o SC Vasco da Gama B por 81-79. '
            'Gustavo Nunes fez 22 pontos e 25 ressaltos, com 44 de valorização, e Pedro Oliveira marcou 28; no Vasco B, Elton Mangueira fez 31.',
            'O CBP–TEB bateu o AJCOD por 110-70 e lidera com 8 vitórias em 9 jogos. O GDAS ganhou em Famalicão por 97-64, com 28 pontos de Sean Dillon e 21 pontos e 13 ressaltos de Diego Soares, '
            'e o CB Viana venceu o Gondomar por 83-65, com 18 pontos e 13 ressaltos de Latera Abdeta.',
            'Na Série B, o FC Gaia bateu o Juvemaia por 79-54, com 30 pontos, 11 ressaltos e 50 de valorização de Zekiah Owens, e divide o 1.º lugar com o SC Beira-Mar (7-2), que ganhou à AD Sanjoanense por 83-48. '
            'No Porto, o Académico venceu a Gafanha por 97-94, com 32 pontos de Tiago Pires; Paul Johnson fez 28 pontos, 10 assistências e 8 ressaltos pela Gafanha.']),
        ('2.ª Divisão: o Régio ganha e o Aroso continua perfeito', [
            'O CDJ Régio ganhou ao CD Aves por 70-56 em Vila do Conde, com 18 pontos de Diego Sousa; a crónica e as fotos do jogo estão no Norte Basket. '
            'O UAA Aroso venceu em Valença por 89-83 e soma 11 vitórias em 11 jogos na Série 1 da Zona Norte.',
            'O NCR Valongo ganhou em Monção (78-74), o Maia Basket B nos Salesianos ao CAAS (75-67), o GDB Leça em Gaia ao Bolacesto (91-79) e o Mirandela em Ponte de Lima (80-66). '
            'A ACR Vigorosa bateu o SC Muya por 80-60. Na Série 2, o FC Porto B venceu o CD Gumirães por 89-67 e o GRIB ganhou à Escola do Benfica de Oliveira de Azeméis por 76-65.',
            'O CDJ Régio é 4.º na classificação da FPB, com 8 vitórias e 3 derrotas.']),
        ('Nas senhoras: a Póvoa ganha nos Açores e o CLIP chega aos 10-0', [
            'Na 1.ª Divisão Feminina, o CLIP Teams bateu o CPN por 94-62, com 29 pontos e 14 ressaltos de Jaelyn Glenn e 29 pontos e 10 ressaltos de Brylee Glenn; no CPN, Tatum Thompson fez 26 pontos e 10 ressaltos. '
            'O CLIP tem 10 vitórias em 10 jogos e joga no domingo em Braga com o 2.º, o SC Braga (9-1), que ganhou na Maia por 77-72.',
            'O CD Póvoa venceu o Boa Viagem em Angra do Heroísmo por 72-59 e é 6.º (4-6). O Galitos bateu o SC Coimbrões B por 92-41 e a Gafanha ganhou no Porto ao Académico por 68-60.',
            'Na Liga Betclic Feminina, o Basquete Barcelos Gil Vicente ganhou em Ponta Delgada ao União Sportiva por 81-57: Vânia Sengo fez 26 pontos e 11 ressaltos, Sydney Harris 25, com 7 triplos em 9, '
            'e Rebecca Taylor 17 pontos e 12 ressaltos. A Sanjoanense perdeu em casa com o Sporting (65-78, com 21 pontos de Macy Smith), o Esgueira perdeu no Barreiro com o GDESSA (82-58) '
            'e o SC Coimbrões em Carcavelos com o Quinta dos Lombos (74-49).',
            'Na 2.ª Divisão Feminina, o Club 5Basket Gondomar (9-0) ganhou em Braga ao GDAS por 104-26, o Guifões bateu a Macedo Academy por 116-16 e a Juvemaia (8-0) venceu em Vila Real por 81-37. '
            'O CB Viana ganhou em Braga ao SC Braga B (66-56) e o Vitória SC bateu o SC Maria da Fonte por 69-36.']),
    ],
    proximo=('Terça, 15 dez.: UD Oliveirense × Queluz (20:15, Oliveira de Azeméis), na Liga Betclic. Sábado, 19: SL Benfica × CD Póvoa ESC Online (15:00, Lisboa) e FC Porto × UD Oliveirense (18:00, Dragão Arena); '
             'Guifões × CBP–TEB (18:00) e SC Beira-Mar × FC Gaia (18:30, Aveiro) na CN1; CAB Madeira × Basquete Barcelos (18:00, Funchal) na Liga Feminina. '
             'Domingo, 20: SC Braga × CLIP Teams (15:00, AMCO Arena), o 2.º contra o 1.º da 1.ª Divisão Feminina; CD Póvoa × Galitos (15:30, Póvoa de Varzim); '
             'e Maia Basket B × CDJ Régio (20:30, Pavilhão Nortecoope, Maia). Resultados, classificações e estatísticas: FPB.'),
    resultados=RES_14DEZ,
    ficha=FICHA_14DEZ,
), dict(
    slug='cdj-regio-cd-aves-12-dezembro',
    data='2026-12-12', data_txt='12 dez. 2026',
    etiqueta='2.ª Divisão Masculina · Série A',
    titulo='CDJ Régio vence o CD Aves por 70‑56 com velocidade e 18 pontos de Sousa',
    resumo='O CDJ Régio ganhou ao CD Aves por 70-56 em Vila do Conde, decidiu no 3.º período (20-9) e teve Sousa, Mendes e Gonçalves acima dos 10 pontos.',
    lead=('O CDJ Régio venceu o CD Aves por 70-56, este sábado, no Pavilhão de Desportos de Vila do Conde, na 11.ª jornada da Série A da 2.ª Divisão Masculina. '
          'A equipa de Vila do Conde valeu-se do conjunto e da velocidade dos seus bases e extremos, e fez a diferença no 3.º período, ganho por 20-9.'),
    corpo=[
        ('Como foi o jogo', [
            ('O Régio entrou forte e ganhou o 1.º período por 20-13. No 2.º, o CD Aves respondeu com um parcial de 13-10 e foi para o intervalo a perder só por quatro, 30-26. '
             'Foi o período mais difícil da equipa da casa no ataque, com o n.º 44, Monteiro, carregado de faltas.', D_RA + '12'),
            ('No regresso do intervalo, o Régio disparou: um afundanço de Rodrigo Almeida (n.º 5) deu o tom e a equipa da casa fez 20-9 no 3.º período, para 50-35 à entrada para os últimos dez minutos. '
             'O CD Aves ganhou o 4.º período por 21-20, mas a vantagem nunca esteve em perigo: a 5:44 do fim, o placar marcava 57-45.', D_RA + '11'),
            ('O último cesto da primeira parte foi do CD Aves, mas a segunda parte foi da equipa da casa, que acelerou o jogo e somou 40 pontos depois do intervalo.', D_RA + '14')]),
        ('Os destaques', [
            ('Diego Sousa (n.º 11) foi o melhor marcador do jogo, com 18 pontos. Diogo Mendes (n.º 21) comandou o ataque do Régio e fez 14, e Afonso Gonçalves, o «Pikachu» (n.º 6), juntou 10, com mais um triplo para a conta. '
             'Rodrigo Almeida e Monteiro fizeram 9 cada, Azevedo 8 e Lima 2.', D_RA + '10'),
            ('No CD Aves, Pinto e Ucuahamba marcaram 11 pontos cada. Faria e Fernandes fizeram 8, Freitas e Martinho 6, e Ribeiro, Miranda e Chengules 2 cada.', D_RA + '15'),
            'No Top 5 de estatísticas da FPB para a 2.ª Divisão Masculina, Diogo Mendes aparece em 1.º na valorização, com 27,0, à frente de David Thomas III (André de Resende, 26,0), e em 5.º nos pontos, com 19,5 de média.',
            'Pontos individuais do placar do pavilhão; a FPB ainda não publicou as estatísticas individuais deste jogo.']),
        ('Classificação', [
            'Na mesma jornada, o líder UAA Aroso / Empizinhos ganhou em Valença (83-89) e segue só com vitórias (11-0). O NCR Valongo venceu em Monção (74-78) e o Mirandela ganhou ao BC Limiense (66-80). '
            'A tabela da FPB abaixo já inclui o CDJ Régio 70-56 CD Aves: o Régio soma 8 vitórias em 11 jogos.']),
    ],
    fotos=GAL_RA,
    ficha='<h2>Ficha do jogo</h2>\n<table class="box"><tbody>\n<tr><th scope="row">Competição</th><td>Campeonato Nacional da 2.ª Divisão Masculina · 1.ª fase, Série A · 11.ª jornada</td></tr>\n<tr><th scope="row">Data e hora</th><td>Sábado, 12 de dezembro de 2026 · 15:00</td></tr>\n<tr><th scope="row">Local</th><td>Pavilhão de Desportos de Vila do Conde</td></tr>\n<tr><th scope="row">Resultado</th><td><b>CDJ Régio 70-56 CD Aves</b></td></tr>\n<tr><th scope="row">Por períodos</th><td>20-13 · 10-13 · 20-9 · 20-21 (intervalo 30-26)</td></tr>\n<tr><th scope="row">Árbitros</th><td>Diogo Sousa (principal) e Tiago Faro (auxiliar)</td></tr>\n<tr><th scope="row">Mesa</th><td>Catarina Almeida (marcadora), António Almeida (cronometrista), Joaquim Serrão (24 segundos)</td></tr>\n</tbody></table>\n<h2>Pontos por jogador</h2>\n<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px">\n<table class="box"><caption style="text-align:left;font-weight:700;padding:6px 0">CDJ Régio · 70</caption><thead><tr><th>N.º</th><th>Jogador</th><th>Pts</th></tr></thead><tbody>\n<tr><td>11</td><td>Diego Sousa</td><td><b>18</b></td></tr><tr><td>21</td><td>Diogo Mendes</td><td>14</td></tr><tr><td>6</td><td>Afonso Gonçalves</td><td>10</td></tr><tr><td>5</td><td>Rodrigo Almeida</td><td>9</td></tr><tr><td>44</td><td>Monteiro</td><td>9</td></tr><tr><td>2</td><td>Vasco Azevedo</td><td>8</td></tr><tr><td>16</td><td>Pedro Lima</td><td>2</td></tr></tbody></table>\n<table class="box"><caption style="text-align:left;font-weight:700;padding:6px 0">CD Aves · 56</caption><thead><tr><th>N.º</th><th>Jogador</th><th>Pts</th></tr></thead><tbody>\n<tr><td>5</td><td>Pinto</td><td><b>11</b></td></tr><tr><td>23</td><td>Ucuahamba</td><td><b>11</b></td></tr><tr><td>10</td><td>Faria</td><td>8</td></tr><tr><td>44</td><td>Fernandes</td><td>8</td></tr><tr><td>7</td><td>Freitas</td><td>6</td></tr><tr><td>13</td><td>Martinho</td><td>6</td></tr><tr><td>9</td><td>Ribeiro</td><td>2</td></tr><tr><td>17</td><td>Miranda</td><td>2</td></tr><tr><td>20</td><td>Chengules</td><td>2</td></tr></tbody></table></div>\n<p class="src">Ficha: FPB. Pontos: placar do pavilhão. As estatísticas individuais completas entram quando a FPB as publicar.</p>\n<h2>Classificação da Série A</h2><div style="overflow-x:auto"><table class="box"><thead><tr><th>#</th><th>Equipa</th><th>J</th><th>V</th><th>D</th><th>PM</th><th>PS</th><th>Dif.</th><th>Pts</th></tr></thead><tbody><tr><td>1</td><td>UAA Aroso / Empizinhos</td><td>11</td><td>11</td><td>0</td><td>892</td><td>703</td><td>+189</td><td><b>22</b></td></tr><tr><td>2</td><td>BC Valença</td><td>11</td><td>9</td><td>2</td><td>918</td><td>756</td><td>+162</td><td><b>20</b></td></tr><tr><td>3</td><td>NCR Valongo/Comida c Amor</td><td>11</td><td>9</td><td>2</td><td>904</td><td>799</td><td>+105</td><td><b>20</b></td></tr><tr style="font-weight:700"><td>4</td><td>CDJ Régio</td><td>11</td><td>8</td><td>3</td><td>876</td><td>719</td><td>+157</td><td><b>19</b></td></tr><tr><td>5</td><td>CAAS Padaria Ribeiro</td><td>10</td><td>7</td><td>3</td><td>850</td><td>663</td><td>+187</td><td><b>17</b></td></tr><tr><td>6</td><td>Monção BC</td><td>10</td><td>7</td><td>3</td><td>786</td><td>607</td><td>+179</td><td><b>17</b></td></tr><tr><td>7</td><td>Maia Basket B</td><td>10</td><td>6</td><td>4</td><td>796</td><td>614</td><td>+182</td><td><b>16</b></td></tr><tr><td>8</td><td>GDB Leça</td><td>10</td><td>5</td><td>5</td><td>758</td><td>696</td><td>+62</td><td><b>15</b></td></tr><tr><td>9</td><td>Mirandela BC / O Cerdoura</td><td>11</td><td>4</td><td>7</td><td>734</td><td>793</td><td>-59</td><td><b>15</b></td></tr><tr style="font-weight:700"><td>10</td><td>CD Aves</td><td>10</td><td>4</td><td>6</td><td>705</td><td>714</td><td>-9</td><td><b>14</b></td></tr><tr><td>11</td><td>ACR Vigorosa</td><td>11</td><td>2</td><td>9</td><td>674</td><td>881</td><td>-207</td><td><b>13</b></td></tr><tr><td>12</td><td>Bolacesto / Fullscreen</td><td>10</td><td>2</td><td>8</td><td>597</td><td>857</td><td>-260</td><td><b>12</b></td></tr><tr><td>13</td><td>SC Muya</td><td>11</td><td>0</td><td>11</td><td>642</td><td>979</td><td>-337</td><td><b>11</b></td></tr><tr><td>14</td><td>BC Limiense</td><td>11</td><td>0</td><td>11</td><td>592</td><td>943</td><td>-351</td><td><b>11</b></td></tr></tbody></table></div><p class="src">Classificação FPB a 13 dez. 2026, 02:00 (já com o CDJ Régio 70-56 CD Aves). Fonte: fpb.pt.</p>\n',
    reel='/nortebasket/video/regio-aves-reel',
    videos=[('/nortebasket/video/regio-aves-melhores-momentos', 'Melhores momentos: os 16 lances do jogo · Vídeo Freire Neto / Usina Vídeos')],
    resultados=RA_1212,
    galeria=None,
    proximo=('O CDJ Régio joga no domingo, 20 de dezembro, às 20:30, no Pavilhão Nortecoope, na Maia, com o Maia Basket B, e recebe o Monção BC a 9 de janeiro (21:00). '
             'O CD Aves recebe o BC Valença no sábado, 19 de dezembro, às 21:00, e visita a ACR Vigorosa, na Trofa, a 9 de janeiro (21:00). '
             'Fonte: ficha de jogo e calendário da FPB. Fotos: © Freire Neto / Usina Vídeos.'),
), dict(
    slug='fim-de-semana-12-13-dezembro',
    data='2026-12-10', data_txt='10 dez. 2026',
    etiqueta='Agenda do fim de semana · 11 a 13 dez.',
    titulo='Fim de semana: Valença recebe o líder Aroso, FC Porto vai a Portimão e CLIP × CPN no topo feminino',
    resumo='Os jogos das equipas do Norte de sexta a domingo, da Liga Betclic à 2.ª Divisão, com as posições na classificação da FPB e os resultados de meio da semana.',
    lead=('O fim de semana de 11 a 13 de dezembro tem três jogos de topo no Norte. '
          'Na 2.ª Divisão, o BC Valença, 2.º, recebe o UAA Aroso, que ganhou os dez jogos que fez; na 1.ª Divisão Feminina, o CLIP, 1.º e invicto, recebe o CPN, 3.º; '
          'e na CN1, FC Gaia e Juvemaia, empatados no topo da Série B, defrontam-se em Gaia. O FC Porto, líder da Liga Betclic, joga em Portimão.'),
    corpo=[
        ('Os resultados de meio da semana', [
            'Na Liga Betclic Feminina, o Basquete Barcelos perdeu no Pavilhão João Rocha com o Sporting por 74-70, e o SC Coimbrões recebeu o SL Benfica e perdeu por 70-85. '
            'O CAB Madeira perdeu pela primeira vez, em casa do Quinta dos Lombos (79-75), e partilha agora o 1.º lugar com o Benfica, ambos com 9 vitórias em 10 jogos.',
            'Na 2.ª Divisão, o Mirandela venceu o SC Muya por 69-56 e o Campinho, líder da Série 2, ganhou à Escola de Basquetebol do Benfica de Oliveira de Azeméis por 76-56. '
            'Nas senhoras, o Maia Basket B bateu o CTM Vila Pouca de Aguiar por 53-48 e o SC Maria da Fonte perdeu com o Marítimo por 59-65.']),
        ('Liga Betclic: Porto em Portimão, Póvoa em Queluz', [
            'O FC Porto, 1.º com 8 vitórias em 9 jogos, visita o Portimonense, 11.º, no sábado às 16:00. O Benfica, também com 8-1, recebe o Vitória SC, 9.º, às 17:00.',
            'O CD Póvoa ESC Online, 8.º (4-5), joga às 18:15 em Queluz, com o 6.º classificado. Às 16:00, há duelo direto entre a UD Oliveirense, 5.ª, e o Sporting, 4.º, na Simoldes Arena; '
            'a Ovarense, 3.ª, joga às 15:00 no Funchal com o CAB Madeira, e o SC Braga, 7.º, fecha o dia às 21:00 em Esgueira, com o último classificado. Na terça-feira, 15, a Oliveirense recebe o Queluz às 20:15.']),
        ('Proliga e CN1: três empatados na Série B', [
            'Na Proliga, o Maia Basket, 6.º, joga em Queluz no sábado às 15:00, e o Basquete Barcelos, 10.º, visita o Galitos, 3.º, às 18:30, em Aveiro. '
            'No domingo às 16:00, no Parque das Camélias, o SC Vasco da Gama, 14.º, recebe o SL Benfica B, último, num jogo entre equipas do fundo da tabela.',
            'Na CN1, o SC Beira-Mar, o Juvemaia e o FC Gaia têm 6 vitórias em 8 jogos na Série B. Sábado às 18:00, o FC Gaia recebe o Juvemaia, e às 18:30 o Beira-Mar joga em Aveiro com a AD Sanjoanense, 6.ª. '
            'O Académico, 5.º, recebe a Gafanha às 21:30.',
            'Na Série A, o líder CBP–TEB (7-1) recebe o AJCOD, que ainda não ganhou, às 16:30, em Penafiel. O Guifões, 5.º, recebe o SC Vasco da Gama B, 3.º, às 18:00; '
            'o FAC, 6.º, recebe o GDAS, 4.º, às 21:00, em Famalicão; e o CB Viana, 7.º, recebe o 2.º, o Gondomar, às 21:30.']),
        ('2.ª Divisão: Valença contra o invicto Aroso', [
            'O jogo da jornada na Série 1 da Zona Norte é no sábado às 17:30, em Valença: o BC Valença, 2.º com 9 vitórias e 1 derrota, recebe o UAA Aroso / Empizinhos, 1.º com 10-0.',
            'O CDJ Régio, 4.º (7-3), recebe o CD Aves, 9.º, às 15:00, no Pavilhão de Desportos de Vila do Conde. À noite, às 21:15, o Monção, 6.º (7-2), recebe o NCR Valongo, 3.º (8-2).',
            'No domingo às 18:30 há dois jogos no Grande Porto: CAAS, 5.º, contra Maia Basket B, 7.º, nos Salesianos do Porto, e Bolacesto, 11.º, contra GDB Leça, 8.º, em Gaia. '
            'Na Série 2, o GRIB, 3.º, recebe a Escola do Benfica de Oliveira de Azeméis no sábado às 20:30, e o FC Porto B, 6.º, joga com o CD Gumirães no domingo às 15:00.']),
        ('Nas senhoras: CLIP × CPN e Maia × SC Braga', [
            'Na 1.ª Divisão Feminina, a Zona Norte tem os dois jogos grandes do fim de semana. Sábado às 21:00, em Nogueira da Maia, o Maia Basket, 4.º (6-3), recebe o SC Braga, 2.º (8-1). '
            'Domingo às 18:30, o CLIP Teams, 1.º com 9 vitórias em 9 jogos, recebe o CPN, 3.º (7-2), no Colégio Luso Internacional do Porto.',
            'O CD Póvoa, 6.º (3-6), joga no sábado às 20:30 em Angra do Heroísmo, com o Boa Viagem, 8.º. O Académico recebe a Gafanha às 16:30, no Pavilhão Mário Navega.',
            'Na Liga Betclic Feminina, a Sanjoanense, 9.ª, recebe o Sporting, 3.º, no sábado às 16:00. No domingo, o Basquete Barcelos, 7.º, joga nos Açores com o União Sportiva, 5.º (11:30), '
            'o Esgueira, 6.º, visita o GDESSA (15:00) e o SC Coimbrões, 12.º, joga em Carcavelos com o Quinta dos Lombos, 4.º (15:30).',
            'Na 2.ª Divisão Feminina, a Série 3 abre na sexta às 21:45, no Parque das Camélias: SC Vasco da Gama, 2.º com 7-0, contra o Galitos B, 3.º (6-1). '
            'Também na sexta, a Juvemaia, 1.ª da Série 2 com 7-0, joga em Vila Real com a AAUTAD, 2.ª, às 21:30.']),
        ('Os jogos no Grande Porto e em Vila do Conde', [
            'Sábado: ATC × CDE Francisco Franco B (14:15, Vermoim), CDJ Régio × CD Aves (15:00, Vila do Conde), GD Bolacesto × Marítimo (16:00, Gaia), Académico × Gafanha (F, 16:30, Porto), '
            'FC Gaia × Juvemaia e Guifões × SC Vasco da Gama B (18:00), Maia Basket × SC Braga (F, 21:00, Nogueira da Maia) e Académico × Gafanha (CN1, 21:30, Porto).',
            'Domingo: NCR Valongo × UAA Aroso (F, 11:00, Ermesinde), SC Vasco da Gama × SL Benfica B (16:00, Porto), CLIP Teams × CPN, CAAS × Maia Basket B e Bolacesto × GDB Leça (18:30).',
            'O seu clube joga em casa e quer o jogo filmado, com fotografia e resumo no próprio fim de semana? Fale com o Norte Basket pelo WhatsApp +351 912 988 971 ou para freireneto@me.com.']),
    ],
    proximo='Os resultados do fim de semana saem no domingo à noite no Norte Basket. Horários, locais e classificações da FPB, a 10 de dezembro, sujeitos a alteração pelos clubes.',
    resultados=MEIO_10DEZ,
), dict(
    slug='naval-harrison-montoya-player-story',
    data='2026-12-09', data_txt='9 dez. 2026',
    etiqueta='Naval · Entrevistas',
    titulo='Harrison e Montoya: os americanos do Naval contam como chegaram a Portugal',
    resumo='Harrison Oriakhi (#13) e Ryan Montoya (#11) falam da primeira época na Europa, da família do Naval e do caminho pelo Showcase da MatchBall em Delaware.',
    lead=('Harrison Oriakhi, poste de Houston, e Ryan Montoya, base de Dallas, chegaram esta época ao Naval e já são peças importantes da equipa da Figueira da Foz. '
          'Nos Player Stories produzidos pela Usina Vídeos para a MatchBall, contam como chegaram a Portugal e o que encontraram no clube.'),
    corpo=[
        ('Harrison Oriakhi, #13', [
            'É a primeira época de Harrison fora dos Estados Unidos. «É uma nova oportunidade, posso crescer por mim», diz. O que mais o surpreendeu foi o ambiente: a equipa é «uma família» e os jogadores mais experientes ensinam-no todos os dias, «quer esteja a jogar bem ou mal».',
            'Treinava em Dallas quando foi ao MatchBall Showcase, em Delaware. Foi aí que fez a ligação com a CYM Portugal e chegou ao Naval. No campo, é a força do Naval perto do cesto: ressaltos, afundanços e jogo de poste.']),
        ('Ryan Montoya, #11', [
            'Montoya descreve a experiência como «incrível», da casa aos treinos e à equipa, e diz que recomenda o caminho a outros jogadores. Também ele chegou ao Naval pelo MatchBall Showcase de Delaware.',
            'É o base que organiza o jogo do Naval: interceções, assistências e contra-ataques, como o que acabou com uma bandeja de Harrison na Taça de Portugal, em Vila do Conde.']),
    ],
    videos=[('/nortebasket/video/matchball-player-story-harrison-naval', 'Harrison Oriakhi #13 · MatchBall Player Story · Produção: Usina Vídeos para a MatchBall'),
            ('/nortebasket/video/matchball-player-story-montoya-naval', 'Ryan Montoya #11 · MatchBall Player Story · Produção: Usina Vídeos para a MatchBall')],
    proximo='O Naval recebe o Atómicos Farmácia Sanal no domingo, 13 dez., às 15:00, na Figueira da Foz, para a 2.ª Divisão Masculina. É 3.º da Série 2, com 7 vitórias e 1 derrota. Vídeos: MatchBall (@matchballbasketball), com autorização.'
), dict(
    slug='domingo-6-dezembro-resultados',
    data='2026-12-07', data_txt='7 dez. 2026',
    etiqueta='Resultados · fim de semana 5 a 7 dez.',
    titulo='Barcelos goleia a Sanjoanense, CD Póvoa cai com o CPN e o UAA Aroso trava o Régio',
    resumo='O Basquete Barcelos venceu por 97-74 na Liga Feminina, o CPN ganhou na Póvoa por 87-79 e o UAA Aroso continua só com vitórias na 2.ª Divisão, agora frente ao CDJ Régio.',
    lead=('O domingo foi de vitórias claras para o Basquete Barcelos Gil Vicente, que bateu a Sanjoanense por 97-74, e para o CPN, que ganhou na Póvoa de Varzim por 87-79. '
          'Na 2.ª Divisão, o UAA Aroso venceu o CDJ Régio por 65-58 e segue invicto, com dez vitórias em dez jogos.'),
    corpo=[
        ('Liga Feminina: Barcelos arrasa no primeiro período', [
            'O Basquete Barcelos fez 35-15 no primeiro período e nunca deixou a Sanjoanense aproximar-se. Sydney Harris marcou 30 pontos e Vânia Sengo 28; Rebecca Taylor juntou 13 ressaltos e 9 assistências. '
            'A equipa de Barcelos fez 33 assistências, contra 13 da Sanjoanense, que teve em Macy Smith a melhor marcadora, com 22 pontos. Foi o jogo da «Chuva de Peluches» solidária no pavilhão de Barcelos.',
            'Em Aveiro, o Esgueira venceu o CDE Francisco Franco por 86-80, com 33 pontos e 10 assistências de Gabriela Raimundo. '
            'O Esgueira é 6.º, com 4 vitórias em 10 jogos; o Barcelos é 8.º, com 4 em 9. O CAB Madeira continua só com vitórias, nove em nove.']),
        ('1.ª Divisão Feminina: o CPN ganha nos ressaltos', [
            'O CPN chegou ao intervalo a ganhar por 42-34 na Póvoa e segurou a vantagem até ao fim (87-79). Tatum Thompson fez 20 pontos e 17 ressaltos e o CPN ganhou a luta das tabelas por 50-31. '
            'No CD Póvoa, Gemima Motema marcou 30 pontos, Camryn Lexow fez 21 pontos, 13 ressaltos e 7 roubos de bola e Maria Pequeno somou 21 pontos.',
            'No sábado, o SC Braga ganhou no Porto ao Académico por 75-41, com 16 pontos de Leonor Dias e 10 ressaltos de Jessica Azulay, e o Galitos bateu a Gafanha por 85-51 (22 pontos de Sara Rodrigues, 20 pontos e 13 ressaltos de Annalise Malone). '
            'O CLIP Teams lidera com nove vitórias em nove jogos, à frente do SC Braga (8-1) e do CPN (7-2). O CD Póvoa é 6.º (3-6).']),
        ('2.ª Divisão: o Régio reage tarde em Aroso', [
            'O UAA Aroso ganhou a primeira parte por 40-25 e o CDJ Régio só reagiu depois do intervalo, com um parcial de 33-25 que não chegou para virar o jogo (65-58). '
            'O Aroso lidera a Série 1 da Zona Norte com dez vitórias em dez jogos; o Régio é 4.º, com 7-3, empatado com o CAAS, que venceu nas Aves por 70-50.',
            'O NCR Valongo ganhou ao Bolacesto por 80-74 e é 3.º, o Monção venceu na Maia por 75-63 e o Mirandela bateu a Vigorosa por 76-63. Na Série 2, o GRIB ganhou em Viseu ao CD Gumirães por 73-56.']),
        ('CN1: o CBP reforça a liderança', [
            'O CBP ganhou em Braga ao GDAS por 78-65, com 25 pontos de Adam Brazil, e lidera a Série A com sete vitórias em oito jogos. No GDAS, Diego Soares fez 22 pontos, 12 ressaltos e 8 desarmes de lançamento. '
            'No domingo, o SC Vasco da Gama B venceu o CB Viana por 71-66, apesar dos 23 pontos e 10 ressaltos de Latera Abdeta. O jogo AJCOD × Guifões ainda não tem resultado no site da FPB.']),
        ('2.ª Divisão Feminina', [
            'O Club 5Basket Gondomar bateu o GD Bolacesto por 87-65 e continua só com vitórias na Série 1 (8-0). O Vitória SC perdeu no Funchal com o Marítimo (83-58) no sábado, mas ganhou no domingo ao CDE Francisco Franco B por 61-55. '
            'O CB Viana venceu o ATC por 76-23, o SC Maria da Fonte ganhou ao SC Braga B por 61-41 e a Juvemaia (7-0) bateu o GDBL Paradela por 74-38.']),
    ],
    proximo=('Sábado, 12 dez.: Portimonense × FC Porto (16:00) e Queluz × CD Póvoa ESC Online (18:15) na Liga Betclic; CDJ Régio × CD Aves (15:00, Vila do Conde) e BC Valença × UAA Aroso (17:30) na 2.ª Divisão; '
             'Maia Basket × SC Braga (21:00) e Boa Viagem × CD Póvoa (20:30) na 1.ª Divisão Feminina. Domingo, 13 dez.: CLIP Teams × CPN (18:30), o jogo de topo da 1.ª Divisão Feminina, e União Sportiva × Barcelos (11:30) na Liga Feminina. '
             'Estatísticas: fichas oficiais dos jogos, FPB.'),
    resultados=DOM_6DEZ,
), dict(
    slug='natal-solidario-barcelos-braga',
    data='2026-12-07', data_txt='7 dez. 2026',
    etiqueta='Basquetebol solidário · Natal',
    titulo='Natal solidário do basquetebol começa no Norte, com Barcelos e o SC Braga',
    resumo='O Basquete Barcelos Gil Vicente fez uma «Chuva de Peluches» no jogo com a Sanjoanense e as equipas do SC Braga juntaram-se à recolha do Banco Alimentar.',
    lead=('A onda solidária de Natal do basquetebol português começou no Norte. '
          'A FPB destacou as primeiras iniciativas de clubes e associações, com Barcelos e Braga à cabeça, numa lista que vai atualizar até ao Natal.'),
    corpo=[
        ('Peluches em Barcelos', [
            'O Basquete Barcelos Gil Vicente recuperou uma iniciativa da época passada e fez uma «Chuva de Peluches» no pavilhão, no jogo com a Sanjoanense, que também se associou à causa. '
            'Os peluches vão ser entregues a uma IPSS local.']),
        ('Braga com o Banco Alimentar', [
            'As várias equipas de basquetebol do SC Braga juntaram-se numa campanha de apoio à recolha de bens essenciais do Banco Alimentar, na cidade.']),
        ('O seu clube também tem uma ação de Natal?', [
            'O Norte Basket quer divulgar as iniciativas solidárias dos clubes do Norte, da formação aos seniores. '
            'Envie fotos e informação pelo WhatsApp +351 912 988 971 ou para freireneto@me.com.']),
    ],
    insta=[('https://www.instagram.com/p/Dgpg8fvDRzW/', 'Federação Portuguesa de Basquetebol (@fpbasquetebol)'),
           ('https://www.instagram.com/p/DgnDugQiDZT/', 'SC Braga Modalidades (@scbragamodalidades)')],
    proximo='A FPB vai continuar a atualizar a lista de iniciativas solidárias de clubes e associações até ao Natal. Fonte: FPB.'
), dict(
    slug='sabado-5-dezembro-porto-vence-sporting',
    data='2026-12-05', data_txt='5 dez. 2026',
    etiqueta='Resultados · sábado, 5 dez.',
    titulo='FC Porto ganha ao Sporting em Lisboa e segura a liderança da Liga Betclic',
    resumo='O FC Porto venceu o Sporting por 90-83 no Pavilhão João Rocha, o Benfica ganhou em Braga, a Ovarense passou os 100 pontos e o CD Póvoa perdeu em casa com a Oliveirense. Estatísticas e destaques da FPB.',
    lead=('O FC Porto venceu o Sporting CP por 90-83, este sábado, no Pavilhão João Rocha, em Lisboa, e somou a 8.ª vitória em 9 jogos na Liga Betclic Masculina. '
          'Os dragões ganharam três dos quatro períodos e fizeram 8 roubos de bola, contra nenhum do Sporting.'),
    corpo=[
        ('Sporting 83-90 FC Porto', [
            'O FC Porto entrou melhor (14-20 no 1.º período) e foi para o intervalo a ganhar por 41-35. '
            'O Sporting reagiu no 3.º período (27-23) e aproximou-se para 62-64, mas os portistas fecharam o jogo com um último período de 26-21.',
            'Miguel Queiroz foi o melhor do FC Porto, com 18 pontos, 5 ressaltos e 4 assistências (25 de valorização). Thomas Bropleh fez 4 assistências e Tanner Omlid 3 roubos de bola. '
            'No Sporting, Francisco Amarante marcou 22 pontos e Javian Davis fez 17 pontos e 11 ressaltos.',
            'Os números explicam o resultado: o FC Porto lançou melhor de dois (55% contra 44%) e de três (37% contra 33%), fez mais assistências (19 contra 15) e perdeu menos bolas (8 contra 13). '
            'O Sporting ganhou nos ressaltos, por 46-35. Estiveram 550 espectadores no pavilhão.']),
        ('SC Braga 82-103 SL Benfica', [
            'Na AMCO Arena, o Benfica construiu a vitória logo no 1.º período (20-33) e ganhou por 103-82. '
            'Abou Gakou fez 22 pontos e 7 ressaltos pelo SC Braga; Aaron Broussard também marcou 22 pelo Benfica e Eugene Crandall IV fez 7 assistências e 6 roubos de bola. O Benfica fez 17 roubos de bola.']),
        ('Ovarense 105-71 Esgueira', [
            'No dérbi do distrito de Aveiro, a Ovarense ganhou por 105-71, com um 3.º período de 32-12. '
            'A equipa de Ovar fez 30 assistências e ganhou os ressaltos por 53-33. Leon Ayres marcou 16 pontos, Render Woods fez 10 assistências e Jonathan Silva somou 9 pontos, 6 ressaltos e 5 assistências. '
            'No Esgueira, que continua sem vitórias, Zion Young marcou 24 pontos.',
            'Em Guimarães, o Vitória SC perdeu com o Queluz por 79-90.']),
        ('CD Póvoa 68-81 UD Oliveirense', [
            'Na Póvoa de Varzim, a UD Oliveirense ganhou por 81-68 e passou o CD Póvoa na classificação. Os visitantes venceram os três primeiros períodos e chegaram a ter 21 pontos de vantagem (45-66) antes de um último período de 23-15 dos poveiros.',
            'A Oliveirense dominou os ressaltos (53-33) e acertou 90% dos lances livres, contra 43% do CD Póvoa. Prentiss Nixon foi o melhor marcador do jogo, com 18 pontos, e Cândido Sá apanhou 8 ressaltos. No CD Póvoa, Matic Lamut fez 16 pontos e Betinho Gomes 7 ressaltos. Estiveram 573 espectadores no pavilhão.']),
        ('Proliga e CN1', [
            'Na Proliga, o Maia Basket ganhou à Académica por 92-77, o Basquete Barcelos bateu o Sampaense por 78-67 e o Galitos venceu em Santo André o BSA por 81-77. '
            'No Porto, o SC Vasco da Gama perdeu com o líder Sangalhos por 82-98.',
            'Na CN1, o SC Beira-Mar ganhou em Nogueira da Maia ao Juvemaia por 78-66, no jogo entre os dois primeiros da Série B. '
            'O Académico FC venceu a AD Sanjoanense por 90-82, o FC Gaia ganhou em Valbom ao FIDES por 76-66 e o Club 5Basket Gondomar bateu o FAC por 71-66.']),
        ('2.ª Divisão e senhoras', [
            'Na 2.ª Divisão, o BC Valença ganhou ao SC Muya por 76-61, o GDB Leça venceu o BC Limiense por 93-36 e o ACR Vale Cambra bateu o Febres por 74-70. O FC Porto B perdeu em Coimbra (59-73). '
            'Na sexta-feira, o Naval, que eliminou o CD José Régio da Taça, ganhou por 77-73 no campo do Campinho, que ainda não tinha perdido.',
            'Nas senhoras, o CLIP ganhou em casa do Maia Basket por 82-31 e continua só com vitórias na 1.ª Divisão. '
            'O SC Coimbrões perdeu com o GDRAR (76-85) na Liga Betclic e o CPN B venceu o GDAS por 77-30 na 2.ª Divisão.']),
    ],
    proximo=('Domingo: Basquete Barcelos × Sanjoanense (Liga Betclic F, 15:30), CD Póvoa × CPN (1.ª Div. F, 18:45) '
             'e UAA Aroso × CD José Régio (2.ª Div., 20:30). Estatísticas e resultados: fichas de jogo da FPB.'),
    resultados=SAB_5DEZ,
), dict(
    slug='fim-de-semana-5-6-dezembro',
    data='2026-12-04', data_txt='4 dez. 2026',
    etiqueta='Agenda do fim de semana · 5 e 6 dez.',
    titulo='Fim de semana: Régio visita o líder Aroso, Porto joga em Alvalade e há duelo no topo da CN1',
    resumo='Os jogos das equipas do Norte no fim de semana de 5 e 6 de dezembro, da Liga Betclic à 2.ª Divisão, e os resultados da jornada de terça-feira.',
    lead=('O fim de semana de 5 e 6 de dezembro traz jogos grandes para as equipas do Norte. '
          'O FC Porto, líder da Liga Betclic, joga em casa do Sporting, o CD José Régio vai ao campo do UAA Aroso, que ainda não perdeu na 2.ª Divisão, '
          'e na CN1 o Juvemaia recebe o SC Beira-Mar, num jogo entre os dois primeiros da Série B.'),
    corpo=[
        ('Os resultados de terça-feira', [
            'Na 2.ª Divisão, o CD José Régio venceu o SC Muya por 93-54, em Vila do Conde, dois dias depois da eliminação na Taça. '
            'O UAA Aroso ganhou ao CAAS por 63-57 e continua só com vitórias, e o NCR Valongo bateu o Maia Basket B por um ponto, 81-80.',
            'O Naval, que eliminou o Régio da Taça, ganhou ao ASSSCC por 90-48, e o FC Porto B venceu o ACR Vale Cambra por 87-58. '
            'Na Taça de Portugal, o FC Gaia ganhou na Gafanha por 103-72 e o GDAS Basket eliminou a AD Sanjoanense por 86-75.',
            'Nas senhoras, a semana foi difícil para o Norte na Liga Betclic: o Esgueira perdeu com o CAB Madeira (73-106) e a Sanjoanense com a União Sportiva (59-88).']),
        ('Liga Betclic: Porto em Alvalade, Póvoa em casa', [
            'No sábado, o FC Porto, 1.º com 7 vitórias em 8 jogos, visita o Sporting às 15:00, no Pavilhão João Rocha. '
            'À mesma hora, o Vitória SC recebe o Queluz em Guimarães, e às 16:00 há dérbi do distrito de Aveiro na Arena de Ovar: Ovarense, 3.ª, contra o Esgueira, que ainda não ganhou.',
            'O SC Braga recebe o SL Benfica às 18:00, na AMCO Arena, e o CD Póvoa ESC Online fecha o dia às 21:00, em casa, com a UD Oliveirense. '
            'Póvoa e Oliveirense estão separados por um ponto, na luta pelo 6.º lugar.']),
        ('Proliga e CN1', [
            'Na Proliga, o SC Vasco da Gama recebe o líder Sangalhos no sábado às 18:30, no Parque das Camélias, no Porto. '
            'O Maia Basket joga em casa com a Académica (16:00) e o Basquete Barcelos recebe o Sampaense (18:30).',
            'Na CN1, o líder da Série A, o CBP–TEB, joga em Braga com o GDAS Basket (sábado, 21:00), e na Série B o Juvemaia recebe o SC Beira-Mar às 18:30, em Nogueira da Maia. '
            'O Guifões viaja para defrontar o AJCOD (21:30) e o Gondomar recebe o FAC às 16:30.']),
        ('2.ª Divisão: Aroso contra Régio no domingo', [
            'O jogo da jornada na Zona Norte é no domingo às 20:30, no Porto: o UAA Aroso, que ganhou os 9 jogos que fez, recebe o CD José Régio, que vem de uma vitória por 93-54. '
            'No sábado, o BC Valença, que só perdeu um jogo, visita o SC Muya.',
            'Ainda no domingo, o Maia Basket B recebe o Monção (11:30), o NCR Valongo recebe o Bolacesto (18:30) e o CD Aves joga com o CAAS (20:30).']),
        ('Nas senhoras', [
            'Na Liga Betclic Feminina, há dérbi do Norte no domingo às 15:30, em Barcelos: Basquete Barcelos contra Sanjoanense. '
            'O Esgueira recebe o Francisco Franco às 15:00 e o SC Coimbrões joga em Gaia no sábado, às 16:00.',
            'Na 1.ª Divisão, o Maia Basket recebe a líder invicta, o CLIP, no sábado às 18:15, e o CD Póvoa recebe o CPN no domingo às 18:45.']),
    ],
    proximo='Os resultados do fim de semana saem no domingo à noite no Norte Basket. Horários e locais do calendário da FPB, sujeitos a alteração pelos clubes.',
    resultados=SEMANA_1DEZ,
), dict(
    slug='selecao-ranking-fiba-43',
    data='2026-12-03', data_txt='3 dez. 2026',
    etiqueta='Seleção Nacional · Ranking FIBA',
    titulo='Portugal sobe ao 43.º lugar do ranking FIBA, o melhor de sempre',
    resumo='A Seleção masculina subiu mais um lugar no ranking mundial da FIBA e passou o 44.º posto de 2012. Na Europa, é 23.ª.',
    lead=('A Seleção Nacional masculina está no 43.º lugar do ranking mundial da FIBA, atualizado a 1 de dezembro. '
          'É a melhor posição de sempre de Portugal, acima do 44.º lugar do final de 2012.'),
    corpo=[
        ('Uma subida de dois anos', [
            'Os Linces de Mário Gomes estavam em 56.º antes do EuroBasket de 2025 e subiram para 47.º em setembro desse ano. '
            'Na atualização anterior chegaram ao 44.º lugar, igualando o recorde, e agora passam para 43.º, o 23.º lugar no ranking europeu.',
            'A subida chega depois da janela de novembro da qualificação para o Mundial 2027, em que Portugal venceu a Ucrânia e perdeu na Geórgia.']),
        ('E a Seleção feminina', [
            'A Seleção feminina mantém o 40.º lugar mundial e o 20.º europeu, com 165,6 pontos. '
            'Este ranking ainda não inclui os jogos da janela de novembro.']),
    ],
    proximo='O ranking da FIBA é atualizado periodicamente com os resultados internacionais das seleções. Fonte: FPB.',
), dict(
    slug='selecao-georgia-mundial-2027',
    data='2026-11-29', data_txt='29 nov. 2026',
    etiqueta='Seleção Nacional · Qualificação Mundial 2027',
    titulo='Seleção perde na Geórgia e fica mais longe do Mundial 2027',
    resumo='Portugal ganhava ao intervalo em Tbilisi, por 42-38, mas perdeu por 92-78 e continua em 4.º lugar no Grupo I, a duas jornadas do fim.',
    lead=('A Seleção Nacional perdeu na Geórgia por 92-78, este domingo, na 4.ª jornada do Grupo I da segunda fase de qualificação para o Mundial 2027. '
          'Portugal chegou ao intervalo a vencer por 42-38, mas não segurou a vantagem em Tbilisi.'),
    corpo=[
        ('As contas do grupo', [
            'A duas jornadas do fim, Portugal continua em 4.º lugar, com 15 pontos, menos dois do que a Geórgia, líder provisória. Só os três primeiros seguem para o Mundial.',
            'A Espanha e a Ucrânia também têm 15 pontos e ainda jogavam este domingo, com a Grécia e o Montenegro, que somam 13.']),
        ('O caminho até aqui', [
            'A equipa de Mário Gomes já tinha perdido com a Geórgia em agosto, em Matosinhos, por 98-90. '
            'Depois venceu em Espanha por 95-89, um triunfo histórico, e recebeu e bateu a Ucrânia por 95-90.']),
    ],
    proximo='Faltam duas jornadas no Grupo I. Portugal precisa de vencer e de esperar por resultados dos adversários diretos. Fonte: Lusa, via RTP.',
    resultados=SEL_GEO,
), dict(
    slug='liga-betclic-8-jornada-norte',
    data='2026-11-29', data_txt='29 nov. 2026',
    etiqueta='Liga Betclic Masculina · 8.ª jornada',
    titulo='Liga Betclic: FC Porto ganha o dérbi ao CD Póvoa e Vitória SC vence no último segundo',
    resumo='O FC Porto venceu o CD Póvoa por 83-74, o Vitória SC ganhou em Oliveira de Azeméis por 85-84 e Gonçalo Delgado entrou no Cinco Ideal da jornada.',
    lead=('O FC Porto ganhou o dérbi do Norte ao CD Póvoa / ESC Online por 83-74, este domingo, na Dragão Arena, e fechou a 8.ª jornada da Liga Betclic Masculina. '
          'No sábado, o Vitória SC venceu a UD Oliveirense por 85-84, com um lançamento nos últimos segundos.'),
    corpo=[
        ('FC Porto controla o dérbi', [
            'Os dragões entraram melhor, com um parcial de 23-14 no 1.º período, e foram para o intervalo a vencer por 45-31. '
            'O CD Póvoa reagiu no 3.º período (16-23) e reduziu para 61-54, mas o FC Porto ganhou o último por 22-20.',
            'A equipa da Póvoa de Varzim ganhou a luta das tabelas por 48-36, mas os portistas foram mais eficazes no lançamento e fizeram 11 roubos de bola. '
            'Gonçalo Delgado foi o MVP do jogo, com 14 pontos, 9 ressaltos e 24 de valorização. No CD Póvoa, Brody Whitaker e Abdulrahman Bah marcaram 15 pontos cada.']),
        ('Finais apertados no sábado', [
            'Em Oliveira de Azeméis, Prentiss Nixon pôs a UD Oliveirense na frente a 20 segundos do fim, mas Malcom Drumwright (18 pontos, 11 assistências) deu a vitória ao Vitória SC por 85-84.',
            'O SC Braga esteve na frente durante grande parte do jogo em Carcavelos, mas perdeu com o Queluz por 82-76 depois de um último período de 25-14. '
            'Jordan Sibert (19 pontos) e Abou Gakou (18 pontos, 9 ressaltos) foram os melhores dos bracarenses.',
            'Em Aveiro, o Esgueira perdeu com o CAB Madeira por 82-86, apesar dos 21 pontos de Prince Onyeka Jr. '
            'No domingo, a Ovarense GAVEX quase recuperou de 12 pontos de desvantagem na Luz e perdeu por 88-85 com o SL Benfica.']),
        ('Três do Norte no Cinco Ideal', [
            'Justice Shoats, do Queluz, foi o MVP da jornada. O Cinco Ideal tem três jogadores de equipas do Norte e de Aveiro: '
            'Gonçalo Delgado (FC Porto), Abou Gakou (SC Braga) e Prince Onyeka Jr. (Esgueira Aveiro OLI), com Miguel Tomley (CAB Madeira).']),
    ],
    proximo='A agenda dos jogos em casa das equipas do Norte na Liga Betclic está na página inicial do Norte Basket. Fonte: notícias e estatísticas da FPB.',
    resultados=LB_J8,
), dict(
    slug='cn1-7-jornada-norte',
    data='2026-11-29', data_txt='29 nov. 2026',
    etiqueta='CN1 Masculina · 7.ª jornada',
    titulo='CN1: CBP–TEB ganha o duelo de líderes e fica sozinho no topo da Série A',
    resumo='O CBP–TEB venceu em São Pedro da Cova, o Guifões ganhou em Braga e o Juvemaia continua a liderar a Série B.',
    lead=('O CBP–TEB foi a São Pedro da Cova vencer o Club 5Basket Gondomar por 98-88 e ficou sozinho no 1.º lugar da Série A '
          'da CN1 Masculina, com 6 vitórias em 7 jogos. A 7.ª jornada jogou-se a 28 e 29 de novembro.'),
    corpo=[
        ('Série A: Guifões ganha em Braga', [
            'O duelo entre os dois líderes da Série A acabou com 10 pontos de diferença para o CBP–TEB, que soma agora 13 pontos, mais um do que o Gondomar.',
            'O Guifões SC ganhou ao GDAS Basket / Forte Store em Braga, por 81-78, e subiu ao 3.º lugar, com 11 pontos, empatado com o SC Vasco da Gama B e o GDAS.',
            'O CB Viana NORTALUGA venceu o FAC – Crédito Agrícola por 53-44, o resultado mais baixo da jornada, e o SC Vasco da Gama B ganhou ao AJCOD por 88-71, no Porto.']),
        ('Série B: Juvemaia segura a liderança', [
            'O Juvemaia Mecprec ganhou em São João da Madeira à AD Sanjoanense por 88-83 e continua no 1.º lugar, com 6 vitórias em 7 jogos.',
            'Atrás, o SC Beira-Mar venceu em Valbom o FIDES por 91-74, e o FC Gaia fez a maior diferença da jornada, 92-58 ao Gafanha Rascunhos Urbano. Os dois têm 12 pontos.',
            'O Académico FC perdeu em casa com o Olivais FC por 90-92.']),
        ('Os números da época', [
            'Paul Johnson, do Gafanha Rascunhos Urbano, continua a ser o melhor marcador da CN1, com 175 pontos em 7 jogos (25,0 por jogo). '
            'Gustavo Nunes, do Guifões SC, leva 88 ressaltos, 12,6 por jogo.']),
    ],
    proximo=('No sábado, 5 de dezembro, o líder CBP–TEB joga em Braga com o GDAS Basket / Forte Store (21:00). '
             'Na Série B, o Juvemaia Mecprec recebe o 2.º classificado, o SC Beira-Mar, às 18:30, no Pavilhão Municipal de Nogueira da Maia.'),
    resultados=CN1_J7,
), dict(
    slug='cn1-6-jornada-norte',
    data='2026-11-24', data_txt='24 nov. 2026',
    etiqueta='CN1 Masculina · 6.ª jornada',
    titulo='CN1: Gondomar vence em Guifões e o Juvemaia segura o FIDES por dois pontos',
    resumo='Resultados e destaques das equipas do Norte e de Aveiro na 6.ª jornada da CN1 Masculina.',
    lead=('O Club 5Basket Gondomar foi ganhar a Guifões por 90-85 e o Juvemaia Mecprec venceu o FIDES por 70-68, '
          'o resultado mais curto entre as equipas da nossa zona na 6.ª jornada da CN1 Masculina, jogada a 21 e 22 de novembro.'),
    corpo=[
        ('Gondomar sempre na frente', [
            'Em Guifões, o Gondomar esteve na frente desde o primeiro período e fechou o jogo com cinco pontos de vantagem. '
            'Kenni Biongo liderou os visitantes com 22 pontos, nove ressaltos e 24 de valorização. '
            'Do lado do Guifões SC, Gustavo Nunes fez um duplo-duplo de 18 pontos e 13 ressaltos, com 25 de valorização.']),
        ('Juvemaia ganha por dois', [
            'O Juvemaia Mecprec ganhou ao FIDES por 70-68. Zach Smith marcou 26 pontos, com 22 de valorização. '
            'Pelo FIDES, Daniel Ramos teve a valorização mais alta do encontro, 23, com 12 pontos e 14 ressaltos.']),
        ('Penafiel, Famalicão e Gaia', [
            'Em Penafiel, o CBP–TEB venceu o CB Viana NORTALUGA por 78-59, depois de chegar ao intervalo a ganhar por 39-31. '
            'A ficha oficial do jogo não tem estatísticas individuais.',
            'O FAC – Crédito Agrícola, de Famalicão, bateu o SC Vasco da Gama B por 71-60, com a diferença feita sobretudo no terceiro período.',
            'O FC Gaia venceu o Académico FC por 78-65 e esteve na frente durante quase todo o jogo. '
            'Zekiah Owens somou 15 pontos, nove ressaltos e duas assistências, com 22 de valorização. '
            'No Académico, Tiago Pires marcou 19 pontos e apanhou cinco ressaltos.']),
        ('Beira-Mar com a maior diferença', [
            'O SC Beira-Mar fez 102-67 ao Gafanha Rascunhos Urbano, a maior diferença da jornada entre as equipas da zona. '
            'Somou 24 assistências, 46 ressaltos e 16 roubos de bola. Jacquelino Mendonça fez 20 pontos e 11 ressaltos, com 26 de valorização.']),
        ('Os números da jornada', [
            'Nos jogos com estatísticas na ficha oficial, Zach Smith (Juvemaia Mecprec) foi o melhor marcador das equipas da zona, com 26 pontos. '
            'Jacquelino Mendonça (SC Beira-Mar) teve a valorização mais alta, 26.']),
    ],
    proximo='No sábado, 28 de novembro, há duelo de líderes na Série A: o Club 5Basket Gondomar recebe o CBP–TEB às 16:30, no Pavilhão Municipal de São Pedro da Cova. Na Série B, o líder Juvemaia Mecprec joga em São João da Madeira com a AD Sanjoanense, às 15:30.',
    resultados=CN1_J6,
)]

# ---------------------------------------------------------------- estilo
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;800&family=Barlow:wght@400;600&display=swap" rel="stylesheet">')

CSS = """
.prog{position:fixed;top:0;left:0;right:0;height:3px;background:var(--bola);transform:scaleX(0);transform-origin:0 0;z-index:60}.lb{position:fixed;inset:0;z-index:100;background:rgba(4,10,20,.96);display:flex;align-items:center;justify-content:center}.lb[hidden]{display:none}.lb figure{margin:0;max-width:94vw;max-height:88vh;display:flex;flex-direction:column;align-items:center}.lb img{max-width:94vw;max-height:80vh;object-fit:contain}.lb figcaption{margin-top:10px;font-size:15px;color:var(--mut);text-align:center;padding:0 16px}.lb button{position:absolute;background:rgba(255,255,255,.08);color:#fff;border:0;width:52px;height:52px;border-radius:50%;font-size:34px;line-height:1;cursor:pointer}.lb button:hover{background:rgba(255,255,255,.18)}.lb-x{top:14px;right:14px}.lb-p{left:12px;top:50%;margin-top:-26px}.lb-n{right:12px;top:50%;margin-top:-26px}.lb-c{position:absolute;top:26px;left:20px;font-family:var(--bc);font-weight:700;font-size:18px;color:var(--mut)}.galx a{cursor:zoom-in}.galx.all{grid-template-columns:repeat(4,minmax(0,1fr))}@media(max-width:900px){.galx.all{grid-template-columns:repeat(2,minmax(0,1fr))}}.share{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}.share .btn{font:inherit;cursor:pointer}.lt{margin-top:48px}.rels{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:16px}@media(max-width:760px){.rels{grid-template-columns:1fr}}.rel{display:flex;flex-direction:column;gap:6px;padding:18px;background:var(--a2);border:1px solid var(--line);border-radius:6px;text-decoration:none}.rel b{font-family:var(--bc);font-size:22px;line-height:1.1}.rel:hover{border-color:var(--o)}.rede{padding:56px 0;border-top:1px solid var(--line)}.sites{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:24px}@media(max-width:900px){.sites{grid-template-columns:1fr}}.site{display:flex;gap:14px;align-items:flex-start;padding:16px;background:var(--a2);border:1px solid var(--line);border-radius:6px;text-decoration:none}.site:hover{border-color:var(--o)}.site .sl{flex:0 0 64px;height:64px;border-radius:8px;background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden}.site .sl.dk{background:#1B3A6B;padding:6px}.site .sl img{width:100%;height:100%;object-fit:contain}.site b{display:block;font-family:var(--bc);font-size:22px}.site .mut{display:block;font-size:15px;line-height:1.45}.site em{display:block;font-style:normal;color:var(--o);font-weight:600;font-size:15px;margin-top:6px}.fnet{margin-top:14px;font-size:14px}.fnet a{color:var(--mut)}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
:root{--o:#A9D6F5;--bola:#E8772E;--k:#081629;--a:#16325A;--a2:#0D2140;--w:#FFFFFF;--mut:#AFC0D6;--line:#23406B;--bc:'Barlow Condensed',system-ui,sans-serif;--bt:Barlow,system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:72px}
body{margin:0;background:var(--k);color:var(--w);font-family:var(--bt);font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}img{max-width:100%;display:block}
:focus-visible{outline:3px solid var(--o);outline-offset:3px}
.wrap{max-width:1200px;margin:0 auto;padding:0 20px}
h1,h2,h3{font-family:var(--bc);font-weight:800;line-height:1.02;margin:0;text-wrap:balance}
h2{font-size:clamp(32px,4.4vw,52px);text-transform:uppercase;letter-spacing:.01em}
h3{font-size:24px;letter-spacing:.01em}
p{margin:0;text-wrap:pretty}
.lead{font-size:19px;color:#E4E5E7;max-width:62ch}
.mut{color:var(--mut)}
.tag{display:inline-block;font-family:var(--bc);font-weight:600;font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:var(--o)}
.todo{display:block;padding:12px 16px;border:1px dashed var(--line);color:var(--mut);font-size:15px}
section{padding:80px 0;border-top:1px solid var(--line)}
.head{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px;margin-bottom:32px}
.head p{max-width:52ch}
/* botões */
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:12px 22px;font-family:var(--bc);font-weight:800;font-size:20px;letter-spacing:.03em;text-transform:uppercase;text-decoration:none;line-height:1;clip-path:polygon(10px 0,100% 0,100% calc(100% - 10px),calc(100% - 10px) 100%,0 100%,0 10px)}
.btn.p{background:var(--o);color:var(--k)}.btn.p:hover{background:#C6E5FA}
.btn.s{background:var(--a);color:var(--w)}.btn.s:hover{background:#1E5AA8}
.btn svg{flex:none}
.apoio{font-size:14px;color:var(--mut);margin-top:10px}
.lk{color:var(--w);font-weight:600;text-decoration:underline;text-decoration-color:var(--o);text-underline-offset:4px}
.lk:hover{color:var(--o)}
/* nav */
.nav{position:sticky;top:0;z-index:20;background:var(--k);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;gap:24px;height:64px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;flex:none}
.brand b{font-family:var(--bc);font-weight:800;font-size:24px;letter-spacing:.04em}
.brand b span{color:var(--o)}
.links{display:flex;gap:16px;margin-left:auto;overflow-x:auto;scrollbar-width:none}
.links::-webkit-scrollbar{display:none}
.links a{font-family:var(--bc);font-weight:600;font-size:16px;letter-spacing:.04em;text-transform:uppercase;text-decoration:none;white-space:nowrap;color:#D5D7DA;padding:8px 0}
.links a:hover,.links a[aria-current]{color:var(--o)}
/* topo */
.hero{padding:72px 0 80px;border-top:0}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:48px;align-items:center}
.hero h1{font-size:clamp(48px,7vw,92px);text-transform:uppercase}
.hero h1 span{color:var(--o)}
.hero .lead{margin-top:20px}
.hero .acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
.hero .prova{margin-top:28px;display:flex;flex-wrap:wrap;gap:8px 24px;font-size:15px;color:var(--mut)}
.hero .prova b{color:var(--w);font-weight:600}
.foto{margin:0;justify-self:end;width:100%;max-width:480px}
.foto img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;background:var(--a)}
.foto figcaption{font-size:13px;color:var(--mut);margin-top:8px}
/* destaque */
.dest{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);background:var(--a2);border:1px solid var(--line)}
.dest:hover h3{color:var(--o)}
.dest .txt{padding:32px;display:flex;flex-direction:column;gap:14px;align-items:flex-start}
.dest h3{font-size:clamp(30px,3.4vw,44px);transition:color .2s}
.dest .side{padding:24px 28px;background:var(--a)}
.meta{font-size:14px;color:var(--mut)}
/* placares */
.board{width:100%;border-collapse:collapse;font-family:var(--bc);font-size:21px;font-variant-numeric:tabular-nums}
.board caption{text-align:left;padding-bottom:12px}
.board caption b{display:block;font-weight:800;font-size:22px;letter-spacing:.03em;text-transform:uppercase}
.board caption span{font-family:var(--bt);font-size:14px;color:var(--mut)}
.board td{padding:10px 0;border-top:1px solid var(--line);vertical-align:middle}
.board td.t{font-weight:600;color:var(--mut);padding-right:12px}
.board td.t.v{color:var(--w)}
.board td.n{text-align:right;font-weight:800;width:3.2ch;color:var(--mut)}
.board td.n.v{color:var(--bola)}
.board td.x{width:20px;text-align:center;color:var(--line)}
.board tr td:first-child{width:auto}
.src{font-size:14px;color:var(--mut);margin-top:10px}
.src a{color:var(--mut)}
.grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:48px}
.agenda{list-style:none;margin:0;padding:0}
.agenda li{display:grid;grid-template-columns:120px minmax(0,1fr);gap:16px;padding:16px 0;border-top:1px solid var(--line)}
.agenda .d{font-family:var(--bc);font-weight:800;font-size:22px;line-height:1.1}
.agenda .d span{display:block;font-weight:600;font-size:18px;color:var(--o)}
.agenda .j{font-family:var(--bc);font-weight:800;font-size:22px;line-height:1.15}
/* classificações e números */
.cls{width:100%;border-collapse:collapse;font-family:var(--bc);font-size:19px;font-variant-numeric:tabular-nums}
.cls caption{text-align:left;padding-bottom:10px;font-weight:800;font-size:22px;letter-spacing:.03em;text-transform:uppercase}
.cls th{font-weight:600;font-size:14px;letter-spacing:.06em;color:var(--mut);text-align:right;padding:6px 0 6px 10px;border-bottom:1px solid var(--line)}
.cls th:first-child,.cls th:nth-child(2){text-align:left;padding-left:0}
.cls td{padding:9px 0 9px 10px;border-bottom:1px solid var(--line);text-align:right}
.cls td.p{color:var(--mut);width:28px;text-align:left;padding-left:0}
.cls td.e{text-align:left;font-weight:600}
.cls td.pts{font-weight:800;color:var(--o)}
.cls .hide{display:table-cell}
.dests{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.dn{background:var(--a2);border:1px solid var(--line);padding:24px;display:flex;flex-direction:column;gap:10px}
.dn b{font-family:var(--bc);font-weight:800;font-size:56px;line-height:1;color:var(--bola);font-variant-numeric:tabular-nums}
.dn h3{font-size:22px}
.dn p{font-size:15px;color:#D5DEEA}
.scroll{overflow-x:auto}
/* vídeos */
.vids{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.vid{text-decoration:none;display:flex;flex-direction:column;gap:12px}
.vid .th{position:relative;aspect-ratio:16/9;background:var(--a);overflow:hidden}
.vid .th img{width:100%;height:100%;object-fit:cover}
.vid .th iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vid .pl{position:absolute;left:12px;bottom:12px;width:44px;height:44px;background:var(--bola);display:grid;place-items:center;clip-path:polygon(8px 0,100% 0,100% calc(100% - 8px),calc(100% - 8px) 100%,0 100%,0 8px)}
.vid b{font-family:var(--bc);font-weight:800;font-size:21px;line-height:1.1;display:block}
.vid:hover b{color:var(--o)}
.vid span{font-size:14px;color:var(--mut)}
.rds{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.rd{display:flex;gap:16px;align-items:center;padding:24px;background:var(--a2);border:1px solid var(--line);text-decoration:none;color:var(--o)}
.rd b{display:block;font-family:var(--bc);font-weight:800;font-size:26px;color:var(--w)}
.rd:hover b{color:var(--o)}
.cob{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:32px;margin-bottom:32px;padding:32px;background:var(--a2);border:1px solid var(--line)}
.cob h3{font-size:clamp(30px,3.4vw,42px);text-transform:uppercase;margin:8px 0 10px}
.reel{display:block;width:100%;max-width:400px;height:auto;margin:16px auto 0;border-radius:8px;background:#000}.inl{margin:20px 0 28px}.inl a{display:block;cursor:zoom-in}.inl img{width:100%;height:auto;max-height:640px;object-fit:contain;border-radius:6px;background:var(--a2)}.inl figcaption{font-size:.85rem;color:var(--mut);margin-top:6px}.cls tr.hl td{background:rgba(232,119,46,.16);font-weight:700}.cls tr.hl td.e{color:#fff}.prox li.casa .j{color:var(--o)}.cls .loc{display:block;font-family:var(--b,inherit);font-weight:400;font-size:12px;color:var(--mut)}.resumo{margin:12px 0 0;padding-left:18px}.resumo li{margin:6px 0;line-height:1.5}.lances{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:16px}.lances video{width:100%;height:auto;border-radius:8px;background:#000;display:block}.lances figcaption{font-size:.85rem;color:var(--mut);margin-top:6px}@media(max-width:640px){.lances{grid-template-columns:1fr}}.galx{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:16px}.galx a{display:block;aspect-ratio:16/9;overflow:hidden;border-radius:4px;background:var(--a)}.galx img{width:100%;height:100%;object-fit:cover;display:block}@media(max-width:640px){.galx{grid-template-columns:repeat(2,minmax(0,1fr))}}.capa{margin:20px 0}.capa img{width:100%;height:auto;border-radius:6px;display:block}.capa figcaption{font-size:.85rem;opacity:.75;margin-top:6px}.gal{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.gal a:nth-child(n+5){display:none}
.gal a{display:block;aspect-ratio:3/4;overflow:hidden;background:var(--a)}
.gal img{width:100%;height:100%;object-fit:cover;transition:transform .25s}
.gal a:hover img{transform:scale(1.03)}
.live{display:inline-flex;align-items:center;gap:8px;font-family:var(--bc);font-weight:800;font-size:16px;letter-spacing:.08em;text-transform:uppercase;color:var(--k);background:var(--bola);padding:6px 12px}
/* faixas */
.duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.box{background:var(--a2);border:1px solid var(--line);padding:32px;display:flex;flex-direction:column;gap:16px;align-items:flex-start}
.box h3{font-size:30px;text-transform:uppercase}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.chips li{font-family:var(--bc);font-weight:600;font-size:19px;padding:8px 14px;background:var(--a)}
/* serviços */
.serv{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:56px;align-items:start}
.serv dl{margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 32px}
.serv dt{font-family:var(--bc);font-weight:800;font-size:24px;text-transform:uppercase;letter-spacing:.02em;padding-top:18px;border-top:1px solid var(--line)}
.serv dd{margin:4px 0 20px;color:#D5D7DA;font-size:16px}
.serv .side{position:sticky;top:96px;display:flex;flex-direction:column;gap:20px;align-items:flex-start}
/* contacto e rodapé */
.contacto{background:var(--o);color:var(--k);border-top:0}
.contacto h2{color:var(--k)}
.contacto .wrap{display:flex;flex-wrap:wrap;gap:32px;justify-content:space-between;align-items:center}
.contacto .btn.k{background:var(--k);color:var(--w)}
.contacto .btn.k:hover{background:#16325A}
.contacto p{max-width:46ch;margin-top:12px;font-size:18px}
.contacto .apoio{color:#0B1F3A}
.contacto a.mail{color:var(--k);font-weight:600}
footer{padding:40px 0;font-size:14px;color:var(--mut)}
footer .wrap{display:flex;flex-wrap:wrap;gap:12px 32px;justify-content:space-between;align-items:center}
footer a{color:var(--w)}
/* notícia */
.art{padding:56px 0 80px;border-top:0}
.art .wrap{max-width:780px}
.art h1{font-size:clamp(38px,5.4vw,64px);margin:12px 0 16px}
.art .by{font-size:15px;color:var(--mut);display:flex;flex-wrap:wrap;gap:4px 16px;padding-bottom:24px;border-bottom:1px solid var(--line)}
.art .by b{color:var(--w);font-weight:600}
.art .lead{margin:28px 0 8px;font-size:21px;line-height:1.55;color:var(--w)}
.art h2{font-size:30px;margin:40px 0 12px}
.art p+p{margin-top:16px}
.art .res{margin:40px 0;padding:28px;background:var(--a2);border:1px solid var(--line)}
.art .cta{margin-top:48px;padding:32px;background:var(--a);display:flex;flex-direction:column;gap:14px;align-items:flex-start}
.art .cta h2{margin:0}
.share{margin-top:32px;display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.back{display:inline-block;margin-bottom:8px;font-size:15px;color:var(--mut)}
@media (max-width:900px){
 .hero .wrap,.dest,.grid2,.serv,.duo{grid-template-columns:minmax(0,1fr)}
 .foto{max-width:none;justify-self:stretch}
 .foto img{aspect-ratio:1/1;object-position:50% 40%}
 .vids{grid-template-columns:repeat(2,minmax(0,1fr))}
 .dests{grid-template-columns:repeat(2,minmax(0,1fr))}
 .serv .side{position:static}
}
@media (max-width:560px){
 section{padding:56px 0}
 .hero{padding:32px 0 56px}
 .brand b{font-size:21px}
 .nav .wrap{gap:16px}
 .vids{grid-template-columns:minmax(0,1fr)}
 .dests{grid-template-columns:minmax(0,1fr)}
 .cls .hide{display:none}
 .cls{font-size:17px}
 .serv dl{grid-template-columns:minmax(0,1fr)}
 .rds{grid-template-columns:minmax(0,1fr)}
 .cob{grid-template-columns:minmax(0,1fr);padding:24px}
 .gal{grid-template-columns:repeat(2,minmax(0,1fr))}
 .box,.dest .txt,.art .cta,.art .res{padding:24px}
 .agenda li{grid-template-columns:92px minmax(0,1fr)}
 .board{font-size:17px}
 .board td.t{font-size:16px}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}

/* notícias: cartões */
.ncards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.nc{display:flex;flex-direction:column;background:var(--a2);border:1px solid var(--line);text-decoration:none;transition:border-color .2s}
.nc:hover{border-color:var(--o)}.nc:hover h3{color:var(--o)}
.nc .im{position:relative;aspect-ratio:16/9;overflow:hidden;background:var(--a)}
.nc .im img{width:100%;height:100%;object-fit:cover;transition:transform .3s}
.nc:hover .im img{transform:scale(1.03)}
.nc .ct{position:absolute;left:0;bottom:0;padding:5px 10px;background:var(--k);font-family:var(--bc);font-weight:600;font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:var(--o)}
.nc .bd{padding:18px 20px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.nc h3,.nc h2{font-size:24px;line-height:1.08;transition:color .2s;text-transform:none}
.nc p{font-size:15px;color:var(--mut);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.nc .meta{margin-top:auto;padding-top:6px}
.nc.big{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)}
.nc.big .im{aspect-ratio:auto;min-height:100%}
.nc.big .bd{padding:32px;justify-content:center;gap:14px}
.nc.big h3,.nc.big h2{font-size:clamp(30px,3.6vw,46px)}
.nc.big p{font-size:17px;-webkit-line-clamp:4}
.nmais{display:flex;justify-content:center;margin-top:32px}
.filt{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 28px;padding:0;list-style:none}
.filt button{font:inherit;font-family:var(--bc);font-weight:600;font-size:17px;letter-spacing:.04em;text-transform:uppercase;min-height:44px;padding:0 16px;background:var(--a2);color:var(--w);border:1px solid var(--line);border-radius:999px;cursor:pointer}
.filt button[aria-pressed=true]{background:var(--o);color:var(--k);border-color:var(--o)}
.filt button:hover{border-color:var(--o)}
.nc[hidden]{display:none}
.capa.gen img{aspect-ratio:16/9;width:100%;height:auto}
/* quem faz */
.quem .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:48px;align-items:center}
.quem .fts{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:12px}
.quem .fts img{width:100%;height:100%;object-fit:cover;aspect-ratio:3/4}
.quem .fts figure{margin:0}
.quem .fts figcaption{font-size:13px;color:var(--mut);margin-top:8px;grid-column:1/-1}
.quem h2{margin:8px 0 16px}
.quem ul{margin:20px 0 28px;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px}
.quem li{padding-left:18px;position:relative}.quem li::before{content:'';position:absolute;left:0;top:.7em;width:8px;height:3px;background:var(--bola)}
@media(max-width:900px){.ncards{grid-template-columns:repeat(2,minmax(0,1fr))}.nc.big{grid-template-columns:minmax(0,1fr)}.nc.big .im{aspect-ratio:16/9}.quem .wrap{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.ncards{grid-template-columns:minmax(0,1fr)}.nc.big .bd{padding:22px}}
@media(prefers-reduced-motion:reduce){.nc .im img{transition:none}.nc:hover .im img{transform:none}}
"""

PLAY = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2l10 6-10 6z" fill="#0E0E0E"/></svg>'

NAV = [('', 'Início'), ('noticias/', 'Notícias'), ('#videos', 'Vídeos'), ('#coberturas', 'Coberturas'),
       ('#direto', 'Em direto'), ('#liga-betclic', 'Porto e Póvoa'), ('#agenda', 'Agenda e resultados'), ('#numeros', 'Números'), ('atletas/', 'Atletas'),
       ('equipas/', 'Equipas'), ('#clubes', 'Clubes'), ('#servicos', 'Serviços'), ('#contacto', 'Contacto')]


def nav(home, atual='Início'):
    links = ''.join(f'<a href="{home}{h}"{" aria-current=\"page\"" if t == atual else ""}>{t}</a>' for h, t in NAV)
    ic = svg(escudo('nav'), '60 50 480 570', 36, 43, 'Norte Basket')
    return (f'<header class="nav"><div class="wrap"><a class="brand" href="{home}">{ic}<b>NORTE <span>BASKET</span></b></a>'
            f'<nav class="links" aria-label="Secções">{links}</nav></div></header>')


def head(titulo, desc, url, extra='', img=None):
    return f"""<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img or BASE + 'img/og.png'}">
<meta property="og:locale" content="pt_PT"><meta property="og:site_name" content="Norte Basket"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<meta name="theme-color" content="#081629">
<link rel="icon" href="/nortebasket/img/nb-icone.svg" type="image/svg+xml">
{FONTS}
<style>{CSS}</style>
{extra}</head>
<body>
"""


CONTACTO_NB = '''<section class="nbct" id="contacto-nb" aria-labelledby="nbct-t"><div class="wrap"><img src="/img/equipa/freire-neto-quadrado.jpg" alt="Freire Neto" width="96" height="96" loading="lazy">
<div><h2 id="nbct-t">Quer uma cobertura assim para o seu clube ou atleta?</h2>
<p>Fale diretamente com <b>Freire Neto</b>, da Usina Vídeos: fotografia de jogo, lances em vídeo, highlights de atleta, diretos e redes sociais do clube.</p>
<p class="nbl"><a class="wa" href="https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20vi%20o%20Norte%20Basket%20e%20quero%20saber%20mais%20sobre%20a%20cobertura%20do%20meu%20clube.">WhatsApp +351 912 988 971</a><a href="mailto:freireneto@me.com?subject=Cobertura%20Norte%20Basket">freireneto@me.com</a><a href="tel:+351912988971">Ligar</a></p>
<p class="mut">Resposta no próprio dia · sem compromisso · preços + IVA</p></div></div></section>
<nav class="nbbar" aria-label="Contactos"><a class="wa" href="https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20vi%20o%20Norte%20Basket%20e%20quero%20saber%20mais%20sobre%20a%20cobertura%20do%20meu%20clube." aria-label="Fale comigo: WhatsApp Freire Neto"><img src="/img/equipa/freire-neto-quadrado.jpg" alt="" width="30" height="30">WhatsApp</a><a href="mailto:freireneto@me.com?subject=Cobertura%20Norte%20Basket">E-mail</a></nav>
<style id="nbctcss">.nbct{padding:40px 0;border-top:1px solid rgba(255,255,255,.12)}.nbct .wrap{display:flex;gap:20px;align-items:flex-start}.nbct img{width:96px;height:96px;border-radius:50%;object-fit:cover;border:3px solid #E8772E;flex:none}.nbct h2{margin:0 0 8px}.nbct p{margin:0 0 10px}.nbl{display:flex;flex-wrap:wrap;gap:10px}.nbl a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid currentColor;text-decoration:none;font-weight:700}.nbl a.wa{background:#1E9E4A;border-color:#1E9E4A;color:#fff}
.nbbar{position:fixed;left:0;right:0;bottom:0;z-index:40;display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(11,31,58,.97);border-top:2px solid #E8772E}
.nbbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;border-radius:999px;background:#fff;color:#0B1F3A;text-decoration:none;font-weight:700;font-size:15px}.nbbar a.wa{background:#1E9E4A;color:#fff}.nbbar img{width:30px;height:30px;border-radius:50%;object-fit:cover;border:2px solid #fff}
body{padding-bottom:80px}@media(min-width:900px){.nbbar{left:auto;right:18px;bottom:18px;grid-template-columns:auto auto;border:2px solid #E8772E;border-radius:22px}.nbbar a{padding:0 18px}body{padding-bottom:0}}
@media(max-width:600px){.nbct .wrap{flex-direction:column}}@media print{.nbbar{display:none}}</style>
'''


def footer():
    links = ' · '.join(f'<a href="{e(u)}">{e(n)}</a>' for u, _, n, _, _ in SITES)
    return (CONTACTO_NB + '<footer><div class="wrap"><span>© 2026 Norte Basket · Cobertura completa do basquetebol do Norte</span>'
            '<span>Produção: <a href="https://usinavideos.pt/">Usina Vídeos</a></span></div>'
            f'<div class="wrap fnet"><span>Da mesma casa: {links}</span></div></footer>\n' + LBJS + '\n</body>\n</html>\n')


def board(r):
    linhas = []
    for a, pa, b, pb in r['jogos']:
        va, vb = pa > pb, pb > pa
        linhas.append(f'<tr><td class="t{" v" if va else ""}">{e(a)}</td><td class="n{" v" if va else ""}">{pa}</td>'
                      f'<td class="x" aria-hidden="true">–</td><td class="n{" v" if vb else ""}">{pb}</td>'
                      f'<td class="t{" v" if vb else ""}" style="text-align:right;padding:10px 0 10px 12px">{e(b)}</td></tr>')
    f, fu = r['fonte']
    return (f'<div><table class="board"><caption><b>{e(r["titulo"])}</b><span>{e(r["quando"])} · equipas da casa à esquerda</span></caption>'
            f'<tbody>{"".join(linhas)}</tbody></table><p class="src">Fonte: <a href="{fu}">{e(f)}</a></p></div>')


def classif(serie, eq):
    rows = ''.join(f'<tr><td class="p">{i}</td><td class="e">{e(t)}</td><td>{j}</td><td>{v}</td><td>{d}</td>'
                   f'<td class="hide">{pm}</td><td class="hide">{ps}</td><td class="hide">{pm - ps:+d}</td><td class="pts">{pt}</td></tr>'
                   for i, (t, j, v, d, pm, ps, pt) in enumerate(eq, 1))
    return (f'<div class="scroll"><table class="cls"><caption>CN1 Masculina · {serie}</caption>'
            '<thead><tr><th>#</th><th>Equipa</th><th>J</th><th>V</th><th>D</th><th class="hide">PM</th><th class="hide">PS</th>'
            f'<th class="hide">Dif.</th><th>Pts</th></tr></thead><tbody>{rows}</tbody></table></div>')


def marcadores():
    rows = ''.join(f'<tr><td class="p">{i}</td><td class="e">{e(n)}<span class="meta" style="display:block;font-family:var(--bt)">{e(t)}</span></td>'
                   f'<td>{j}</td><td class="pts">{p}</td><td>{p / j:.1f}'.replace('.', ',') + f'</td><td class="hide">{rt}</td><td class="hide">{a}</td></tr>'
                   for i, (n, t, j, p, rt, a) in enumerate(MARC, 1))
    return ('<div class="scroll"><table class="cls"><caption>Melhores marcadores do Norte e Aveiro</caption>'
            '<thead><tr><th>#</th><th>Atleta</th><th>J</th><th>Pts</th><th>Média</th><th class="hide">Ress.</th><th class="hide">Assist.</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


IG_SVG = ('<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
          '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>')
YT_SVG = ('<svg width="28" height="28" viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>'
          '<path d="M10 9v6l5-3z" fill="currentColor"/></svg>')
REDES = [(IG_SVG, 'Instagram', '@nortebasket', 'Resultados, agenda e lances', 'https://www.instagram.com/nortebasket/'),
         (YT_SVG, 'YouTube', 'Dicas do Freire', 'Jogos e highlights completos', 'https://www.youtube.com/@DicasdoFreire?sub_confirmation=1')]


def redes():
    it = ''.join(f'<a class="rd" href="{u}">{ic}<span><b>{n}</b><span class="meta">{h} · {d}</span></span></a>' for ic, n, h, d, u in REDES)
    return (f'<section id="redes"><div class="wrap"><div class="head"><h2>Siga o Norte Basket</h2>'
            f'<p class="mut">Resultados ao domingo à noite e a agenda do fim de semana à quinta-feira.</p></div><div class="rds">{it}</div></div></section>')


def contacto_band():
    return f"""<section class="contacto" id="contacto"><div class="wrap">
<div><h2>O seu clube quer uma cobertura assim?</h2>
<p>Jogos, atletas e diretos do Minho a Aveiro. Fala diretamente com o Freire Neto.</p></div>
<div><a class="btn k" href="{wa('a cobertura do meu clube')}">{WA_SVG}Falar por WhatsApp</a>
<p class="apoio">+351 912 988 971 · <a class="mail" href="mailto:{EMAIL}">{EMAIL}</a> · sem compromisso</p></div>
</div></section>"""


# ---------------------------------------------------------------- páginas
YTJS = "<script>document.querySelectorAll('a.yt').forEach(function(a){a.addEventListener('click',function(ev){var th=a.querySelector('.th');if(!th||th.querySelector('iframe'))return;ev.preventDefault();var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+a.dataset.id+'?autoplay=1&rel=0';i.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';i.allowFullscreen=true;i.title=a.getAttribute('aria-label');th.innerHTML='';th.appendChild(i)})})</script>\n"


ORG = {"@type": "NewsMediaOrganization", "@id": BASE + "#org", "name": "Norte Basket", "url": BASE,
       "logo": BASE + "img/nb-icone.svg", "slogan": "Cobertura completa do basquetebol do Norte",
       "sameAs": ["https://www.instagram.com/nortebasket/"], "parentOrganization": {"@type": "Organization", "name": "Usina Vídeos", "url": "https://usinavideos.pt/"},
       "areaServed": "Norte de Portugal", "email": EMAIL, "telephone": "+351912988971"}

MESES = {'nov.': 11, 'dez.': 12, 'jan.': 1, 'fev.': 2, 'mar.': 3, 'abr.': 4, 'mai.': 5}


def iso(dia, hora):
    d, m = dia.split()[1], dia.split()[2]
    ano = 2026 if MESES[m] >= 9 else 2027
    return f'{ano}-{MESES[m]:02d}-{int(d):02d}T{hora}:00+00:00'


def ld_home():
    ev = [{"@type": "SportsEvent", "name": f"{a} × {b} · CN1 Masculina", "sport": "Basketball", "startDate": iso(d, h),
           "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
           "location": {"@type": "Place", "name": pv, "address": {"@type": "PostalAddress", "addressLocality": lc, "addressCountry": "PT"}},
           "homeTeam": {"@type": "SportsTeam", "name": a}, "awayTeam": {"@type": "SportsTeam", "name": b},
           "organizer": {"@type": "SportsOrganization", "name": "Federação Portuguesa de Basquetebol", "url": "https://www.fpb.pt"}}
          for d, h, a, b, sr, pv, lc in PROX_CN1]
    ev += [{"@type": "SportsEvent", "name": f"{a} × {b} · {c}", "sport": "Basketball", "startDate": iso(d, h),
            "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
            "location": {"@type": "Place", "name": l.split(',')[0], "address": {"@type": "PostalAddress", "addressLocality": l.split(', ')[-1] if ', ' in l else 'Vila do Conde', "addressCountry": "PT"}},
            "homeTeam": {"@type": "SportsTeam", "name": a}, "awayTeam": {"@type": "SportsTeam", "name": b}}
           for d, h, a, b, c, l in AGENDA]
    g = [ORG, {"@type": "WebSite", "name": "Norte Basket", "url": BASE, "inLanguage": "pt-PT", "publisher": {"@id": BASE + "#org"}}] + ev
    return f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)}</script>\n'


import nb_capas


def categoria(n):
    et = n['etiqueta'].lower()
    if 'formação' in et or 'minibasquete' in et:
        return 'Formação'
    if 'seleção' in et:
        return 'Seleção'
    if 'entrevista' in et:
        return 'Entrevistas'
    if 'solidári' in et:
        return 'Comunidade'
    if 'agenda' in et or 'antevisão' in et:
        return 'Agenda'
    if n.get('fotos') or n.get('box'):
        return 'Jogos'
    return 'Resultados'


CATS = ['Jogos', 'Resultados', 'Agenda', 'Formação', 'Entrevistas', 'Seleção', 'Comunidade']


def capa(n, evitar=None):
    """(imagem grande, miniatura, alt, gerada?) da notícia. evitar: fotos já usadas na mesma página."""
    if n.get('fotos'):
        fs = n['fotos']
        u, a = next(((u, a) for u, a in fs if evitar is None or u not in evitar), fs[0])
        if evitar is not None:
            evitar.add(u)
        return u + '.jpg', u + '-t.jpg', a, False
    if n.get('videos'):
        u, a = n['videos'][0]
        return u + '.jpg', u + '.jpg', a, False
    g = nb_capas.capa_gerada(n, OUT, sys.modules[__name__], categoria(n))
    return g + '.jpg', g + '.jpg', '', True


def ordenadas():
    return [NOTICIAS[0]] + sorted(NOTICIAS[1:], key=lambda m: m['data'], reverse=True)


def cartao(n, pre, big=False, hn='h3', usadas=None):
    big_im, th, alt, gen = capa(n, usadas)
    src = big_im if big else th
    return (f'<a class="nc{" big" if big else ""}" href="{pre}{n["slug"]}/" data-cat="{categoria(n)}">'
            f'<span class="im"><img src="{src}" alt="{"" if gen else e(alt)}" loading="{"eager" if big else "lazy"}" width="1200" height="675">'
            + (f'<span class="ct">{categoria(n)}</span>' if not gen else '') + '</span>'
            + f'<span class="bd"><span class="tag">{e(n["etiqueta"])}</span><{hn}>{e(n["titulo"])}</{hn}><p>{e(n["resumo"])}</p>'
            f'<span class="meta">Freire Neto · {e(n["data_txt"])}</span></span></a>')


def noticias_index():
    url = BASE + 'noticias/'
    lst = ordenadas()
    usadas = [c for c in CATS if any(categoria(n) == c for n in lst)]
    filt = '<ul class="filt" aria-label="Filtrar notícias"><li><button type="button" aria-pressed="true" data-f="">Todas</button></li>' + ''.join(
        f'<li><button type="button" aria-pressed="false" data-f="{c}">{c}</button></li>' for c in usadas) + '</ul>'
    us = set()
    cards = cartao(lst[0], '', big=True, hn='h2', usadas=us) + ''.join(cartao(n, '', usadas=us) for n in lst[1:])
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Notícias · Norte Basket", "url": url,
          "isPartOf": {"@id": BASE + "#org"}, "mainEntity": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "url": f'{url}{n["slug"]}/', "name": n['titulo']} for i, n in enumerate(lst)]}}
    js = ("<script>(function(){var bs=document.querySelectorAll('.filt button'),cs=document.querySelectorAll('.ncards .nc');"
          "function go(f){bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===f?'true':'false')});"
          "cs.forEach(function(c){c.hidden=!!f&&c.dataset.cat!==f})}"
          "bs.forEach(function(b){b.addEventListener('click',function(){go(b.dataset.f);history.replaceState(null,'',b.dataset.f?'#'+encodeURIComponent(b.dataset.f):location.pathname)})});"
          "var h=decodeURIComponent(location.hash.slice(1));if(h)go(h)})()</script>")
    body = f"""{nav('../', 'Notícias')}
<main>
<section class="hero" style="padding-bottom:40px"><div class="wrap" style="display:block">
<span class="tag">Norte Basket</span>
<h1 style="font-size:clamp(44px,6vw,80px);margin-top:8px">Notícias</h1>
<p class="lead" style="margin-top:16px">Resultados, antevisões, crónicas com fotografia e entrevistas do basquetebol do Norte. Factos da FPB, dos clubes e da nossa cobertura no pavilhão.</p>
</div></section>
<section style="padding-top:0;border-top:0"><div class="wrap">
{filt}
<div class="ncards">{cards}</div>
</div></section>
{contacto_band()}
</main>
{js}
"""
    return head('Notícias · Norte Basket', 'Todas as notícias do Norte Basket: resultados, antevisões, crónicas com fotos e entrevistas do basquetebol do Norte de Portugal.', url,
                f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>') + body + rede() + footer()


def quem_faz():
    return f"""<section class="quem" id="quem-faz"><div class="wrap">
<div class="fts">
<figure><img src="/img/equipa/freire-neto-lancamento-retrato.jpg" alt="Freire Neto a lançar ao cesto num pavilhão" width="900" height="900" loading="lazy"></figure>
<figure><img src="/img/equipa/freire-neto-lancamento.jpg" alt="Freire Neto em lançamento, de corpo inteiro, no pavilhão" width="700" height="2174" loading="lazy"></figure>
</div>
<div>
<span class="tag">Quem faz o Norte Basket</span>
<h2>Freire Neto</h2>
<p class="lead">Jornalista desportivo desde 1997. Fundou a Usina Vídeos em 2002 e, desde 2025, cobre o basquetebol português com highlights, fotografia e entrevistas.</p>
<ul>
<li>Fez programas de desporto na rádio e na televisão no Nordeste do Brasil e foi diretor de conteúdo e transmissões em direto do Canal 10 da TCM Mossoró.</li>
<li>No Norte Basket escreve, fotografa e filma os jogos. A edição de vídeo é com a Sandra Freire, da Usina Vídeos.</li>
<li>Jornalista com carteira internacional (FIJ/FNPJ) desde 1997.</li>
</ul>
<div><a class="btn p" href="{wa('falar sobre o Norte Basket')}">{WA_SVG}Falar com o Freire</a><p class="apoio">WhatsApp +351 912 988 971 · <a class="lk" href="mailto:{EMAIL}">{EMAIL}</a></p></div>
</div>
</div></section>"""


def home():
    n = NOTICIAS[0]
    vids = ''.join(
        f'<a class="vid yt" data-id="{v}" href="https://www.youtube.com/watch?v={v}" aria-label="Ver vídeo: {e(t)}"><span class="th">'
        f'<img src="https://i.ytimg.com/vi/{v}/hqdefault.jpg" alt="" loading="lazy" width="480" height="270" onerror="this.remove()">'
        f'<span class="pl">{PLAY}</span></span><span><b>{e(t)}</b><span>{e(m)}</span></span></a>'
        for v, t, m in VIDEOS)
    agenda = ''.join(
        f'<li><span class="d">{e(d)}<span>{e(h)}</span></span><span><span class="j">{e(a)} × {e(b)}</span>'
        f'<span class="meta" style="display:block">{e(c)} · {e(l)}</span></span></li>' for d, h, a, b, c, l in AGENDA)
    prox = ''.join(
        f'<li><span class="d">{e(d)}<span>{e(h)}</span></span><span><span class="j">{e(a)} × {e(b)}</span>'
        f'<span class="meta" style="display:block">{e(sr)} · {e(pv)}, {e(lc)}</span></span></li>' for d, h, a, b, sr, pv, lc in PROX_CN1)
    fimsemana = ''.join(board(r) for r in FIMSEMANA)
    _ord = ordenadas()
    _us = set()
    cards_home = cartao(_ord[0], 'noticias/', big=True, usadas=_us) + ''.join(cartao(m, 'noticias/', usadas=_us) for m in _ord[1:7])
    cobs = ''.join(
        f'<article class="cob"><div><span class="live">Final</span><h3>{e(c["titulo"])}</h3><p class="meta">{e(c["quando"])}</p>'
        f'<p class="mut" style="margin-top:12px">{e(c["texto"])}</p><p style="margin-top:16px"><a class="lk" href="{c["link"]}">Cobertura do CDJRegio na Usina Vídeos</a> · <a class="lk" href="{c["story"]}">Web Story do jogo</a>{(' · <a class="lk" href="' + c['galeria'] + '">Galeria completa</a>') if c.get('galeria') else ''}</p></div>'
        '<div class="gal" data-lb-group>' + ''.join(f'<a href="{u}.jpg" data-lb data-cap="{e(a)}"><img src="{u}-t.jpg" alt="{e(a)}" width="600" height="800"></a>' for u, a in c['fotos']) + '</div></article>'
        for c in COBS)
    dests = ''.join(f'<div class="dn"><b>{e(n)}</b><h3>{e(t)}</h3><p>{e(x)}</p></div>' for n, t, x in DEST)
    clubes = sorted({t for _, eq in CLASS for t, *_ in eq if t not in ('AJCOD', 'Olivais FC')} | {'CD José Régio', 'GDB Leça'})
    chips = ''.join(f'<li>{e(c)}</li>' for c in clubes)
    serv = ''.join(f'<div><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in SERVICOS)
    body = f"""{nav('./')}
<main>
<section class="hero"><div class="wrap">
<div>
<h1>Cobertura completa do basquetebol <span>do Norte</span></h1>
<p class="lead">Resultados com fonte oficial, highlights e jogos em direto, da CN1 às ligas regionais e à formação. Do Minho a Aveiro, com padrão de televisão.</p>
<div class="acts"><a class="btn p" href="#agenda">Ver resultados da jornada</a><a class="btn s" href="#servicos">Serviços para clubes</a></div>
<p class="prova"><span><b>Freire Neto</b> · jornalismo desportivo desde 1997</span><span><b>Usina Vídeos</b> · highlights de basquetebol desde 2025</span></p>
</div>
<figure class="foto"><img src="img/fotos/regio-ncr-1000.jpg" srcset="img/fotos/regio-ncr-640.jpg 640w, img/fotos/regio-ncr-1000.jpg 1000w" sizes="(max-width: 900px) 100vw, 480px" width="1000" height="1250" alt="Lançamento em suspensão de um atleta do CD José Régio, de preto, contra o NCR Valongo, de vermelho, no Pavilhão de Desportos de Vila do Conde" fetchpriority="high">
<figcaption>CD José Régio × NCR Valongo · Nacional 2.ª Divisão · Foto: Freire Neto / Usina Vídeos</figcaption></figure>
</div></section>

<section id="noticias"><div class="wrap">
<div class="head"><h2>Notícias</h2><a class="lk" href="noticias/">Todas as notícias</a></div>
<div class="ncards">{cards_home}</div>
<div class="nmais"><a class="btn s" href="noticias/">Ver todas as notícias</a></div>
</div></section>

<section id="videos"><div class="wrap">
<div class="head"><h2>Vídeos e highlights</h2><p class="mut">Lances e resumos produzidos pela Usina Vídeos. Publicados no YouTube do Norte Basket e no canal <a class="lk" href="https://www.youtube.com/@DicasdoFreire">Dicas do Freire</a>.</p></div>
<div class="vids">{vids}</div>
</div></section>

<section id="coberturas"><div class="wrap">
<div class="head"><h2>Coberturas</h2></div>
{cobs}
<div class="duo">
<div class="box"><span class="tag">Cobertura da época 2026/2027</span><h3>CD José Régio · Vila do Conde</h3>
<p class="mut">Resultados, fotografias e lances em vídeo do basquetebol do José Régio, jogo a jogo.</p>
<a class="lk" href="https://usinavideos.pt/cdjregio/">Ver a cobertura do CDJRegio</a></div>
<div class="box" id="direto"><span class="tag">Ao minuto</span><h3>CDJ Régio × Monção BC</h3>
<p class="mut">Sábado, 9 de janeiro, às 21:00, em Vila do Conde. Fotos, vídeos e comentários durante o jogo.</p>
<a class="lk" href="coberturas/cdj-regio-moncao-9-janeiro-2027/">Seguir o jogo ao minuto</a>
<a class="lk" href="{wa('a cobertura ao minuto de um jogo do meu clube')}">Quero isto no meu clube</a></div>
</div>
</div></section>

{liga_betclic()}
<section id="agenda"><div class="wrap">
<div class="head"><h2>Agenda e resultados</h2><p class="mut">Liga Betclic, Proliga, CN1, 2.ª Divisão e 1.ª Divisão Feminina. Dados da FPB, atualizados a {ATUALIZADO}.</p></div>
<div class="grid2">
<div style="display:flex;flex-direction:column;gap:40px">{board(CN1_J10)}{board(N2)}</div>
<div><h3 style="text-transform:uppercase;margin-bottom:12px">Próximos jogos · CN1</h3><ul class="agenda">{prox}</ul>
<h3 style="text-transform:uppercase;margin:32px 0 12px">Próximos jogos · Liga Betclic, Proliga e outras</h3><ul class="agenda">{agenda}</ul>
<p class="src">Fonte: <a href="https://www.fpb.pt/competicoes/">calendários da FPB</a>, jogos em casa das equipas do Norte, do Minho ao Grande Porto, e de Aveiro na Liga Betclic</p></div>
</div>
<div class="grid2" style="margin-top:56px">{classif(*CLASS[0])}{classif(*CLASS[1])}</div>
<h3 style="text-transform:uppercase;margin:56px 0 4px">Outros resultados do fim de semana</h3>
<p class="mut" style="margin-bottom:24px">Equipas do Norte e de Aveiro nas outras competições nacionais. De 18 a 23 de dezembro.</p>
<div class="grid2">{fimsemana}</div>
<p class="src">Fonte: <a href="https://www.fpb.pt/classificacao/11442">classificação FPB</a> · 1.ª fase, após 10 jornadas</p>
</div></section>

<section id="numeros"><div class="wrap">
<div class="head"><h2>Destaques e números</h2><p class="mut">Estatísticas oficiais da FPB após 10 jornadas da CN1 Masculina.</p></div>
<div class="dests">{dests}</div>
<div class="grid2" style="margin-top:48px">{marcadores()}
<div><h3 style="text-transform:uppercase;margin-bottom:12px">Como ler</h3>
<p class="mut">Pontos e ressaltos são totais da época na CN1 Masculina; a média é por jogo. A valorização é o índice MVP da FPB, que soma o que o jogador faz de positivo e desconta lançamentos falhados, perdas de bola e faltas.</p>
<p class="src" style="margin-top:16px">Fonte: <a href="https://www.fpb.pt/estatistica/11442">estatísticas FPB</a></p></div>
</div>
</div></section>

<section id="atletas"><div class="wrap">
<div class="duo">
<div class="box"><span class="tag">Atletas</span><h3>Perfis em vídeo</h3>
<p class="mut">{' · '.join(f'<a class="lk" href="atletas/{a["slug"]}/">{e(a["nome"])} #{a["num"]} ({e(a["clube"])})</a>' for a in ATLETAS)}</p>
<p class="mut">Atletas da formação só aparecem com autorização do clube e dos encarregados de educação.</p>
<a class="lk" href="atletas/">Ver todos os perfis</a> · <a class="lk" href="{wa('o highlight reel / perfil de atleta')}">Pedir o meu perfil</a></div>
<div class="box" id="clubes"><span class="tag">Clubes</span><h3>Clubes nesta edição</h3>
<ul class="chips">{chips}</ul></div>
</div>
</div></section>

{quem_faz()}
<section id="servicos"><div class="wrap serv">
<div class="side"><h2>Serviços para clubes e atletas</h2>
<p class="mut">O mesmo trabalho que vê no Norte Basket, feito para o seu clube, a sua equipa ou a sua carreira. Orçamento por trabalho, com preços + IVA.</p>
<div><a class="btn p" href="{wa('um orçamento de serviços')}">{WA_SVG}Pedir orçamento por WhatsApp</a><p class="apoio">Fala diretamente com o Freire · sem compromisso</p></div></div>
<dl>{serv}</dl>
</div></section>
{redes()}
{contacto_band()}
</main>
""" + YTJS
    desc = 'Notícias, resultados, highlights e jogos em direto do basquetebol do Norte de Portugal, do Minho a Aveiro.'
    return head('Norte Basket · Cobertura completa do basquetebol do Norte', desc, BASE, ld_home()) + body + rede() + footer()


def noticia(n):
    url = f'{BASE}noticias/{n["slug"]}/'
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": n['titulo'],
          "datePublished": n['data'], "dateModified": n['data'], "inLanguage": "pt-PT",
          "author": {"@type": "Person", "name": "Freire Neto"}, "image": ([("https://usinavideos.pt" + u + ".jpg") for u, _ in n['fotos'][:3]] if n.get('fotos') else ["https://usinavideos.pt" + capa(n)[0]]),
          "publisher": {"@type": "NewsMediaOrganization", "name": "Norte Basket", "url": BASE, "logo": {"@type": "ImageObject", "url": BASE + "img/og.png"}}, "mainEntityOfPage": url,
          "description": n['resumo']}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Norte Basket", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Notícias", "item": BASE + "noticias/"},
        {"@type": "ListItem", "position": 3, "name": n['titulo'], "item": url}]}
    extra = (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>\n'
             f'<meta property="article:published_time" content="{n["data"]}">\n')
    caps = dict(galeria_completa())

    def par(p):
        if isinstance(p, str):
            return f'<p>{e(p)}</p>'
        txt, k = p
        u = k if str(k).startswith('/') else f'/cdjregio/img/taca-naval-{k}'; a = caps.get(u, '') or dict(n.get('fotos') or []).get(u, '')
        return (f'<p>{e(txt)}</p><figure class="inl" data-lb-group><a href="{u}.jpg" data-lb data-cap="{e(a)}">'
                f'<img src="{u}.jpg" alt="{e(a)}" loading="lazy" width="1800" height="1200"></a>'
                f'<figcaption>{e(a)} · Foto: {n.get("credito", "Freire Neto / Usina Vídeos")}</figcaption></figure>')
    corpo = ''.join(f'<h2>{e(t)}</h2>' + ''.join(par(p) for p in ps) for t, ps in n['corpo'])
    body = f"""{nav('../../', 'Notícias')}
<main>
<article class="art"><div class="wrap">
<a class="back" href="../">Notícias</a><br>
<span class="tag">{e(n['etiqueta'])}</span>
<h1>{e(n['titulo'])}</h1>
<p class="by"><span>Por <b>Freire Neto</b></span><time datetime="{n['data']}">{e(n['data_txt'])}</time></p>
{(f'<figure class="capa"><img src="{n["fotos"][0][0]}.jpg" alt="{e(n["fotos"][0][1])}" width="1800" height="1013"><figcaption>{e(n["fotos"][0][1])} · Foto: {n.get("credito", "Freire Neto / Usina Vídeos")}</figcaption></figure>') if n.get('fotos') else ('' if n.get('videos') else f'<figure class="capa gen"><img src="{capa(n)[0]}" alt="" width="1200" height="675"></figure>')}
<p class="lead">{e(n['lead'])}</p>
{corpo}
{('<div class="res">' + board(n['resultados']) + '</div>') if n.get('resultados') else ''}
{('<h2>Os vídeos</h2>' + ''.join(f'<figure style="margin:0 0 24px"><video controls playsinline preload="none" poster="{u}.jpg" width="1280" height="720" style="width:100%;height:auto;border-radius:8px;background:#000"><source src="{u}.mp4" type="video/mp4"></video><figcaption>{e(t)}</figcaption></figure>' for u, t in n['videos'])) if n.get('videos') else ''}
{n.get('ficha','')}
{(f'<h2>O jogo em vídeo</h2><video class="reel" controls playsinline preload="none" poster="{n["reel"]}.jpg" width="720" height="1280"><source src="{n["reel"]}.mp4" type="video/mp4"></video>') if n.get('reel') else ''}
{('<h2>Os lances</h2><div class="lances">' + ''.join(f'<figure><video controls playsinline preload="none" poster="{u}.jpg" width="720" height="1280"><source src="{u}.mp4" type="video/mp4"></video><figcaption>{e(t)} · Vídeo: Usina Vídeos</figcaption></figure>' for u, t in n['lances']) + '</div>') if n.get('lances') else ''}
{('<h2>Estatísticas do jogo</h2>' + boxscore(n['box'])) if n.get('box') else ''}
{('<h2>Galeria do jogo</h2>' + galeria_html(n['fotos']) + (f'<p class="src">Fotos: Freire Neto / Usina Vídeos · <a class="lk" href="../../galerias/{n["galeria"]}/">Ver as {len(galeria_completa())} fotos do jogo</a></p>' if n.get('galeria') else '<p class="src">Fotos: © Freire Neto / Usina Vídeos</p>')) if len(n.get('fotos') or []) > 1 else ''}
{('<h2>Nas redes</h2>' + ''.join(f'<blockquote class="instagram-media" data-instgrm-permalink="{u}" data-instgrm-version="14" style="max-width:540px;width:100%;margin:16px auto"><a href="{u}">Ver no Instagram: {e(t)}</a></blockquote>' for u, t in n['insta']) + '<script async src="https://www.instagram.com/embed.js"></script>') if n.get('insta') else ''}
<h2>O que vem a seguir</h2><p>{e(n['proximo'])}</p>
{partilha(n['titulo'], url)}
<div class="cta"><h2>O seu clube quer uma cobertura assim?</h2>
<p class="mut">Resultados, fotografias, lances em vídeo e diretos, feitos pela Usina Vídeos.</p>
<div><a class="btn p" href="{wa('a cobertura do meu clube')}">{WA_SVG}Falar por WhatsApp</a><p class="apoio">Fala diretamente com o Freire · sem compromisso</p></div>
<p class="mut" style="margin-top:12px">WhatsApp <a class="lk" href="{wa('a cobertura do meu clube')}">+351 912 988 971</a> · E-mail <a class="lk" href="mailto:freireneto@me.com?subject=Cobertura%20Norte%20Basket">freireneto@me.com</a></p></div>
{leia_tambem(n['slug'])}
</div></article>
</main>
"""
    return head(n['titulo'] + ' · Norte Basket', n['resumo'], url, extra, img='https://usinavideos.pt' + capa(n)[0]) + body + rede() + footer()


def galeria_completa():
    alts = {u: a for u, a in COBS[0]['fotos']}
    alts.update({u: a for u, a in GAL_TACA})
    extra = {10: 'Banco do Naval durante o jogo', 13: 'Transição do Naval no 2.º período', 15: 'Desconto de tempo do CD José Régio', 18: 'Equipa do CD José Régio junto ao banco', 22: 'Lance livre no 3.º período', 23: 'Lançamento do Naval no último período', 26: 'Desconto de tempo do CD José Régio no último período', 27: 'Placar final: CD José Régio 64, Naval 69', 28: 'Harrison Oriakhi, n.º 13 do Naval, lança sobre a defesa do CD José Régio na 1.ª parte'}
    out = []
    for i in range(1, 81):
        u = f'/cdjregio/img/taca-naval-{i}'
        out.append((u, alts.get(u) or extra.get(i, 'CD José Régio × Naval, Taça de Portugal')))
    return out


GALERIAS = [dict(slug='cdjregio-naval-taca-2026', titulo='CD José Régio 64–69 Naval · Taça de Portugal',
                 data='2026-11-29', data_txt='29 nov. 2026', local='Pavilhão de Desportos de Vila do Conde',
                 noticia='taca-cdjregio-naval', fotos=None),
             dict(slug='torneio-de-pequenino-2026', titulo='Torneio de Pequenino 2026 · CDJ Régio',
                 data='2026-12-21', data_txt='dez. 2026', local='Pavilhão de Mindelo',
                 noticia='torneio-de-pequenino-2026-cdj-regio', fotos=GAL_TP, credito='Laura Maia / CDJ Régio', voltar='Ler a notícia do torneio')]

SITES = [('https://usinavideos.pt/?utm_source=nortebasket&utm_medium=sites&utm_campaign=rede', '/img/logo/usina-simbolo-512.png', 'Usina Vídeos',
          'A produtora por trás do Norte Basket: vídeo, fotografia, drone, diretos e redes sociais.', 'Ver usinavideos.pt'),
         ('https://www.motoreseacao.com/?utm_source=nortebasket&utm_medium=sites&utm_campaign=rede', '/img/logo/motores-e-acao-quadrado.jpg', 'Motores e Ação',
          'Jornalismo automóvel desde 2002: lançamentos, testes e ofertas em Portugal e no Brasil.', 'Ler o Motores e Ação'),
         ('https://usinavideos.pt/cordiallevel/?utm_source=nortebasket&utm_medium=sites&utm_campaign=rede', '/cordiallevel/img/logo-cordial-level-claro.png', 'Cordial Level',
          'Imóveis premium no Grande Porto, com vídeo-reportagem e apresentação completa.', 'Ver os imóveis'),
         ('https://usinavideos.pt/cdjregio/?utm_source=nortebasket&utm_medium=sites&utm_campaign=rede', '/img/logo/cdjregio.png', 'CD José Régio',
          'A cobertura do basquetebol do José Régio, em Vila do Conde, jogo a jogo.', 'Ver a cobertura'),
         ('https://www.youtube.com/@DicasdoFreire?sub_confirmation=1', '/img/logo/usina-simbolo-512.png', 'Dicas do Freire',
          'O canal do Freire Neto no YouTube: bastidores, entrevistas e dicas de vídeo.', 'Subscrever no YouTube'),
         ('https://usinavideos.pt/blog/?utm_source=nortebasket&utm_medium=sites&utm_campaign=rede', '/img/logo/usina-simbolo-512.png', 'Blog da Usina',
          'Casos, bastidores e mercado: o que aprendemos a filmar para clientes.', 'Ler o blog')]


def rede():
    def tgt(u):
        return ' target="_blank" rel="noopener"' if u.startswith('https://www.') else ''
    cards = ''.join(f'<a class="site" href="{e(u)}"{tgt(u)}>'
                    f'<span class="sl{" dk" if "claro" in lg else ""}"><img src="{lg}" alt="" width="64" height="64" loading="lazy"></span>'
                    f'<span><b>{e(n)}</b><span class="mut">{e(d)}</span><em>{e(c)}</em></span></a>' for u, lg, n, d, c in SITES)
    return (f'<section class="rede" aria-labelledby="rede-t"><div class="wrap"><h2 id="rede-t">Da mesma casa</h2>'
            f'<p class="mut" style="margin-top:8px">O Norte Basket é feito pela Usina Vídeos. Conheça os outros projetos.</p>'
            f'<div class="sites">{cards}</div></div></section>')


def partilha(titulo, url):
    t = up.quote(f'{titulo} {url}'); u = up.quote(url)
    return (f'<div class="share" aria-label="Partilhar"><a class="btn s" href="https://wa.me/?text={t}">{WA_SVG}WhatsApp</a>'
            f'<a class="btn s" href="https://www.facebook.com/sharer/sharer.php?u={u}" target="_blank" rel="noopener">Facebook</a>'
            f'<a class="btn s" href="https://x.com/intent/post?text={t}" target="_blank" rel="noopener">X</a>'
            f'<button class="btn s cp" type="button" data-url="{url}">Copiar link</button></div>')


def galeria_html(fotos, cls='galx'):
    return (f'<div class="{cls}" data-lb-group>' + ''.join(
        f'<a href="{u}.jpg" data-lb data-cap="{e(a)}"><img src="{u}-t.jpg" alt="{e(a)}" width="800" height="450" loading="lazy"></a>'
        for u, a in fotos) + '</div>')


def leia_tambem(atual):
    outras = [n for n in ordenadas() if n['slug'] != atual][:3]
    if not outras:
        return ''
    return f'<section class="lt"><h2>Leia também</h2><div class="ncards" style="margin-top:16px">{"".join(cartao(n, "../") for n in outras)}</div><p style="margin-top:20px"><a class="lk" href="../">Todas as notícias</a></p></section>'


def cta_gal():
    return ('<div class="cta"><h2>Quer fotos assim do seu jogo?</h2>\n<p class="mut">A Usina Vídeos faz a cobertura completa: fotografia, reel, stories e crónica.</p>\n'
            f'<div><a class="btn p" href="{wa("a cobertura do meu clube")}">{WA_SVG}Falar por WhatsApp</a><p class="apoio">Fala diretamente com o Freire · sem compromisso</p></div></div>')

def galeria_pag(g):
    fotos = g['fotos']
    url = f'{BASE}galerias/{g["slug"]}/'
    ld = {"@context": "https://schema.org", "@type": "ImageGallery", "name": g['titulo'], "url": url, "datePublished": g['data'],
          "inLanguage": "pt-PT", "author": {"@type": "Person", "name": "Freire Neto"}, "publisher": ORG,
          "image": [{"@type": "ImageObject", "contentUrl": "https://usinavideos.pt" + u + ".jpg", "caption": a,
                     "creditText": g.get('credito', "Freire Neto / Usina Vídeos")} for u, a in fotos]}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    body = f"""{nav('../../', 'Coberturas')}
<main><article class="art"><div class="wrap">
<a class="back" href="../../noticias/{g['noticia']}/">{e(g.get('voltar', 'Ler a crónica do jogo'))}</a><br>
<span class="tag">Galeria · {len(fotos)} fotos</span>
<h1>{e(g['titulo'])}</h1>
<p class="by"><span>Fotos: <b>{e(g.get('credito', 'Freire Neto / Usina Vídeos'))}</b></span><time datetime="{g['data']}">{e(g['data_txt'])} · {e(g['local'])}</time></p>
<p class="lead">Toque numa foto para a ver em grande e passe para a seguinte com as setas ou com o dedo.</p>
{galeria_html(fotos, 'galx all')}
{partilha(g['titulo'], url)}
{'' if g.get('credito') else cta_gal()}
</div></article></main>
{rede()}"""
    return head(g['titulo'] + ' · Galeria · Norte Basket', f'{len(fotos)} fotos de {g["titulo"]}, no {g["local"]}. Fotos: {g.get("credito", "Freire Neto / Usina Vídeos")}.', url, extra,
                img="https://usinavideos.pt" + fotos[0][0] + ".jpg") + body + footer()


LBJS = """<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="Galeria"><button class="lb-x" type="button" aria-label="Fechar">×</button>
<button class="lb-p" type="button" aria-label="Foto anterior">‹</button><figure><img alt=""><figcaption></figcaption></figure>
<button class="lb-n" type="button" aria-label="Foto seguinte">›</button><span class="lb-c"></span></div>
<div class="prog" aria-hidden="true"></div>
<script>(function(){var lb=document.getElementById('lb');if(!lb)return;var im=lb.querySelector('img'),fc=lb.querySelector('figcaption'),ct=lb.querySelector('.lb-c'),items=[],i=0,last;
function show(k){i=(k+items.length)%items.length;var a=items[i];im.src=a.getAttribute('href');im.alt=a.dataset.cap||'';fc.textContent=(a.dataset.cap||'')+' · Foto: '+(a.dataset.cred||'Freire Neto / Usina Vídeos');ct.textContent=(i+1)+' / '+items.length;
var n=items[(i+1)%items.length];if(n){var p=new Image();p.src=n.getAttribute('href');}if(window.gtag)gtag('event','galeria_foto',{foto:a.getAttribute('href')});}
function open(g,k){items=[].slice.call(g.querySelectorAll('a[data-lb]'));last=document.activeElement;lb.hidden=false;document.body.style.overflow='hidden';show(k);lb.querySelector('.lb-x').focus();}
function close(){lb.hidden=true;document.body.style.overflow='';im.removeAttribute('src');if(last)last.focus();}
document.querySelectorAll('[data-lb-group]').forEach(function(g){g.querySelectorAll('a[data-lb]').forEach(function(a,k){a.addEventListener('click',function(ev){ev.preventDefault();open(g,k);});});});
lb.querySelector('.lb-x').onclick=close;lb.querySelector('.lb-p').onclick=function(){show(i-1)};lb.querySelector('.lb-n').onclick=function(){show(i+1)};
lb.addEventListener('click',function(ev){if(ev.target===lb)close();});
document.addEventListener('keydown',function(ev){if(lb.hidden)return;if(ev.key==='Escape')close();if(ev.key==='ArrowRight')show(i+1);if(ev.key==='ArrowLeft')show(i-1);});
var x0=null;lb.addEventListener('touchstart',function(ev){x0=ev.touches[0].clientX},{passive:true});lb.addEventListener('touchend',function(ev){if(x0===null)return;var dx=ev.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)show(dx<0?i+1:i-1);x0=null;});
document.querySelectorAll('.cp').forEach(function(b){b.addEventListener('click',function(){try{navigator.clipboard.writeText(b.dataset.url);b.textContent='Link copiado';}catch(e){}});});
var pr=document.querySelector('.prog'),art=document.querySelector('.art');if(pr&&art){window.addEventListener('scroll',function(){var r=art.getBoundingClientRect(),h=r.height-innerHeight;pr.style.transform='scaleX('+Math.max(0,Math.min(1,-r.top/(h>0?h:1)))+')';},{passive:true});}
})();</script>"""


CLS_2M_A = [('UAA Aroso / Empizinhos', 12, 12, 0, 24), ('BC Valença', 12, 10, 2, 22), ('NCR Valongo', 12, 9, 3, 21),
            ('Maia Basket B', 12, 8, 4, 20), ('CDJ Régio', 12, 8, 4, 20), ('CAAS Padaria Ribeiro', 12, 8, 4, 20),
            ('GDB Leça', 12, 7, 5, 19), ('Monção BC', 11, 7, 4, 18), ('Mirandela BC / O Cerdoura', 12, 5, 7, 17),
            ('CD Aves', 11, 4, 7, 15), ('Bolacesto / Fullscreen', 12, 2, 10, 14), ('ACR Vigorosa', 12, 2, 10, 14),
            ('SC Muya', 11, 0, 11, 11), ('BC Limiense', 11, 0, 11, 11)]
REGIO_JOGOS = [('Sáb., 9 jan. 2027 · 21:00', 'CDJ Régio × Monção BC', 'Pavilhão de Desportos de Vila do Conde'),
               ('Sáb., 16 jan. 2027 · 21:00', 'CDJ Régio × CAAS Padaria Ribeiro', 'Pavilhão de Desportos de Vila do Conde'),
               ('Dom., 24 jan. 2027 · 18:30', 'NCR Valongo × CDJ Régio', 'Pavilhão Municipal de Campo, Valongo'),
               ('Sáb., 30 jan. 2027 · 19:00', 'BC Valença × CDJ Régio', 'Pavilhão Municipal de Valença')]


def clube_regio():
    url = f'{BASE}clubes/cdj-regio/'
    nts = [n for n in sorted(NOTICIAS, key=lambda x: x['data'], reverse=True) if 'Régio' in n['titulo'] + n['resumo'] or 'regio' in n['slug']]
    cards = ''.join(f'<a class="rel" href="../../noticias/{n["slug"]}/"><span class="tag">{e(n["etiqueta"])}</span><b>{e(n["titulo"])}</b>'
                    f'<span class="mut">{e(n["data_txt"])}</span></a>' for n in nts)
    gals = ''.join(f'<a class="rel" href="../../galerias/{g["slug"]}/"><span class="tag">Galeria</span><b>{e(g["titulo"])}</b>'
                   f'<span class="mut">{e(g["data_txt"])} · {e(g["local"])}</span></a>' for g in GALERIAS)
    jogos = ''.join(f'<tr><td>{e(d)}</td><td><b>{e(j)}</b></td><td>{e(l)}</td></tr>' for d, j, l in REGIO_JOGOS)
    cls = ''.join(f'<tr{" style=\"font-weight:700\"" if t == "CDJ Régio" else ""}><td>{i}</td><td>{e(t)}</td><td>{j}</td><td>{v}</td><td>{d}</td><td><b>{p}</b></td></tr>'
                  for i, (t, j, v, d, p) in enumerate(CLS_2M_A, 1))
    ld = {"@context": "https://schema.org", "@type": "SportsTeam", "name": "CDJ Régio", "alternateName": "Clube Desportivo José Régio",
          "sport": "Basketball", "url": url, "location": {"@type": "Place", "name": "Pavilhão de Desportos de Vila do Conde"},
          "memberOf": {"@type": "SportsOrganization", "name": "Federação Portuguesa de Basquetebol"}}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    body = f"""{nav('../../', 'Clubes')}
<main><article class="art"><div class="wrap">
<a class="back" href="../../">Norte Basket</a><br>
<span class="tag">Clube · Vila do Conde</span>
<h1>CDJ Régio: notícias, jogos, classificação e galerias</h1>
<p class="lead">Tudo o que o Norte Basket publica sobre o Clube Desportivo José Régio, de Vila do Conde: a equipa sénior na 2.ª Divisão Masculina, a formação e os torneios do clube.</p>
<figure class="capa"><img src="{GAL_TP[0][0]}.jpg" alt="{e(GAL_TP[0][1])}" width="1600" height="1066"><figcaption>{e(GAL_TP[0][1])} · Foto: Laura Maia / CDJ Régio</figcaption></figure>
<h2>Próximos jogos</h2>
<div style="overflow-x:auto"><table class="box"><thead><tr><th>Data</th><th>Jogo</th><th>Local</th></tr></thead><tbody>{jogos}</tbody></table></div>
<p class="src">2.ª Divisão Masculina · Série A. Fonte: calendário da FPB, a 1 jan. 2027.</p>
<h2>Classificação · 2.ª Divisão Masculina, Série A</h2>
<div style="overflow-x:auto"><table class="box"><thead><tr><th>#</th><th>Equipa</th><th>J</th><th>V</th><th>D</th><th>Pts</th></tr></thead><tbody>{cls}</tbody></table></div>
<p class="src">Classificação FPB a 28 dez. 2026. Vitória vale 2 pontos e derrota 1.</p>
<h2>Notícias do CDJ Régio</h2>
<div class="rels">{cards}</div>
<h2>Galerias</h2>
<div class="rels">{gals}</div>
<h2>Cobertura jogo a jogo</h2>
<p>A Usina Vídeos acompanha o CDJ Régio em casa, com fotografia, vídeo e resumos. <a class="lk" href="/cdjregio/">Ver a cobertura do CDJ Régio em usinavideos.pt/cdjregio</a>.</p>
{partilha('CDJ Régio no Norte Basket', url)}
<div class="cta"><h2>O seu clube quer uma página assim?</h2>
<p class="mut">Notícias, galerias, resultados e vídeo de cada jogo, feitos pela Usina Vídeos.</p>
<div><a class="btn p" href="{wa('uma página do meu clube no Norte Basket')}">{WA_SVG}Falar por WhatsApp</a><p class="apoio">Fala diretamente com o Freire · sem compromisso</p></div></div>
</div></article></main>
{rede()}"""
    return head('CDJ Régio · Notícias, jogos e galerias · Norte Basket', 'Notícias, próximos jogos, classificação e galerias do CDJ Régio, de Vila do Conde, no Norte Basket.', url, extra,
                img="https://usinavideos.pt" + GAL_TP[0][0] + ".jpg") + body + footer()


def equipas_pag():
    from nb_equipas_data import comps, NORTE
    cs = comps()
    def tab(c):
        rows = ''.join(f'<tr{" class=\"hl\"" if t in NORTE else ""}><td class="p">{i}</td><td class="e">{e(t)}'
                       f'{(" <span class=\"loc\">" + e(NORTE[t]) + "</span>") if t in NORTE else ""}</td><td>{j}</td><td>{v}</td><td>{d}</td><td class="pts">{p}</td></tr>'
                       for i, (t, j, v, d, p) in enumerate(c['eq'], 1))
        n = sum(1 for x in c['eq'] if x[0] in NORTE)
        return (f'<div class="scroll" style="margin-top:20px"><table class="cls"><caption>{e(c["nome"])} · {e(c["serie"])} · {n} do Norte</caption>'
                '<thead><tr><th>#</th><th>Equipa</th><th>J</th><th>V</th><th>D</th><th>Pts</th></tr></thead>'
                f'<tbody>{rows}</tbody></table></div>'
                f'<p class="src">Fonte: <a href="https://www.fpb.pt/classificacao/{c["id"]}/">classificação FPB</a></p>')
    def resumo(g):
        lis = ''
        vistos = []
        for c in cs:
            if c['genero'] != g or c['nome'] in vistos:
                continue
            vistos.append(c['nome'])
            eqs = [t for cc in cs if cc['nome'] == c['nome'] for (t, *_ ) in cc['eq'] if t in NORTE]
            lis += f'<li><b>{e(c["nome"])}</b> · {len(eqs)} equipas: {e(", ".join(eqs))}</li>'
        return f'<ul class="resumo">{lis}</ul>'
    blocos = ''
    for g, titulo in (('M', 'Masculino'), ('F', 'Feminino')):
        blocos += f'<h2 id="{"masculino" if g == "M" else "feminino"}">{titulo}</h2>' + resumo(g) + ''.join(tab(c) for c in cs if c['genero'] == g)
    url = BASE + 'equipas/'
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Equipas do Norte nos campeonatos seniores", "url": url,
          "inLanguage": "pt-PT", "publisher": ORG, "dateModified": "2026-12-21"}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    body = f"""{nav('../', 'Equipas')}
<main><article class="art"><div class="wrap">
<span class="tag">Seniores · época 2026/27</span>
<h1>As equipas do Norte nos campeonatos nacionais</h1>
<p class="by"><span>Por <b>Freire Neto</b></span><time datetime="2026-12-28">Atualizado a 28 dez. 2026</time></p>
<p class="lead">Do Minho a Aveiro, estas são as equipas do Norte nos campeonatos seniores masculinos e femininos da FPB, com a classificação de cada prova. As equipas do Norte estão destacadas, com a localidade.</p>
<nav class="share" aria-label="Ir para"><a class="btn s" href="#masculino">Masculino</a><a class="btn s" href="#feminino">Feminino</a></nav>
{blocos}
<p class="src" style="margin-top:32px">Classificações tiradas do site da FPB a 28 dez. 2026. Em «Norte» incluímos os distritos de Viana do Castelo, Braga, Porto, Vila Real, Bragança e Aveiro. Viu um erro ou falta a sua equipa? <a href="{wa('a página das equipas do Norte')}">Fale connosco</a>.</p>
{partilha('As equipas do Norte nos campeonatos nacionais de basquetebol', url)}
</div></article></main>
{rede()}"""
    return head('Equipas do Norte nos campeonatos de basquetebol · Norte Basket',
                'Todas as equipas do Norte e de Aveiro na Liga Betclic, Proliga, CN1, 2.ª Divisão e divisões femininas, com as classificações da FPB.', url, extra) + body + footer()


# ---------- Perfis de atletas (13/12/2026) ----------
# Só factos já publicados ou ditos pelos atletas nos vídeos; sem estatísticas inventadas.
ATLETAS = [
    dict(slug='harrison-oriakhi-naval', nome='Harrison Oriakhi', num='13', pos='Poste', clube='Naval', clube_full='AD Naval Remo (Figueira da Foz)',
         origem='Houston, Estados Unidos', prova='2.ª Divisão Masculina, Série 2',
         video='/nortebasket/video/matchball-player-story-harrison-naval', reel='/nortebasket/video/matchball-player-story-harrison-naval-reel',
         resumo='Poste de Houston no Naval: força perto do cesto, ressaltos e afundanços. Primeira época fora dos Estados Unidos, chegou pelo MatchBall Showcase.',
         texto=['É a primeira época de Harrison fora dos Estados Unidos. «É uma nova oportunidade, posso crescer por mim», diz no Player Story produzido pela Usina Vídeos para a MatchBall.',
                'O que mais o surpreendeu no Naval foi o ambiente: a equipa é «uma família» e os jogadores mais experientes ensinam-no todos os dias, «quer esteja a jogar bem ou mal».',
                'Treinava em Dallas quando foi ao MatchBall Showcase, em Delaware, onde fez a ligação com a CYM Portugal que o trouxe para a Figueira da Foz.'],
         jogo=['Força do Naval perto do cesto', 'Ressaltos e afundanços', 'Jogo de poste'],
         noticia='naval-harrison-montoya-player-story', foto='/cdjregio/img/taca-naval-28'),
    dict(slug='ryan-montoya-naval', nome='Ryan Montoya', num='11', pos='Base', clube='Naval', clube_full='AD Naval Remo (Figueira da Foz)',
         origem='Dallas, Estados Unidos', prova='2.ª Divisão Masculina, Série 2',
         video='/nortebasket/video/matchball-player-story-montoya-naval', reel='/nortebasket/video/matchball-player-story-montoya-naval-reel',
         resumo='Base de Dallas que organiza o jogo do Naval: interceções, assistências e contra-ataques. Chegou a Portugal pelo MatchBall Showcase.',
         texto=['Montoya descreve a experiência em Portugal como «incrível», da casa aos treinos e à equipa, e diz que recomenda o caminho a outros jogadores.',
                'Tal como Harrison, chegou ao Naval pelo MatchBall Showcase, em Delaware.',
                'Na Taça de Portugal, em Vila do Conde, foi dele o contra-ataque que acabou com uma bandeja de Harrison na vitória do Naval sobre o CD José Régio (64-69).'],
         jogo=['Organiza o jogo da equipa', 'Interceções e assistências', 'Contra-ataque'],
         noticia='naval-harrison-montoya-player-story', foto=None),
]
ATL_CSS = """<style>.atg{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px;margin-top:28px}
.atg a{display:block;background:var(--a2);border:1px solid var(--line);text-decoration:none}.atg a:hover h3{color:var(--o)}
.atg img{width:100%;aspect-ratio:16/9;object-fit:cover}.atg div{padding:18px 20px}.atg h3{font-size:28px;margin:6px 0 8px}
.ficha{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);margin:24px 0}
.ficha div{background:var(--a2);padding:14px 16px}.ficha span{display:block;font-size:13px;color:var(--mut);text-transform:uppercase;letter-spacing:.06em}.ficha b{font-family:var(--bc);font-size:22px}
.atv{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,.7fr);gap:20px;align-items:start}.atv video{width:100%;height:auto;border-radius:8px;background:#000}
@media(max-width:760px){.atv{grid-template-columns:1fr}}</style>"""


def atleta_pag(a):
    url = f'{BASE}atletas/{a["slug"]}/'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfilePage", "url": url, "inLanguage": "pt-PT", "dateModified": "2026-12-13",
         "mainEntity": {"@type": "Person", "name": a['nome'], "jobTitle": f"Jogador de basquetebol ({a['pos'].lower()})",
                        "memberOf": {"@type": "SportsTeam", "name": a['clube_full'], "sport": "Basquetebol"}}},
        {"@type": "VideoObject", "name": f"{a['nome']} #{a['num']} · MatchBall Player Story", "description": a['resumo'],
         "thumbnailUrl": "https://usinavideos.pt" + a['video'] + ".jpg", "contentUrl": "https://usinavideos.pt" + a['video'] + ".mp4",
         "uploadDate": "2026-12-09", "productionCompany": {"@type": "Organization", "name": "Usina Vídeos"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Norte Basket", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Atletas", "item": BASE + "atletas/"},
            {"@type": "ListItem", "position": 3, "name": a['nome'], "item": url}]}]}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' + ATL_CSS
    ficha = ''.join(f'<div><span>{k}</span><b>{e(v)}</b></div>' for k, v in
                    (('Número', '#' + a['num']), ('Posição', a['pos']), ('Clube', a['clube']), ('Origem', a['origem']), ('Prova', a['prova'])))
    body = f"""{nav('../../', 'Atletas')}
<main><article class="art"><div class="wrap">
<a class="back" href="../">Atletas</a><br>
<span class="tag">Perfil · {e(a['clube'])} · MatchBall</span>
<h1>{e(a['nome'])} <span style="color:var(--o)">#{e(a['num'])}</span></h1>
<p class="lead">{e(a['resumo'])}</p>
<div class="ficha">{ficha}</div>
<h2>O Player Story</h2>
<div class="atv"><figure style="margin:0"><video controls playsinline preload="none" poster="{a['video']}.jpg" width="1280" height="720"><source src="{a['video']}.mp4" type="video/mp4"></video><figcaption class="src">MatchBall Player Story · Produção: Usina Vídeos para a MatchBall</figcaption></figure>
<figure style="margin:0"><video controls playsinline preload="none" poster="{a['video']}.jpg" width="720" height="1280" style="aspect-ratio:9/16;object-fit:cover"><source src="{a['reel']}.mp4" type="video/mp4"></video><figcaption class="src">Versão vertical para Reels</figcaption></figure></div>
<h2>Quem é</h2>{''.join(f'<p>{e(t)}</p>' for t in a['texto'])}
<h2>No campo</h2><ul>{''.join(f'<li>{e(t)}</li>' for t in a['jogo'])}</ul>
{(f'<figure class="inl"><img src="{a["foto"]}.jpg" alt="{e(a["nome"])} na Taça de Portugal, em Vila do Conde" loading="lazy" width="1800" height="1200"><figcaption>Na Taça de Portugal, em Vila do Conde · Foto: Freire Neto / Usina Vídeos</figcaption></figure>') if a.get('foto') else ''}
<p class="src">Ler também: <a class="lk" href="../../noticias/{a['noticia']}/">Harrison e Montoya: os americanos do Naval contam como chegaram a Portugal</a> · Vídeos: MatchBall (@matchballbasketball), com autorização.</p>
{partilha(a['nome'] + ' · Norte Basket', url)}
<div class="cta"><h2>Quer um perfil assim?</h2>
<p class="mut">Player Story, highlights e perfil de atleta para clubes, agentes e universidades, feitos pela Usina Vídeos.</p>
<div><a class="btn p" href="{wa('o highlight reel / perfil de atleta')}">{WA_SVG}Pedir o meu perfil</a><p class="apoio">Fala diretamente com o Freire · preços + IVA</p></div></div>
</div></article></main>
"""
    return head(f"{a['nome']} #{a['num']} · {a['pos']} do {a['clube']} · Norte Basket", a['resumo'], url, extra,
                img='https://usinavideos.pt' + a['video'] + '.jpg') + body + rede() + footer()


def atletas_index():
    url = BASE + 'atletas/'
    cards = ''.join(f'<a href="{a["slug"]}/"><img src="{a["video"]}.jpg" alt="{e(a["nome"])}" loading="lazy" width="1280" height="720"><div><span class="tag">{e(a["clube"])} · #{e(a["num"])} · {e(a["pos"])}</span><h3>{e(a["nome"])}</h3><p class="mut">{e(a["resumo"])}</p></div></a>' for a in ATLETAS)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Perfis de atletas · Norte Basket", "url": url, "inLanguage": "pt-PT",
          "hasPart": [{"@type": "ProfilePage", "url": f'{BASE}atletas/{a["slug"]}/', "name": a['nome']} for a in ATLETAS]}
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' + ATL_CSS
    body = f"""{nav('../', 'Atletas')}
<main><article class="art"><div class="wrap">
<span class="tag">Atletas · época 2026/27</span>
<h1>Perfis de atletas</h1>
<p class="lead">Jogadores e jogadoras que jogam no Norte, contados em vídeo: quem são, de onde vêm e como jogam. Perfis feitos pela Usina Vídeos, com a MatchBall.</p>
<div class="atg">{cards}</div>
<div class="cta"><h2>Quer o seu perfil no Norte Basket?</h2>
<p class="mut">Player Story, highlights e números da época, para clubes, agentes e universidades.</p>
<div><a class="btn p" href="{wa('o highlight reel / perfil de atleta')}">{WA_SVG}Pedir o meu perfil</a><p class="apoio">Fala diretamente com o Freire · preços + IVA</p></div></div>
</div></article></main>
"""
    return head('Perfis de atletas de basquetebol do Norte · Norte Basket',
                'Perfis em vídeo de jogadores e jogadoras de basquetebol no Norte de Portugal: Player Stories, highlights e como jogam.', url, extra) + body + rede() + footer()


def main():
    os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
    w = lambda p, s: open(os.path.join(OUT, p), 'w').write(s)
    w('index.html', home())
    for n in NOTICIAS:
        os.makedirs(os.path.join(OUT, 'noticias', n['slug']), exist_ok=True)
        w(os.path.join('noticias', n['slug'], 'index.html'), noticia(n) if not n.get('credito') else noticia(n).replace('data-lb data-cap', 'data-lb data-cred="' + n['credito'] + '" data-cap').replace('<p class="src">Fotos: © Freire Neto / Usina Vídeos</p>', '<p class="src">Fotos: ' + n['credito'] + '</p>').replace('<h2>Galeria do jogo</h2>', '<h2>Galeria</h2>'))
    w(os.path.join('noticias', 'index.html'), noticias_index())
    os.makedirs(os.path.join(OUT, 'atletas'), exist_ok=True)
    w(os.path.join('atletas', 'index.html'), atletas_index())
    for a in ATLETAS:
        os.makedirs(os.path.join(OUT, 'atletas', a['slug']), exist_ok=True)
        w(os.path.join('atletas', a['slug'], 'index.html'), atleta_pag(a))
    os.makedirs(os.path.join(OUT, 'clubes', 'cdj-regio'), exist_ok=True)
    w(os.path.join('clubes', 'cdj-regio', 'index.html'), clube_regio())
    os.makedirs(os.path.join(OUT, 'equipas'), exist_ok=True)
    w(os.path.join('equipas', 'index.html'), equipas_pag())
    for g in GALERIAS:
        g['fotos'] = g['fotos'] or galeria_completa()
        os.makedirs(os.path.join(OUT, 'galerias', g['slug']), exist_ok=True)
        h = galeria_pag(g)
        if g.get('credito'):
            h = h.replace('data-lb data-cap', 'data-lb data-cred="' + g['credito'] + '" data-cap')
        w(os.path.join('galerias', g['slug'], 'index.html'), h)
    og = svg('<rect width="1200" height="630" fill="#081629"></rect><g transform="translate(330,20) scale(0.92)">' + escudo('og') + '</g>', '0 0 1200 630', 1200, 630)
    w(os.path.join('img', 'og.svg'), og)
    os.system(f"rsvg-convert '{os.path.join(OUT, 'img', 'og.svg')}' -o '{os.path.join(OUT, 'img', 'og.png')}' && rm '{os.path.join(OUT, 'img', 'og.svg')}'")
    w(os.path.join('img', 'nb-icone.svg'), svg(escudo('fav'), '60 50 480 570', 480, 570, 'Norte Basket'))
    print('ok:', OUT)


if __name__ == '__main__':
    main()
