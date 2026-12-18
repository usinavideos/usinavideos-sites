#!/usr/bin/env python3
"""Blog da Usina Vídeos (PT): usinavideos.pt/blog/ e usinavideos.pt/blog/<slug>/

Uso: python3 _tools/blog.py
Regras editoriais (herdadas do Motores e Ação):
- números só de fontes oficiais, com link; nunca valores gerados por IA;
- notas de bastidores retiradas antes de publicar; imagens IA sempre identificadas;
- clientes só com autorização; textos curtos e diretos;
- fórmula: declaração de impacto + corpo + "Dica do Freire" + "Veredito Usina" + assinatura.
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_usina import CSS, COLORS, WA_SVG
from mea_banner import mea_banner, MEA_CSS
from social_banner import social_banner, SOCIAL_CSS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://usinavideos.pt'
WA = 'https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20li%20o%20blog%20da%20Usina%20V%C3%ADdeos%20e%20gostaria%20de%20falar%20sobre%20um%20projeto.'
e = html.escape
SIG = 'Atitude fala mais alto. — Freire Neto | Usina Vídeos'

# Bloco fixo da Cordial Level (destaques, serviços e diferenciais): aparece em todos os artigos com CTA da Cordial.
CORDIAL_DESTAQUES = [
    ('/cordiallevel/moncao/', '/cordiallevel/moncao/img/t1-area-t.jpg', 'Monção · Alto Minho', 'Dois terrenos junto ao Rio Minho', '75 000 € · 35 000 €', 'Terreno de 3600 m² em Monção visto de drone'),
    ('/cordiallevel/joaoxxi/', '/cordiallevel/joaoxxi/img/jx-08-t.jpg', 'Areeiro · Lisboa', 'T3 com terraço em nua-propriedade', '540 000 €', 'Sala do T3 na Av. João XXI'),
    ('/cordiallevel/cedofeita/', '/cordiallevel/cedofeita/img/cf-sala-t.jpg', 'Cedofeita · Porto', 'T1 duplex de 2022 com garagem', '289 000 €', 'Sala do T1 duplex em Cedofeita'),
    ('/cordiallevel/foco/', '/cordiallevel/foco/img/fc-00-t.jpg', 'Foco · Porto', 'T3 mobilado para arrendar', '1 400 €/mês', 'Sala do T3 mobilado no Foco'),
]
CORDIAL_SERVICOS = [
    ('Avaliação gratuita', 'com estudo de mercado da sua zona e preço ajustado à realidade.'),
    ('Apresentação premium', 'com fotografia profissional, vídeo-reportagem, drone e visita virtual 3D.'),
    ('Página própria do imóvel', 'em português, inglês, espanhol e francês, para chegar também a compradores estrangeiros e emigrantes.'),
    ('Divulgação alargada', 'no site, nas redes sociais, no YouTube, nos portais e no podcast Panorama Imobiliário PT.'),
    ('Apoio no crédito habitação', 'com propostas de vários bancos, através da CENTURY 21.'),
    ('Acompanhamento total', 'das visitas e da negociação até à escritura, com dois consultores dedicados.'),
]


def cordial_extra():
    cards = ''.join(
        f'<a class="cdc" href="{h}?utm_source=blog&amp;utm_medium=destaques"><img src="{i}" alt="{e(a)}" loading="lazy" width="800" height="450">'
        f'<span>{e(z)}</span><b>{e(t)}</b><em>{e(pr)}</em></a>'
        for h, i, z, t, pr, a in CORDIAL_DESTAQUES)
    serv = ''.join(f'<li><b>{e(a)}</b> {e(b)}</li>' for a, b in CORDIAL_SERVICOS)
    return ('<section class="cdx"><span class="cdk">Cordial Level | CENTURY 21 Arquitectos</span>'
            '<h2>Imóveis em destaque</h2><div class="cdg">' + cards + '</div>'
            '<p class="cdm"><a href="/cordiallevel/?utm_source=blog&amp;utm_medium=destaques">Ver todos os imóveis da Cordial Level \u2192</a></p>'
            '<h2>Porquê vender ou comprar com a Cordial Level</h2><ul class="cds">' + serv + '</ul>'
            '<p class="cdm">Consultores: <b>Casemiro Ramos</b> (WhatsApp <a href="https://wa.me/351935101667">935 101 667</a>) '
            'e <b>Francisco Medeiros</b> (<a href="tel:+351912706395">912 706 395</a>). AMI 11414.</p></section>')


CATS = {'bastidores': 'Bastidores e making of', 'comunicacao': 'Comunicação e marketing digital',
        'mercados': 'Mercados', 'cases': 'Cases'}

POSTS = [
    dict(**{'slug': 'usufruto-nua-propriedade-lei-exemplos-oportunidades', 'cat': 'mercados', 'date': '2026-12-18', 'title': 'Usufruto e nua-propriedade: o que diz a lei, como funciona e quando compensa', 'desc': 'Guia do usufruto em Portugal: o que diz o Código Civil, quem paga IMI e obras, como termina, quanto vale pela tabela do IMT, quatro casos práticos e um exemplo real em Lisboa.', 'img': '/img/blog/usufruto-nua-propriedade-guia.jpg', 'img_cap': 'Usufruto e nua-propriedade · arte Usina Vídeos para a Cordial Level (fotografia editada com IA)', 'lead': 'Comprar com desconto e usar mais tarde, doar sem sair de casa, ou ter rendimento sem ser o dono: o usufruto permite tudo isto. Explicamos a lei, os custos, os riscos e as oportunidades.', 'body': '<p>Comprar uma casa mais barata hoje para a usar só daqui a uns anos. Doar a casa aos filhos sem sair dela. Ter rendimento de um imóvel sem ser o dono. Tudo isto é possível com o <b>usufruto</b>, uma figura antiga do Código Civil que está a ganhar espaço no mercado. Neste guia explicamos o que diz a lei, quem paga o quê, quanto vale e quando pode ser uma oportunidade.</p>\n<h2>O que é o usufruto (e a nua-propriedade)</h2>\n<p>O artigo 1439.º do Código Civil define o usufruto como o direito de gozar temporária e plenamente uma coisa alheia, sem alterar a sua forma ou substância. Na prática, o imóvel fica dividido em dois direitos:</p>\n<ul><li><b>Usufrutuário:</b> usa a casa, vive nela ou arrenda-a e fica com as rendas.</li>\n<li><b>Nu-proprietário:</b> é o dono, mas só passa a usar o imóvel quando o usufruto terminar. Nessa altura fica com a <b>propriedade plena</b>, sem pagar mais nada.</li></ul>\n<h2>Vitalício ou com prazo</h2>\n<p>O usufruto pode durar a vida do usufrutuário (<b>vitalício</b>) ou ter um prazo fixo (<b>temporário</b>, por exemplo 10 anos). Segundo o artigo 1443.º, nunca pode ir além da vida do usufrutuário. Se for a favor de uma empresa ou outra pessoa coletiva, dura no máximo 30 anos.</p>\n<h2>Quem paga o quê</h2>\n<ul><li><b>IMI:</b> é pago pelo usufrutuário (artigo 8.º do Código do IMI).</li>\n<li><b>Reparações ordinárias e despesas de administração:</b> ficam a cargo do usufrutuário (artigo 1472.º).</li>\n<li><b>Obras extraordinárias</b> (por exemplo, um telhado novo): cabem ao proprietário, se as quiser fazer; o usufrutuário tem de o avisar a tempo (artigo 1473.º). A lei considera extraordinárias as reparações que, no ano em que são necessárias, ultrapassam dois terços do rendimento líquido desse ano.</li>\n<li><b>Rendas:</b> se a casa estiver arrendada, as rendas são do usufrutuário, que as declara no IRS.</li></ul>\n<p>Estas são as regras gerais. A escritura pode acertar outras condições entre as partes, por exemplo sobre o condomínio.</p>\n<h2>Como termina</h2>\n<p>Segundo o artigo 1476.º do Código Civil, o usufruto extingue-se, entre outros casos:</p>\n<ul><li>com a <b>morte do usufrutuário</b> ou no <b>fim do prazo</b> combinado;</li>\n<li>quando usufruto e propriedade se juntam na mesma pessoa;</li>\n<li>por <b>não ser exercido durante 20 anos</b>;</li>\n<li>pela <b>renúncia</b> do usufrutuário ou pela perda total do imóvel.</li></ul>\n<p>Num usufruto com prazo, o comprador da nua-propriedade sabe quando passa a ter a casa: no fim do prazo, ou antes, se o usufruto se extinguir por outra das causas da lei.</p>\n<h2>Quanto vale o usufruto</h2>\n<p>Para efeitos fiscais (IMT e Imposto do Selo), o artigo 13.º do Código do IMT tem uma tabela. No usufruto vitalício, o valor depende da idade do usufrutuário: <b>80% do imóvel com menos de 20 anos</b>, descendo 5 pontos por cada escalão de 5 anos, até <b>10% a partir dos 85 anos</b>. A nua-propriedade é o restante.</p>\n<ul><li>Exemplo: usufrutuário com 72 anos (escalão dos menos de 75): usufruto = 25%, nua-propriedade = 75% do valor.</li>\n<li>No <b>usufruto temporário</b>, o valor é de 10% por cada período de 5 anos, sem ultrapassar o do vitalício. Um usufruto de 10 anos vale, para o Fisco, 20%.</li></ul>\n<p>Atenção: esta tabela serve para os impostos. O <b>preço de mercado</b> numa venda é negociado entre as partes e pode ser diferente.</p>\n<h2>Para que serve: quatro casos práticos</h2>\n<ul><li><b>Planear a herança:</b> os pais doam aos filhos a nua-propriedade e reservam o usufruto vitalício. Continuam a viver na casa e a herança fica resolvida.</li>\n<li><b>Ganhar liquidez sem sair de casa:</b> um proprietário vende a nua-propriedade, recebe já o dinheiro e continua a viver no imóvel durante o prazo combinado.</li>\n<li><b>Investir com desconto:</b> quem compra a nua-propriedade paga menos do que o valor pleno e, no fim do prazo, fica com o imóvel completo.</li>\n<li><b>Garantir rendimento a alguém:</b> por exemplo, deixar a um familiar o usufruto de uma casa arrendada, para que receba as rendas.</li></ul>\n<h2>Exemplo real: um T3 em Lisboa</h2>\n<p>A Cordial Level tem à venda um caso concreto: um T3 na Av. João XXI, no Areeiro, em <b>nua-propriedade com usufruto reservado por 10 anos</b>. A atual proprietária continua a viver na casa durante esse prazo. O comprador paga <b>540\xa0000\xa0€</b> por um imóvel com valor pleno de 750\xa0000\xa0€ e, ao fim dos 10 anos, passa a ter a propriedade plena.</p>\n<aside style="margin:26px 0;display:grid;grid-template-columns:1fr 1.2fr;gap:0;background:#0F2438;color:#E6E1D6;border-radius:18px;overflow:hidden;border-bottom:5px solid #C9A45C" class="fx"><img src="/cordiallevel/joaoxxi/img/jx-08.jpg" alt="Sala do T3 na Av. João XXI, em Lisboa" loading="lazy" style="width:100%;height:100%;min-height:220px;object-fit:cover;margin:0;border-radius:0"><div style="padding:20px 22px"><span style="font-size:12px;font-weight:800;letter-spacing:.14em;color:#C9A45C">IMÓVEL EM DESTAQUE · CORDIAL LEVEL</span><b style="display:block;color:#fff;font-size:20px;line-height:1.25;margin-top:8px">T3 com terraço na Av. João XXI, Lisboa, em nua-propriedade</b><p style="margin-top:8px;font-size:15px;color:#D7D2C6">Valor pleno de 750\xa0000\xa0€, à venda por <b style="display:inline;color:#fff;font-size:15px">540\xa0000\xa0€</b>, com usufruto reservado por 10 anos. T3 com 110 m², terraço privado de cerca de 80 m², 6.º andar com 2 elevadores, metro a cerca de 150 m.</p><div class="clr"><a href="/cordiallevel/joaoxxi/?utm_source=blog&amp;utm_campaign=usufruto">Ver o imóvel</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20guia%20sobre%20usufruto%20e%20gostava%20de%20saber%20mais%20sobre%20o%20T3%20na%20Av.%20Jo%C3%A3o%20XXI." target="_blank" rel="noopener">Casemiro · WhatsApp</a></div><small style="display:block;margin-top:8px;font-size:11px;color:#B9B3A6">Fotografia editada com IA · Ref. C0393-01727</small></div></aside><style>@media(max-width:560px){.fx{grid-template-columns:1fr!important}}</style>\n<h2>Antes de comprar ou vender: o que verificar</h2>\n<ul><li><b>Prazo e tipo de usufruto:</b> vitalício ou temporário, e a idade do usufrutuário.</li>\n<li><b>Quem paga cada despesa:</b> IMI, condomínio, seguros e obras, tal como fica na escritura.</li>\n<li><b>Registo predial:</b> o usufruto e a nua-propriedade têm de estar bem registados na Conservatória.</li>\n<li><b>Financiamento:</b> confirme com o banco se e em que condições financia a compra de nua-propriedade.</li>\n<li><b>Impostos:</b> IMT e Imposto do Selo calculam-se sobre o valor do direito comprado. Peça a simulação antes de decidir.</li>\n<li><b>Apoio jurídico:</b> um advogado deve rever o contrato antes da escritura.</li></ul>\n<p>Este artigo é informativo e não substitui aconselhamento jurídico ou fiscal.</p>\n<p><b>Fontes:</b> Código Civil (artigos 1439.º, 1443.º, 1472.º, 1473.º, 1474.º e 1476.º); <a href="https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/CIMT/Pages/cimt13.aspx" target="_blank" rel="noopener">Código do IMT, artigo 13.º</a>; <a href="https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/questoes_frequentes/Pages/faqs-00482.aspx" target="_blank" rel="noopener">Portal das Finanças, IMI: sujeito passivo</a>.</p>\n', 'dica': 'No usufruto, o que conta é a escritura: prazo, quem paga cada despesa e o que acontece em cada cenário. Leia-a com um advogado antes de assinar.', 'veredito': 'Bem estruturado, o usufruto serve famílias, proprietários e investidores. Mal explicado, gera conflitos. A informação faz a diferença.', 'cta': '<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">\n<div><b>Pensa vender em nua-propriedade ou investir? Fale connosco!</b>\n<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, explicam as opções, fazem a avaliação gratuita do imóvel e acompanham o processo até à escritura.</p>\n<div class="clr"><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=usufruto">Pedir avaliação</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20guia%20sobre%20usufruto%20e%20gostava%20de%20saber%20mais%20sobre%20o%20T3%20na%20Av.%20Jo%C3%A3o%20XXI." target="_blank" rel="noopener">Casemiro · WhatsApp 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20li%20o%20guia%20sobre%20usufruto%20e%20gostava%20de%20saber%20mais%20sobre%20o%20T3%20na%20Av.%20Jo%C3%A3o%20XXI." target="_blank" rel="noopener">Francisco · 912 706 395</a></div>\n<small>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>', 'links': [('Ver o T3 em nua-propriedade na Av. João XXI', '/cordiallevel/joaoxxi/'), ('Pedir a avaliação', '/cordiallevel/avaliacao/'), ('Ver os imóveis da Cordial Level', '/cordiallevel/')]}),
    dict(**{'slug': 'isencao-mais-valias-segunda-casa-oe2027-riscos-duvidas', 'cat': 'mercados', 'date': '2026-12-18', 'title': 'Isenção de mais-valias na segunda casa: o que vendedor e comprador devem saber', 'desc': 'A isenção de IRS nas mais-valias da venda de segundas casas (OE2027) depende do que o comprador fizer durante cinco anos. Fiscalistas apontam riscos e dúvidas constitucionais. Explicamos o que está em causa.', 'img': '/img/blog/mais-valias-oe2027-duvidas.jpg', 'img_cap': 'Isenção de mais-valias no OE2027 · arte Usina Vídeos para a Cordial Level', 'lead': 'A nova isenção de IRS nas mais-valias da segunda casa só se mantém se o comprador cumprir regras durante cinco anos. Se não cumprir, quem paga é o vendedor. Explicamos a medida, as críticas e os cuidados a ter.', 'body': '<p>Uma das medidas do Orçamento do Estado para 2027 que mais interessa a quem tem uma segunda casa é a <b>isenção de IRS nas mais-valias</b>. Já a explicámos <a href="/blog/oe2027-habitacao-mais-valias-comissao-amortizacao-garantia-rendas/">neste artigo</a>. Agora, segundo o Jornal de Negócios, citado pelo idealista/news, há fiscalistas que apontam riscos e dúvidas constitucionais na forma como a regra foi desenhada.</p>\n<h2>Como funciona a isenção</h2>\n<ul><li>Aplica-se à venda de casas que <b>não são a habitação própria e permanente</b> do vendedor (segundas casas, casas vazias).</li>\n<li><b>Venda até 300\xa0000\xa0€:</b> a mais-valia fica isenta de IRS.</li>\n<li><b>Venda entre 300\xa0000\xa0€ e 500\xa0000\xa0€:</b> só 25% da mais-valia conta para IRS.</li>\n<li><b>A condição está do lado do comprador:</b> tem de fazer da casa a sua habitação própria e permanente no prazo de seis meses e mantê-la assim durante cinco anos, ou arrendá-la ao abrigo do regime de renda acessível.</li></ul>\n<h2>Onde está o risco</h2>\n<p>Se o comprador não cumprir essas condições, por exemplo se vender ou sair da casa antes dos cinco anos, <b>é o vendedor que perde a isenção</b> e passa a pagar o IRS sobre a mais-valia. Ou seja, vendedor e comprador ficam ligados durante anos por uma obrigação que o vendedor não controla.</p>\n<p>Uma solução apontada é incluir na escritura uma cláusula que passe esse imposto para o comprador em caso de incumprimento. Mas também aqui há um problema: a mais-valia é somada aos rendimentos do vendedor e tributada às taxas progressivas dele. O comprador não sabe à partida quanto poderia ter de pagar.</p>\n<h2>O que dizem os fiscalistas</h2>\n<p>Ouvido pelo Jornal de Negócios, João Espanha, da Broseta, considera que pôr um terceiro a pagar o imposto de outra pessoa viola o princípio da capacidade contributiva. Luís Leon, da Ilya, classifica o regime como absurdo, por fazer depender a isenção de comportamentos que o vendedor não controla, e defende que a norma devia ser enviada para fiscalização preventiva do Tribunal Constitucional.</p>\n<h2>Em que ponto está</h2>\n<p>O decreto do Orçamento chegou a Belém a 15 de dezembro. O Presidente da República, António José Seguro, tem <b>oito dias para pedir a fiscalização preventiva</b> ao Tribunal Constitucional, se o entender, e 20 dias para promulgar. Depois da publicação, a fiscalização também pode ser pedida por outras entidades. A entrada em vigor está prevista para 1 de janeiro de 2027. Vamos acompanhar e atualizar este artigo.</p>\n<h2>O que fazer se pensa vender uma segunda casa</h2>\n<ul><li><b>Não decida só pela isenção.</b> Faça as contas com e sem o benefício, com base no valor real de mercado da casa.</li>\n<li><b>Fale com o comprador sobre o destino da casa</b> antes de fechar negócio: habitação própria ou arrendamento acessível.</li>\n<li><b>Peça apoio jurídico</b> para a cláusula da escritura. Advogado e contabilista devem rever o contrato antes da assinatura.</li>\n<li><b>Para quem compra:</b> leia bem as obrigações dos cinco anos. Se a sua vida pode mudar, pese esse risco antes de aceitar a cláusula.</li></ul>\n<p>Este artigo é informativo e não substitui aconselhamento fiscal ou jurídico.</p>\n<p><b>Fontes:</b> <a href="https://www.idealista.pt/news/imobiliario/habitacao/2026/12/15/79574-isencao-de-irs-nas-mais-valias-levanta-duvidas-constitucionais" target="_blank" rel="noopener">idealista/news</a> (a partir do Jornal de Negócios, 15/12/2026) e <a href="https://www.plataformamedia.com/2026/12/15/oe2027-ja-chegou-a-belem-antonio-jose-seguro-tem-20-dias-para-decidir-sobre-o-orcamento/" target="_blank" rel="noopener">Plataforma Media / Lusa</a>.</p>\n', 'dica': 'Antes de vender uma segunda casa a contar com a isenção, faça as contas também sem ela e ponha um advogado a rever a escritura.', 'veredito': 'Uma boa intenção com letras pequenas: vale a pena, mas só com o preço certo e o contrato bem feito.', 'cta': '<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">\n<div><b>Tem uma segunda casa para vender? Fale connosco!</b>\n<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, fazem a avaliação gratuita do seu imóvel e acompanham cada passo, da avaliação à escritura.</p>\n<div class="clr"><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=mais-valias-oe2027">Pedir avaliação</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20artigo%20sobre%20a%20isen%C3%A7%C3%A3o%20de%20mais-valias%20e%20gostava%20de%20falar%20sobre%20a%20venda%20da%20minha%20casa." target="_blank" rel="noopener">Casemiro · WhatsApp 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20li%20o%20artigo%20sobre%20a%20isen%C3%A7%C3%A3o%20de%20mais-valias%20e%20gostava%20de%20falar%20sobre%20a%20venda%20da%20minha%20casa." target="_blank" rel="noopener">Francisco · 912 706 395</a></div>\n<small>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>', 'links': [('Pedir a avaliação', '/cordiallevel/avaliacao/'), ('OE2027: o que muda para quem vende, compra e arrenda casa', '/blog/oe2027-habitacao-mais-valias-comissao-amortizacao-garantia-rendas/'), ('Ver os imóveis da Cordial Level', '/cordiallevel/')]}),
    dict(**{'slug': 'investimento-imobiliario-recorde-2026-portugal', 'cat': 'mercados', 'date': '2026-12-18', 'title': 'Investimento imobiliário recorde em Portugal: 3 460 milhões em 2026', 'desc': 'A JLL prevê que o imobiliário comercial feche 2026 com 3 460 milhões de euros investidos, mais 20% do que em 2025. Hotelaria e retalho lideram; na habitação, os preços sobem mais devagar.', 'img': '/img/blog/investimento-recorde-2026.jpg', 'img_cap': 'Investimento imobiliário em 2026 · arte Usina Vídeos para a Cordial Level (fotografia editada com IA)', 'lead': 'O imobiliário comercial português caminha para o melhor ano de sempre: cerca de 3 460 milhões de euros investidos, segundo a JLL. Explicamos os números e o que dizem a quem vende, compra ou investe em casa.', 'body': '<p>O imobiliário comercial em Portugal (hotéis, comércio, escritórios, logística e tudo o que não é habitação) caminha para o <b>melhor ano de sempre</b>. A consultora JLL estima que 2026 feche com cerca de <b>3 460 milhões de euros investidos</b>, aproximadamente <b>mais 20% do que em 2025</b>. O número foi divulgado a 16 de dezembro e destacado pelo Expresso, pelo Jornal Económico e pela Vida Imobiliária.</p>\n<h2>Um recorde que ultrapassa 2018, 2019 e 2022</h2>\n<p>Segundo a JLL, os anos mais fortes até agora tinham ficado perto dos 3 350 milhões de euros, em 2018, 2019 e 2022. Este será também o <b>terceiro ano seguido de subida</b>, depois de crescimentos de 34% em 2024 e de 21% em 2025.</p>\n<h2>Hotelaria e retalho à frente</h2>\n<p>Hotéis e espaços comerciais devem representar cerca de <b>metade do dinheiro investido</b> no ano. Entre os maiores negócios estão:</p>\n<ul><li>Hotel Corinthia Lisboa: cerca de 150 milhões de euros;</li>\n<li>Forum Algarve: 130 milhões;</li>\n<li>Ritz-Carlton Penha Longa, em Sintra: 120 milhões;</li>\n<li><b>InterContinental Porto – Palácio das Cardosas</b>: entre 70 e 80 milhões.</li></ul>\n<h2>E no Porto?</h2>\n<p>O Porto aparece com sinais de procura firme. A ocupação de escritórios chegou aos 38 000 m² até novembro (mais 13%), com 45 a 50 mil m² esperados no ano. As rendas mais altas no comércio de rua passaram de 65 €/m² em 2021 para 90 €/m² por mês, segundo a mesma análise.</p>\n<h2>E a habitação?</h2>\n<p>A habitação fica fora destas contas, mas a JLL deixa alguns números do ano:</p>\n<ul><li><b>77 890 casas vendidas</b> no 1.º semestre, menos 7,5% do que um ano antes, mas com o valor total transacionado a subir 3,7%, para 20,6 mil milhões de euros;</li>\n<li>preço médio de venda no 3.º trimestre: <b>3 416 €/m² no país</b>, <b>4 382 €/m² no Porto</b> e 5 963 €/m² em Lisboa.</li></ul>\n<p>A leitura da diretora de research da JLL, Andreia Almeida, é que muitas famílias chegaram ao limite do que conseguem pagar e que os preços devem continuar a subir, mas mais devagar: <i>«Moderar não é corrigir.»</i></p>\n<h2>O que isto quer dizer para quem vende ou compra casa</h2>\n<ul><li><b>Para quem vende:</b> o mercado continua ativo, mas o comprador está mais seletivo. Casa bem avaliada e bem apresentada vende melhor do que casa com o preço «a ver se pega».</li>\n<li><b>Para quem compra:</b> com os preços a abrandar, há mais margem para comparar e negociar, sobretudo com crédito bem preparado.</li>\n<li><b>Para quem investe:</b> há outras formas de entrar no mercado, como a compra em nua-propriedade. É o caso do <a href="/cordiallevel/joaoxxi/">T3 na Av. João XXI, em Lisboa</a>.</li></ul>\n<p>Para 2027, a JLL espera que hotelaria e retalho continuem a atrair investidores e vê oportunidades na habitação e na logística, onde a oferta é curta. São previsões da consultora, não garantias.</p>\n<p><b>Fontes:</b> estimativas da JLL Portugal divulgadas a 16 de dezembro de 2026, via <a href="https://vidaimobiliaria.com/noticias/investimento/investimento-em-imobiliario-comercial-devera-chegar-aos-3460-milhoes-em-2026/" target="_blank" rel="noopener">Vida Imobiliária</a>, <a href="https://jornaleconomico.sapo.pt/noticias/imobiliario-comercial-investimento-devera-atingir-recorde-de-3-460-milhoes-em-2026/" target="_blank" rel="noopener">Jornal Económico</a> e <a href="https://expresso.pt/economia/economia_imobiliario/2026-12-17-portugal-atrai-investimento-imobiliario-recorde-28d44689" target="_blank" rel="noopener">Expresso</a>.</p>\n', 'dica': 'Num mercado mais seletivo, o preço certo vende mais depressa do que o preço alto. Antes de anunciar, peça uma avaliação com dados da sua zona.', 'veredito': 'Recorde no comercial, abrandamento saudável na habitação: bom momento para decidir com informação, não com pressa.', 'cta': '<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">\n<div><b>Quanto vale a sua casa neste mercado? Fale connosco!</b>\n<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, fazem a avaliação gratuita do seu imóvel e acompanham cada processo do primeiro contacto à escritura.</p>\n<div class="clr"><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=investimento-recorde-2026">Pedir avaliação</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20artigo%20sobre%20o%20investimento%20imobili%C3%A1rio%20recorde%20e%20gostava%20de%20falar%20sobre%20o%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Casemiro · WhatsApp 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20li%20o%20artigo%20sobre%20o%20investimento%20imobili%C3%A1rio%20recorde%20e%20gostava%20de%20falar%20sobre%20o%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Francisco · 912 706 395</a></div>\n<small>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>', 'links': [('Pedir a avaliação', '/cordiallevel/avaliacao/'), ('T3 em nua-propriedade na Av. João XXI', '/cordiallevel/joaoxxi/'), ('Ver os imóveis da Cordial Level', '/cordiallevel/')]}),
    dict(**{'slug': 'moradia-t3-folgosa-maia-condominio-piscina-tenis-spa', 'cat': 'mercados', 'date': '2026-12-09', 'title': 'Moradia T3 em Folgosa, na Maia: condomínio fechado com piscina, ténis e spa em casa', 'desc': 'À venda por 499 000 €: moradia T3 com 280 m² úteis em condomínio fechado em Folgosa, Maia, com piscina coberta, court de ténis, sauna, banho turco, sala com lareira e sótão. Veja o vídeo e as fotografias.', 'img': '/img/blog/folgosa-fachada.jpg', 'img_cap': 'A moradia em Folgosa, na Maia · fotografia Usina Vídeos', 'lead': 'À venda por 499 000 €: uma moradia T3 com 280 m² úteis, num condomínio fechado com piscina coberta e court de ténis, e um pequeno spa na cave.', 'body': '<p>Há uma semana mostrámos os bastidores. Agora, a moradia aparece por inteiro: <b>T3 com 280 m² úteis</b>, num <b>condomínio fechado em Folgosa, na Maia</b>, com piscina coberta, court de ténis e uma cave com ginásio, sauna e banho turco. Está à venda por <b>499 000 €</b>, com o <b>Celso Faria</b>, Diretor Comercial da CENTURY 21 Core.</p>\n<figure class="bf"><div style="position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#000"><iframe src="https://www.youtube-nocookie.com/embed/MqBnFBVqqEM?rel=0" title="Vídeo da moradia T3 em Folgosa, Maia" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div><figcaption>A vídeo-reportagem completa da moradia · Usina Vídeos</figcaption></figure>\n<h2>A moradia, piso a piso</h2>\n<ul><li><b>Piso 0:</b> hall, lavabo, sala ampla com lareira, cozinha equipada e pátio com pérgola e churrasqueira.</li>\n<li><b>Piso 1:</b> suite com varanda e roupeiro, casa de banho com banheira e dois quartos com vista para o campo.</li>\n<li><b>Sótão:</b> amplo, com claraboias e muita luz natural.</li>\n<li><b>Cave:</b> ginásio, sauna, banho turco, garrafeira, lavandaria e garagem para 2 carros grandes ou 3 médios. A escada tem cadeira elevatória.</li></ul>\n<figure class="bf"><img src="/img/blog/folgosa-sala.jpg" srcset="/img/blog/folgosa-sala-t.jpg 800w, /img/blog/folgosa-sala.jpg 1800w" sizes="(max-width: 800px) 100vw, 760px" alt="Sala ampla com lareira e pavimento em pedra" width="1800" height="1350" loading="lazy"><figcaption>A sala, com lareira, aberta para o pátio</figcaption></figure>\n<figure class="bf"><img src="/img/blog/folgosa-cozinha.jpg" srcset="/img/blog/folgosa-cozinha-t.jpg 800w, /img/blog/folgosa-cozinha.jpg 1800w" sizes="(max-width: 800px) 100vw, 760px" alt="Cozinha equipada da moradia" width="1800" height="1350" loading="lazy"><figcaption>A cozinha equipada</figcaption></figure>\n<figure class="bf"><img src="/img/blog/folgosa-patio.jpg" srcset="/img/blog/folgosa-patio-t.jpg 800w, /img/blog/folgosa-patio.jpg 1800w" sizes="(max-width: 800px) 100vw, 760px" alt="Pátio com pérgola e churrasqueira" width="1800" height="1350" loading="lazy"><figcaption>O pátio com pérgola e churrasqueira</figcaption></figure>\n<figure class="bf"><img src="/img/blog/folgosa-suite.jpg" srcset="/img/blog/folgosa-suite-t.jpg 800w, /img/blog/folgosa-suite.jpg 1800w" sizes="(max-width: 800px) 100vw, 760px" alt="Suite com varanda no piso 1" width="1800" height="1350" loading="lazy"><figcaption>A suite, com varanda e roupeiro</figcaption></figure>\n<figure class="bf"><img src="/img/blog/folgosa-sotao.jpg" srcset="/img/blog/folgosa-sotao-t.jpg 800w, /img/blog/folgosa-sotao.jpg 1800w" sizes="(max-width: 800px) 100vw, 760px" alt="Sótão amplo com claraboias" width="1800" height="1350" loading="lazy"><figcaption>O sótão, com claraboias</figcaption></figure>\n<h2>Um spa e um clube dentro de casa</h2>\n<p>Na cave, a casa tem um pequeno spa privado, com <b>sauna e banho turco</b>, e espaço para ginásio. Lá fora, o condomínio fechado junta <b>jardins, piscina coberta e court de ténis</b>, partilhados pelos moradores, com vista desafogada para os campos de Folgosa.</p>\n<figure class="bf"><img src="/img/blog/folgosa-spa.jpg" srcset="/img/blog/folgosa-spa-t.jpg 800w, /img/blog/folgosa-spa.jpg 1800w" sizes="(max-width: 800px) 100vw, 760px" alt="Cave com sauna e banho turco" width="1800" height="1350" loading="lazy"><figcaption>Sauna e banho turco, na cave</figcaption></figure>\n<figure class="bf"><img src="/img/blog/folgosa-tenis.jpg" srcset="/img/blog/folgosa-tenis-t.jpg 800w, /img/blog/folgosa-tenis.jpg 1800w" sizes="(max-width: 800px) 100vw, 760px" alt="Court de ténis do condomínio" width="1800" height="1010" loading="lazy"><figcaption>O court de ténis do condomínio</figcaption></figure>\n<h2>Ficha rápida</h2>\n<ul><li><b>Preço:</b> 499 000 €.</li>\n<li><b>Áreas:</b> 280 m² úteis e 310 m² de área bruta.</li>\n<li><b>Tipologia:</b> T3, com três casas de banho.</li>\n<li><b>Construção:</b> 2003, certificado energético B-.</li>\n<li><b>Acabamentos:</b> pedra e madeira, vidros duplos e estores elétricos.</li>\n<li><b>Em remodelação geral:</b> pintura completa e frigorífico e placa novos na cozinha.</li>\n<li><b>Referência:</b> <a href="https://century21.pt/comprar/C0554-00003" target="_blank" rel="noopener">C0554-00003 na CENTURY 21</a>.</li></ul>\n<p>Informação segundo a ficha CENTURY 21, sujeita a confirmação.</p>\n<h2>A localização</h2>\n<p>Numa zona residencial tranquila de Folgosa, na Maia, rodeada de campos, com restaurantes, espaços verdes e acesso rápido às autoestradas, à cidade da Maia, ao Porto e ao aeroporto.</p>\n<h2>Como foi apresentada</h2>\n<p>A casa estava vazia. Fizemos a foto e vídeo-reportagem completa: 60 fotografias tratadas para cor e luz, o vídeo com a casa piso a piso, um Reel para as redes e <b>sugestões de decoração virtual</b> para ajudar quem visita a imaginar a casa habitada. As sugestões de decoração são simulações geradas com IA e vão sempre identificadas.</p>\n<h2>Marcar uma visita</h2>\n<p>Fale diretamente com <b>Celso Faria</b>, Diretor Comercial da CENTURY 21 Core: <a href="tel:+351934364242">+351 934 364 242</a> (chamada para a rede móvel nacional) · <a href="mailto:celso.ffaria@century21.pt?subject=Moradia%20T3%20Folgosa%20(C0554-00003)">celso.ffaria@century21.pt</a> · <a href="https://www.instagram.com/celsofariacentury21core/" target="_blank" rel="noopener">@celsofariacentury21core</a>.</p>\n<p><a href="https://wa.me/351934364242?text=Ol%C3%A1%20Celso%2C%20vi%20a%20moradia%20T3%20em%20Folgosa%20(ref.%20C0554-00003)%20no%20blog%20da%20Usina%20V%C3%ADdeos%20e%20gostaria%20de%20marcar%20uma%20visita." target="_blank" rel="noopener" style="display:inline-block;background:#25D366;color:#fff;font-weight:700;padding:14px 24px;border-radius:999px;text-decoration:none">Marcar visita com o Celso por WhatsApp</a></p>\n', 'dica': 'Numa casa vazia, a decoração virtual ajuda quem visita a imaginar a vida lá dentro. Desde que vá sempre identificada como simulação.', 'veredito': 'Espaço para a família, lazer sem sair do condomínio e o campo à janela, a poucos minutos da Maia e do Porto.', 'links': [('Ver o anúncio na CENTURY 21', 'https://century21.pt/comprar/C0554-00003'), ('Os bastidores da reportagem', '/blog/moradia-t3-condominio-fechado-folgosa-maia-bastidores/'), ('Ver o vídeo no YouTube', 'https://youtu.be/MqBnFBVqqEM'), ('Pedir uma reportagem para o seu imóvel', WA)]}),
    dict(slug='t2-senhora-da-hora-garagem-box-metro-sete-bicas', cat='mercados', date='2026-12-03',
         title='T2 na Senhora da Hora, com garagem box, junto ao metro Sete Bicas',
         desc='Já à venda: T2 no 3.º andar na Senhora da Hora, Matosinhos, com 85 m², fogão de sala, marquise, despensa e garagem box fechada, junto ao metro Sete Bicas e ao NorteShopping. 237 000 €. Vídeo, fotografias e visita virtual 3D.',
         img='/img/blog/t2-senhoradahora.jpg', img_cap='A sala com fogão de sala · fotografia Usina Vídeos',
         lead='Já à venda por 237 000 €: um T2 com 85 m², fogão de sala e garagem box fechada, a poucos passos do metro Sete Bicas e do NorteShopping.',
         body='''<p>Depois do «em breve», chega a apresentação completa. O T2 fica na <b>Senhora da Hora, em Matosinhos</b>, junto à estação de metro <b>Sete Bicas</b> e ao <b>NorteShopping</b>, com comércio e serviços por perto. É apresentado pela <b>Cordial Level</b>, com os consultores Casemiro Ramos e Francisco Medeiros.</p>
<figure class="bf"><video controls playsinline preload="none" poster="/cordiallevel/t2senhoradahora/img/sh-04.jpg" style="width:100%;border-radius:16px;background:#000;aspect-ratio:16/9"><source src="/cordiallevel/t2senhoradahora/video/t2-senhoradahora-720.mp4" type="video/mp4"></video><figcaption>O T2 na Senhora da Hora em vídeo · Usina Vídeos</figcaption></figure>
<h2>Já à venda: 237 000 €</h2>
<ul><li><b>T2</b> no 3.º andar, com 85 m² (82,85 m² úteis).</li>
<li><b>Sala com fogão de sala</b>, com cerca de 22 m².</li>
<li><b>Dois quartos</b> (cerca de 11,3 m² e 9,3 m², um com roupeiro) e <b>casa de banho completa</b>.</li>
<li><b>Cozinha funcional</b> com <b>marquise</b> e <b>despensa</b>.</li>
<li><b>Garagem box fechada</b> com cerca de 22 m².</li>
<li>Prédio de 1991, com excelente qualidade de construção e zonas verdes no condomínio · certificado energético D · ref. <a href="https://century21.pt/comprar/C0393-01762" target="_blank" rel="noopener">C0393-01762</a>.</li></ul>
<figure class="bf"><img src="/cordiallevel/t2senhoradahora/img/sh-31.jpg" alt="Vista do T2 sobre o jardim do condomínio" width="1800" height="1350" loading="lazy"><figcaption>Vista sobre o jardim do condomínio · fotografia Usina Vídeos</figcaption></figure>
<h2>Para viver ou para investir</h2>
<p>Com o metro, o NorteShopping, comércio e serviços por perto, é uma opção para habitação própria ou para investimento. Para marcar uma visita, fale diretamente com o Casemiro Ramos ou com o Francisco Medeiros. Se precisar de crédito habitação, a equipa ajuda a comparar propostas de vários bancos.</p>
<h2>Tem um imóvel na zona?</h2>
<p>Se tem um apartamento para vender ou arrendar na Senhora da Hora ou em Matosinhos, peça uma <a href="/cordiallevel/avaliacao/">avaliação gratuita e sem compromisso</a>. Apresentamos o seu imóvel como este: fotografia, vídeo e visita virtual 3D.</p>
<h2>O que a Usina Vídeos produziu</h2>
<p>Para este T2, a Usina Vídeos fez a <b>reportagem de fotografia e vídeo</b>, a <b>visita virtual 3D</b> e a <b>página própria do imóvel</b>, com galeria, mapa, vídeo e contactos diretos.</p>
<figure class="bf"><img src="/cordiallevel/t2senhoradahora/img/sh-38.jpg" alt="Garagem box fechada do T2" width="1800" height="1350" loading="lazy"><figcaption>A garagem box fechada · fotografia Usina Vídeos</figcaption></figure>
<p><a href="/cordiallevel/t2senhoradahora/">Veja a apresentação completa do imóvel</a>, com as 38 fotografias, vídeo e mapa, ou <a href="https://realsee.ai/bbEEVxbA" target="_blank" rel="noopener">percorra-o na visita virtual 3D</a>.</p>
<p class="cap">Fotografias tratadas digitalmente para cor e luz.</p>''',
         dica='Antes da visita, percorra a casa na visita virtual 3D: chega já a saber o que quer ver com calma.',
         veredito='Fotografia, vídeo, visita 3D e página própria: quem procura casa conhece o imóvel antes de sair de casa.',
         cta='''<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">
<div><b>Quer saber mais sobre o T2 na Senhora da Hora ou marcar uma visita? Fale connosco!</b>
<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, acompanham cada processo do primeiro contacto à escritura.</p>
<div class="clr"><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20vi%20o%20T2%20na%20Senhora%20da%20Hora%20%28ref.%20C0393-01762%29%20e%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es." target="_blank" rel="noopener">Casemiro · 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20vi%20o%20T2%20na%20Senhora%20da%20Hora%20%28ref.%20C0393-01762%29%20e%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es." target="_blank" rel="noopener">Francisco · 912 706 395</a><a href="mailto:cramos@century21.pt?subject=T2%20Senhora%20da%20Hora%20C0393-01762">cramos@century21.pt</a></div>
<small>Chamada para a rede móvel nacional · Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>''',
         links=[('Ver a apresentação do imóvel', '/cordiallevel/t2senhoradahora/'), ('Visita virtual 3D', 'https://realsee.ai/bbEEVxbA'), ('Avaliação gratuita', '/cordiallevel/avaliacao/'), ('Ver a Cordial Level', '/cordiallevel/')]),
    dict(slug='cd-jose-regio-naval-taca-de-portugal', cat='cases', date='2026-11-29',
         title='CD José Régio 64–69 Naval: a Taça decidiu-se nos detalhes em Vila do Conde',
         desc='O Naval venceu o CD José Régio por 69–64 na 3.ª eliminatória da Taça de Portugal. A Usina Vídeos fez a cobertura: fotos, reel, stories ao vivo e a crónica com as estatísticas da FPB.',
         img='/img/blog/regio-naval-taca-2026-11-29.jpg', img_cap='Jogadores do Naval celebram a vitória junto ao banco, no Pavilhão de Desportos de Vila do Conde · foto Freire Neto / Usina Vídeos',
         lead='Seis empates, dez mudanças de liderança e um final apertado. O Naval ganhou por 69–64 no Pavilhão de Desportos de Vila do Conde e seguiu em frente na Taça de Portugal.',
         body='''<p>A equipa sénior do CD José Régio recebeu o Naval no domingo, 29 de novembro, na 3.ª eliminatória da Taça de Portugal (Zona Norte 1). O Régio ganhou o 1.º período por 18–16, o Naval foi para o intervalo a vencer por 41–32 e a equipa da casa reagiu no 3.º período, com um parcial de 19–12. No último, o Régio ainda esteve na frente, mas o Naval fechou o jogo com um parcial de 7–4.</p>
<h2>O jogo em vídeo</h2>
<figure class="bf" style="max-width:420px;margin-left:auto;margin-right:auto"><video controls playsinline preload="none" poster="/nortebasket/video/taca-cdjr-naval.jpg" style="width:100%;border-radius:16px;background:#000" width="720" height="1280"><source src="/nortebasket/video/taca-cdjr-naval.mp4" type="video/mp4"></video><figcaption>Reel do jogo · Usina Vídeos para o Norte Basket</figcaption></figure>
<h2>Os destaques</h2>
<p>Gonçalo Barbosa, do Naval, foi o melhor em campo, com 32 pontos e 12 ressaltos. Harrison Oriakhi juntou 21 pontos e 10 ressaltos. No CD José Régio, Afonso Gonçalves, o «Pikachu», foi o melhor marcador, com 16 pontos; Diego Sousa fez 14 e Miguel Lessa 13. O Naval dominou o garrafão: 40 pontos contra 20 (ficha oficial do jogo, FPB).</p>
<figure class="bf"><img src="/cdjregio/img/taca-naval-66.jpg" alt="Afundanço de Harrison Oriakhi por cima da defesa do CD José Régio" loading="lazy"><figcaption>Afundanço de Harrison Oriakhi (13), do Naval · foto Freire Neto / Usina Vídeos</figcaption></figure>
<p>Veja <a href="/nortebasket/galerias/cdjregio-naval-taca-2026/">as 80 fotos do jogo na galeria do Norte Basket</a>.</p>
<figure class="bf"><img src="/cdjregio/img/taca-naval-20.jpg" alt="Diogo Mendes, do CD José Régio, ataca o cesto entre a defesa do Naval" width="1800" height="1013" loading="lazy"><figcaption>O CD José Régio ataca o cesto no 3.º período · foto Freire Neto / Usina Vídeos</figcaption></figure>
<h2>Como fizemos a cobertura</h2>
<p>Estivemos no pavilhão do aquecimento ao apito final: fotografia tratada no próprio dia, stories ao intervalo e no fim do jogo, uma web story, o reel e a crónica completa, com galeria e estatísticas, no <a href="/nortebasket/noticias/taca-cdjregio-naval/">Norte Basket</a>.</p>
<p><a href="https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20vi%20a%20cobertura%20do%20CD%20Jos%C3%A9%20R%C3%A9gio%20%C3%97%20Naval%20e%20quero%20uma%20assim%20para%20o%20meu%20clube." target="_blank" rel="noopener" style="display:inline-block;background:#E5AE29;color:#211E1F;font-weight:700;padding:14px 24px;border-radius:4px;text-decoration:none">Pedir uma cobertura para o meu clube</a><br><small>Resposta no próprio dia · sem compromisso</small></p>''',
         dica='Num jogo de Taça, a ficha oficial da FPB sai pouco depois do apito final: é ela que dá os números certos para a crónica e para os posts do clube.',
         veredito='Derrota por cinco pontos num jogo equilibrado. A cobertura completa está no Norte Basket.',
         links=[('Crónica e estatísticas no Norte Basket', '/nortebasket/noticias/taca-cdjregio-naval/'), ('Galeria com as 80 fotos do jogo', '/nortebasket/galerias/cdjregio-naval-taca-2026/'), ('Cobertura do CD José Régio', '/cdjregio/'), ('Pedir orçamento', '/#contacto')]),
    dict(slug='moradia-t3-condominio-fechado-folgosa-maia-bastidores', cat='bastidores', date='2026-12-03',
         title='Bastidores em Folgosa: a moradia T3 em condomínio fechado que vamos mostrar em breve',
         desc='A Usina Vídeos esteve em Folgosa, na Maia, a preparar a foto e vídeo-reportagem de uma moradia T3 em condomínio fechado com piscina, court de ténis, sauna e banho turco. Em breve, com a CENTURY 21 Core.',
         img='/img/blog/folgosa-condominio-maia.jpg', img_cap='O condomínio em Folgosa, na Maia, ao fim da tarde · foto Freire Neto / Usina Vídeos',
         lead='Quarta-feira ao fim da tarde, luz dourada e um condomínio fechado em Folgosa, na Maia. Fomos preparar a foto e vídeo-reportagem de uma moradia que promete dar que falar.',
         body='''<p>A Usina Vídeos esteve esta quarta-feira, 2 de dezembro, em Folgosa, na Maia, para preparar a foto e vídeo-reportagem de uma moradia T3 em condomínio fechado. O imóvel vai ser apresentado em breve pela CENTURY 21 Core.</p>
<h2>A moradia</h2>
<ul><li><b>T3 amplo</b>, com espaço para a família crescer.</li>
<li><b>Sótão com claraboia</b>, cheio de luz natural.</li>
<li><b>Arrumos</b> e <b>garagem para 2 carros grandes ou 3 médios</b>.</li></ul>
<figure><img src="/img/blog/folgosa-sotao-claraboia.jpg" srcset="/img/blog/folgosa-sotao-claraboia-t.jpg 900w, /img/blog/folgosa-sotao-claraboia.jpg 1920w" sizes="(max-width: 800px) 100vw, 760px" alt="Claraboia aberta no sótão da moradia, com céu azul" loading="lazy" width="1920" height="1080" style="width:100%;height:auto"><figcaption>O sótão tem claraboia e muita luz natural · foto Usina Vídeos</figcaption></figure>
<h2>O condomínio</h2>
<p>A moradia faz parte de um condomínio fechado com jardins, <b>piscina</b>, <b>court de ténis</b>, <b>sauna</b> e <b>banho turco</b>. Lazer sem sair de casa, numa zona tranquila da Maia, rodeada de verde.</p>
<figure><img src="/img/blog/folgosa-jardim.jpg" srcset="/img/blog/folgosa-jardim-t.jpg 900w, /img/blog/folgosa-jardim.jpg 1920w" sizes="(max-width: 800px) 100vw, 760px" alt="Jardim do condomínio em Folgosa, com laranjeira e moradias ao fundo" loading="lazy" width="1920" height="1080" style="width:100%;height:auto"><figcaption>Os jardins do condomínio · foto Usina Vídeos</figcaption></figure>
<h2>Como preparamos uma reportagem</h2>
<p>Antes de gravar, vamos ao local. Vemos a luz a cada hora, os melhores ângulos para o drone, as divisões que merecem mais tempo e o percurso que o vídeo vai fazer. É assim que uma casa passa a ser uma história: com fotografia, vídeo e drone pensados para mostrar cada detalhe a quem procura casa.</p>
<figure><img src="/img/blog/folgosa-bastidores-usina.jpg" srcset="/img/blog/folgosa-bastidores-usina-t.jpg 900w, /img/blog/folgosa-bastidores-usina.jpg 1920w" sizes="(max-width: 800px) 100vw, 760px" alt="Freire Neto a fotografar o condomínio ao pôr do sol" loading="lazy" width="1920" height="1080" style="width:100%;height:auto"><figcaption>Freire Neto a estudar os ângulos no exterior · Usina Vídeos</figcaption></figure>
<h2>Quer ser dos primeiros a visitar?</h2>
<p><b>Atualização:</b> a reportagem completa já saiu. <a href="/blog/moradia-t3-folgosa-maia-condominio-piscina-tenis-spa/">Veja a moradia por dentro, com fotografias e vídeo</a>.</p>
<p>Para visitar ou reservar antes de todos, fale diretamente com <b>Celso Faria</b>, Diretor Comercial da CENTURY 21 Core, pelo <a href="tel:+351934364242">+351 934 364 242</a> ou no Instagram <a href="https://www.instagram.com/celsofariacentury21core/" target="_blank" rel="noopener">@celsofariacentury21core</a>.</p>
<p><a href="https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20vi%20os%20bastidores%20em%20Folgosa%20e%20quero%20uma%20reportagem%20do%20meu%20im%C3%B3vel." target="_blank" rel="noopener" style="display:inline-block;background:#E5AE29;color:#211E1F;font-weight:700;padding:14px 24px;border-radius:4px;text-decoration:none">Pedir uma reportagem do meu imóvel</a><br><small>Resposta no próprio dia · sem compromisso</small></p>''',
         dica='Visite o imóvel à mesma hora a que vai gravar: a luz do fim da tarde muda tudo no exterior e diz-lhe por onde começar.',
         veredito='Uma moradia com espaço, lazer e verde à porta. A reportagem completa chega em breve.',
         links=[('Ver o portefólio', '/portefolio/'), ('Pedir orçamento', '/#contacto')]),
    dict(slug='certificado-energetico-valor-casa-vale-eficiencia', cat='mercados', date='2026-11-24',
         title='Certificado energético: quanto pesa no valor da casa quando vende ou arrenda',
         desc='O certificado energético é obrigatório para vender ou arrendar e tem de constar no anúncio. O que diz a lei, o que mostram os preços anunciados e o que muda com o Vale Eficiência II, reaberto a 23 de novembro.',
         img='/img/blog/certificado-energetico-valor-casa.jpg', img_cap='Escala de classes energéticas de A+ a F · arte Usina Vídeos para a Cordial Level',
         lead='Antes de pôr a casa no mercado, há um documento que não pode faltar e que o comprador lê cada vez com mais atenção: o certificado energético. Explicamos o que é obrigatório, quanto pode pesar no preço e o apoio que reabriu esta semana.',
         body='''<h2>1. Sem certificado, não há anúncio</h2>
<p>O certificado energético classifica a casa numa escala de <b>A+ (mais eficiente) a F (menos eficiente)</b>. É emitido por um perito qualificado pela ADENE, depois de uma visita ao imóvel, e vale <b>10 anos</b> para habitação.</p>
<ul><li><b>Venda e arrendamento:</b> é obrigatório a partir do momento em que a casa é colocada no mercado.</li>
<li><b>Anúncio:</b> a classe energética tem de aparecer no anúncio, em portais, montras ou redes sociais (artigo 14.º do Decreto-Lei 118/2013).</li>
<li><b>Contrato e escritura:</b> o proprietário entrega cópia ao comprador ou inquilino no contrato-promessa ou de arrendamento, e o certificado é verificado na escritura.</li>
<li><b>Coima:</b> anunciar sem classe energética pode custar entre 250 e 3 740 euros a um particular, e entre 2 500 e 44 890 euros a uma empresa.</li></ul>
<p>Se o certificado da sua casa é de 2016 ou anterior, confirme a data: pode já estar fora de validade quando quiser vender.</p>
<h2>2. O que mostram os preços anunciados</h2>
<p>Uma análise dos anúncios do Imovirtual entre janeiro e setembro de 2026 encontrou um <b>preço médio de 435 mil euros</b> nas casas de classe A ou A+, contra <b>240 mil euros</b> nas de classe F.</p>
<p>Esta diferença não quer dizer que a classe energética, sozinha, faz o preço. Localização, área, idade e estado de conservação pesam muito, e as casas novas, que concentram as classes mais altas, também são mais caras. O que os números mostram é que a eficiência energética anda junto com o segmento de valor mais alto, e que o comprador compara cada vez mais a fatura de energia antes de decidir.</p>
<p>Na prática, uma classe baixa dá argumentos ao comprador para negociar o preço. Uma classe alta é um argumento a favor de quem vende.</p>
<h2>3. Vale Eficiência II: reabriu para quem ficou à espera</h2>
<p>O Fundo Ambiental reabriu a 23 de novembro o Vale Eficiência II num mecanismo simplificado. <b>Não é uma nova candidatura</b>: abrange apenas as famílias que tinham candidatura aprovada na segunda fase e nunca receberam o vale.</p>
<ul><li><b>Valor:</b> um único vale de 1 300 euros mais IVA, até ao máximo de 1 599 euros por habitação (em vez dos três vales previstos no início).</li>
<li><b>Pagamento:</b> o vale é pago diretamente ao fornecedor que faz a obra, escolhido na lista de fornecedores qualificados.</li>
<li><b>Prazo:</b> a manifestação de interesse está aberta na plataforma do Fundo Ambiental até 25 de janeiro de 2027.</li></ul>
<p>Se está nesta situação, não deixe passar o prazo: janelas, isolamento ou uma bomba de calor podem ajudar a subir a classe da casa antes de a pôr no mercado.</p>
<h2>O que fazer antes de vender ou arrendar</h2>
<ul><li>Confirme se tem certificado e se ainda está dentro da validade.</li>
<li>Leia as medidas de melhoria que o próprio certificado sugere: algumas são baratas e sobem a classe.</li>
<li>Peça uma avaliação antes de fixar o preço, para saber o que a classe energética e o estado da casa representam na sua zona.</li></ul>
<p>Este artigo é informativo e não substitui aconselhamento técnico, fiscal ou jurídico.</p>
<p><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=certificado-energetico" style="display:inline-block;background:#D4B562;color:#12284B;font-weight:700;padding:14px 24px;border-radius:999px;text-decoration:none">Saber quanto vale a minha casa</a></p>
<p style="font-size:.9em;color:#666">Fontes: <a href="https://www.idealista.pt/news/node/48802" target="_blank" rel="noopener">idealista/news</a>, <a href="https://www.cgd.pt/Site/Saldo-Positivo/casa-e-familia/Pages/obter-certificado-energetico.aspx" target="_blank" rel="noopener">CGD Saldo Positivo</a>, <a href="https://www.montepio.org/blog/casa/certificado-energetico-o-que-e-o-que-revela-sobre-casa/" target="_blank" rel="noopener">Montepio</a>, <a href="https://ptjornal.com/imoveis-de-classe-energetica-a-apresentam-precos-81-superiores-aos-de-classe-f-549429" target="_blank" rel="noopener">PT Jornal / Imovirtual</a>, <a href="https://simula.pt/noticias/vale-eficiencia-mecanismo-simplificado-2026/" target="_blank" rel="noopener">Simula</a>, <a href="https://tugatech.com.pt/t95114-vale-eficiencia-ii-reabre-com-apoio-unico-de-ate-1-599-eur-para-candidaturas-retidas" target="_blank" rel="noopener">TugaTech</a>, <a href="https://contaspoupanca.pt/casa/2026-11-23-vale-eficiencia-ii-ja-reabriu-saiba-como-receber-ate-1.599-euros-para-melhorar-a-sua-casa-e-evite-perder-o-apoio-05cf01eb" target="_blank" rel="noopener">Contas Poupança</a>.</p>''',
         dica='Antes de anunciar, leia a página das medidas de melhoria no seu certificado: às vezes uma janela ou o isolamento de um teto bastam para subir uma classe.',
         veredito='Obrigatório por lei, visível no anúncio e lido pelo comprador: o certificado energético já faz parte da conversa sobre o preço.',
         cta='''<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">
<div><b>Pensa vender, comprar ou arrendar? Fale connosco!</b>
<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, ajudam a perceber o valor do seu imóvel e acompanham cada processo do primeiro contacto à escritura.</p>
<div class="clr"><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=certificado-energetico">Pedir avaliação</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20artigo%20sobre%20o%20certificado%20energ%C3%A9tico%20e%20gostava%20de%20falar%20sobre%20o%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Casemiro · WhatsApp 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20li%20o%20artigo%20sobre%20o%20certificado%20energ%C3%A9tico%20e%20gostava%20de%20falar%20sobre%20o%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Francisco · 912 706 395</a></div>
<small>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>''',
         links=[('Pedir a avaliação', '/cordiallevel/avaliacao/'), ('OE2027: o que muda para quem vende, compra e arrenda casa', '/blog/oe2027-habitacao-mais-valias-comissao-amortizacao-garantia-rendas/'), ('Ver os imóveis da Cordial Level', '/cordiallevel/')]),
    dict(slug='cd-jose-regio-gdb-leca-nacional-2-divisao', cat='cases', date='2026-11-23',
         title='CD José Régio 70–76 GDB Leça: derrota por seis pontos em Vila do Conde',
         desc='A equipa sénior do CD José Régio perdeu em casa com o GDB Leça por 70–76, no Nacional da 2.ª Divisão, no Pavilhão de Desportos de Vila do Conde.',
         img='/img/blog/regio-leca-placard-2026-11-21.jpg', img_cap='O placard no fim do jogo, no Pavilhão de Desportos de Vila do Conde · foto Freire Neto / Usina Vídeos',
         lead='Seis pontos separaram as duas equipas no fim. O GDB Leça venceu por 70–76 no Pavilhão de Desportos de Vila do Conde, no sábado à noite.',
         body='''<p>A equipa sénior masculina do CD José Régio recebeu o GDB Leça no sábado, 21 de novembro, às 21h00, para o Campeonato Nacional da 2.ª Divisão. O jogo acabou 70–76 para a equipa de Leça da Palmeira.</p>
<h2>Os números do placard</h2>
<p>No CD José Régio, o melhor marcador foi Gonçalves «Picachu», com 17 pontos. Do lado do GDB Leça, Neves e Nunes marcaram 14 pontos cada.</p>
<h2>Os lances do jogo</h2>
<p>A Usina Vídeos esteve no pavilhão a filmar. Os melhores lances vão sair ao longo da semana nos Reels da <a href="https://www.instagram.com/usina.videos/" target="_blank" rel="noopener">@usina.videos</a> e no canal <a href="https://www.youtube.com/@DicasdoFreire?sub_confirmation=1" target="_blank" rel="noopener">Dicas do Freire</a> no YouTube.</p>
<h2>Próximo jogo em casa</h2>
<p>O CD José Régio volta a jogar no Pavilhão de Desportos de Vila do Conde na terça-feira, 1 de dezembro, às 15h00, com o SC Muya, também para o Nacional da 2.ª Divisão. Os resultados e as coberturas do clube estão na <a href="/cdjregio/">página do CD José Régio</a>.</p>
<p><a href="https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20vi%20a%20cobertura%20do%20CD%20Jos%C3%A9%20R%C3%A9gio%20e%20quero%20saber%20mais%20para%20o%20meu%20clube." target="_blank" rel="noopener" style="display:inline-block;background:#E5AE29;color:#211E1F;font-weight:700;padding:14px 24px;border-radius:4px;text-decoration:none">Pedir uma cobertura para o meu clube</a><br><small>Resposta no próprio dia · sem compromisso</small></p>''',
         dica='Fotografar o placard no apito final dá o resultado oficial e os pontos de cada atleta numa só imagem, pronto para o post e para o arquivo do clube.',
         veredito='Derrota curta em casa. Os lances em vídeo saem esta semana nas redes da Usina.',
         links=[('Cobertura do CD José Régio', '/cdjregio/'), ('Do rádio ao pavilhão: 30 anos de jornalismo desportivo', '/blog/jornalismo-desportivo-basquetebol-portugal/'), ('Pedir orçamento', '/#contacto')]),
    dict(slug='jornalismo-desportivo-basquetebol-portugal', cat='cases', date='2026-11-22',
         title='Do rádio ao pavilhão: 30 anos de jornalismo desportivo, agora no basquetebol em Portugal',
         desc='Desde 1997 que Freire Neto faz jornalismo desportivo. Desde 2025, a Usina Vídeos produz highlights, entrevistas e coberturas de jogos e atletas de basquetebol em Portugal.',
         img='/img/blog/basket-regio-matchball.jpg', img_cap='Atletas do CD José Régio e do MatchBall Showcase, em Vila do Conde · foto Freire Neto / Usina Vídeos',
         lead='Quase 30 anos depois do primeiro microfone, a paixão é a mesma: contar o desporto de perto. Agora, nos pavilhões de Portugal.',
         body='''<p>Freire Neto começou no jornalismo desportivo em 1997. Desde então, fez vídeos e programas de rádio e televisão desportivos em todo o Nordeste e em vários estados do Brasil, sempre com o mesmo método: estar no local, conhecer as pessoas e contar a história completa, não só o resultado.</p>
<h2>Do Brasil aos pavilhões de Portugal</h2>
<p>Desde 2025, a Usina Vídeos produz highlights e conteúdos de jogos e atletas de basquetebol em Portugal. Acompanhamos o CD José Régio, em Vila do Conde, e trabalhamos com a MatchBall em vídeos de atletas: jogadas, entrevistas e perfis para redes sociais e para recrutamento.</p>
<figure><img src="/img/blog/basket-regio-capa.jpg" alt="Lance livre num jogo do CD José Régio" width="1512" height="851" loading="lazy" style="width:100%;height:auto;border-radius:4px"><figcaption>Lance livre num jogo do CD José Régio, em Vila do Conde.</figcaption></figure>
<figure><img src="/img/blog/basket-matchball-povoa.jpg" alt="Atleta da MatchBall ao serviço do CD Póvoa num lance livre" width="1600" height="1200" loading="lazy" style="width:100%;height:auto;border-radius:4px"><figcaption>Atleta acompanhada pela MatchBall, ao serviço do CD Póvoa.</figcaption></figure>
<figure><img src="/img/blog/basket-regio-seniores.jpg" alt="Lançamento num jogo da equipa sénior do CD José Régio" width="1120" height="1400" loading="lazy" style="width:100%;height:auto;border-radius:4px"><figcaption>Equipa sénior do CD José Régio em jogo, em Vila do Conde.</figcaption></figure>
<figure><img src="/img/blog/basket-regio-lance-livre.jpg" alt="Lance livre da equipa sénior do CD José Régio no pavilhão de Vila do Conde" width="1800" height="1013" loading="lazy" style="width:100%;height:auto;border-radius:4px"><figcaption>Lance livre no Pavilhão Desportos de Vila do Conde.</figcaption></figure>
<figure><img src="/img/blog/basket-regio-lancamento.jpg" alt="Lançamento de um atleta sénior do CD José Régio em Vila do Conde" width="1800" height="1013" loading="lazy" style="width:100%;height:auto;border-radius:4px"><figcaption>Lançamento na zona pintada, equipa sénior do CD José Régio.</figcaption></figure>
<figure><img src="/img/blog/basket-regio-ressalto.jpg" alt="Luta pelo ressalto num jogo da equipa sénior do CD José Régio" width="1800" height="1365" loading="lazy" style="width:100%;height:auto;border-radius:4px"><figcaption>Luta pelo ressalto, em Vila do Conde.</figcaption></figure>
<figure><img src="/img/blog/basket-regio-bola-ao-ar.jpg" alt="Bola ao ar no início de um jogo da equipa sénior do CD José Régio" width="1800" height="1434" loading="lazy" style="width:100%;height:auto;border-radius:4px"><figcaption>Bola ao ar: o arranque de mais um jogo em Vila do Conde.</figcaption></figure>
<figure><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px"><img src="/img/blog/basket-afundanco-1.jpg" alt="Afundanço num jogo no pavilhão de Vila do Conde (1 de 3)" width="900" height="1596" loading="lazy" style="width:100%;height:100%;object-fit:cover;border-radius:4px"><img src="/img/blog/basket-afundanco-2.jpg" alt="Afundanço num jogo no pavilhão de Vila do Conde (2 de 3)" width="900" height="1564" loading="lazy" style="width:100%;height:100%;object-fit:cover;border-radius:4px"><img src="/img/blog/basket-afundanco-3.jpg" alt="Afundanço num jogo no pavilhão de Vila do Conde (3 de 3)" width="900" height="1431" loading="lazy" style="width:100%;height:100%;object-fit:cover;border-radius:4px"></div><figcaption>Afundanço em sequência, frames de vídeo da Usina Vídeos em Vila do Conde.</figcaption></figure>
<h2>Veja o nosso trabalho em vídeo</h2>
<p>Highlights que produzimos para o CD José Régio, publicados no canal Dicas do Freire no YouTube.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px"><figure style="margin:0"><div style="position:relative;aspect-ratio:16/9;border-radius:4px;overflow:hidden;background:#111"><iframe src="https://www.youtube-nocookie.com/embed/W928uxPDX6U?rel=0" title="CDJ Régio 78–74 Beira-Mar · afundanços e o 3.º lugar" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div><figcaption>CDJ Régio 78–74 Beira-Mar · afundanços e o 3.º lugar</figcaption></figure><figure style="margin:0"><div style="position:relative;aspect-ratio:16/9;border-radius:4px;overflow:hidden;background:#111"><iframe src="https://www.youtube-nocookie.com/embed/YHqB45YwLjc?rel=0" title="Vitória sobre o Benfica OA (75–73) · apuramento para a 2.ª fase" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div><figcaption>Vitória sobre o Benfica OA (75–73) · apuramento para a 2.ª fase</figcaption></figure><figure style="margin:0"><div style="position:relative;aspect-ratio:16/9;border-radius:4px;overflow:hidden;background:#111"><iframe src="https://www.youtube-nocookie.com/embed/wd4Ms8ICggc?rel=0" title="CDJ Régio × GDB Leça · melhores momentos" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div><figcaption>CDJ Régio × GDB Leça · melhores momentos</figcaption></figure><figure style="margin:0"><div style="position:relative;aspect-ratio:16/9;border-radius:4px;overflow:hidden;background:#111"><iframe src="https://www.youtube-nocookie.com/embed/0zziUdQ3Mw0?rel=0" title="CD José Régio 63–81 CPN · Nacional 1.ª Divisão Feminina" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div><figcaption>CD José Régio 63–81 CPN · Nacional 1.ª Divisão Feminina</figcaption></figure></div>
<h3>No Instagram da @usina.videos</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px"><iframe src="https://www.instagram.com/reel/DZQThO5Mv3i/embed" title="Reel 1 da Usina Vídeos no Instagram" loading="lazy" allowtransparency="true" style="width:100%;height:600px;border:1px solid #ddd;border-radius:8px;background:#fff"></iframe><iframe src="https://www.instagram.com/reel/DYcSE3jIUBG/embed" title="Reel 2 da Usina Vídeos no Instagram" loading="lazy" allowtransparency="true" style="width:100%;height:600px;border:1px solid #ddd;border-radius:8px;background:#fff"></iframe><iframe src="https://www.instagram.com/reel/DVw5dy2iGru/embed" title="Reel 3 da Usina Vídeos no Instagram" loading="lazy" allowtransparency="true" style="width:100%;height:600px;border:1px solid #ddd;border-radius:8px;background:#fff"></iframe><iframe src="https://www.instagram.com/reel/DVlxB39iEmX/embed" title="Reel 4 da Usina Vídeos no Instagram" loading="lazy" allowtransparency="true" style="width:100%;height:600px;border:1px solid #ddd;border-radius:8px;background:#fff"></iframe><iframe src="https://www.instagram.com/reel/DUjJsvbiHoq/embed" title="Reel 5 da Usina Vídeos no Instagram" loading="lazy" allowtransparency="true" style="width:100%;height:600px;border:1px solid #ddd;border-radius:8px;background:#fff"></iframe></div>
<p><a href="https://www.youtube.com/@DicasdoFreire?sub_confirmation=1" target="_blank" rel="noopener">Subscrever o canal Dicas do Freire no YouTube</a> · <a href="https://www.instagram.com/usina.videos/" target="_blank" rel="noopener">Seguir @usina.videos no Instagram</a></p>
<h2>O que fazemos para clubes e atletas</h2>
<ul><li><b>Highlights de jogos</b>, prontos para Instagram, TikTok e YouTube.</li>
<li><b>Perfis de atleta</b> em vídeo, com as melhores jogadas e entrevista, para mostrar a clubes, agentes e patrocinadores.</li>
<li><b>Coberturas e transmissões</b> de jogos, torneios e campeonatos.</li>
<li><b>Conteúdo para patrocinadores</b>: o clube ganha visibilidade e o parceiro vê o retorno.</li></ul>
<h2>Vamos falar?</h2>
<p>Gostava de ter um conteúdo profissional dos seus atletas, jogos ou campeonatos? Marque uma conversa sem compromisso e discuta as suas ideias e necessidades com o Freire Neto. Em quase 30 anos de mercado, com muitas inovações e aprendizagens, a equipa da Usina Vídeos pode ajudar o seu clube ou a sua carreira a ganhar mercado, conquistar parceiros e gerar resultados.</p>
<p><a href="https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20li%20o%20artigo%20sobre%20o%20basquetebol%20e%20gostava%20de%20marcar%20uma%20conversa." target="_blank" rel="noopener" style="display:inline-block;background:#E5AE29;color:#211E1F;font-weight:700;padding:14px 24px;border-radius:4px;text-decoration:none">Marcar conversa com o Freire Neto</a><br><small>Resposta no próprio dia · sem compromisso</small></p>
<p><b>Atitude fala sempre mais alto.</b></p>''',
         dica='Um bom highlight não precisa de ser longo: 30 a 60 segundos com as melhores jogadas, nome e número do atleta bem visíveis, e o vídeo na vertical para as redes.',
         veredito='Jornalismo desportivo com quase 30 anos de estrada, agora ao serviço de clubes e atletas de basquetebol em Portugal.',
         links=[('Cobertura do CD José Régio', '/cdjregio/'), ('Galeria de basquetebol', '/portefolio/#basquetebol'), ('Pedir orçamento', '/#contacto')]),
    dict(slug='oe2027-habitacao-mais-valias-comissao-amortizacao-garantia-rendas', cat='mercados', date='2026-11-20',
         title='OE2027: o que muda para quem vende, compra e arrenda casa',
         desc='Isenção de mais-valias na venda de segundas casas até 300 mil euros, fim da comissão de amortização antecipada e garantia pública para senhorios: as medidas para a habitação aprovadas na especialidade do Orçamento do Estado para 2027.',
         img='/img/blog/oe2027-habitacao-mais-valias.jpg', img_cap='Orçamento do Estado 2027 e habitação · arte Usina Vídeos para a Cordial Level',
         lead='Nas votações na especialidade do Orçamento do Estado para 2027 passaram medidas que mexem com proprietários, compradores, inquilinos e senhorios. Explicamos as que mais contam, e o que ainda falta.',
         body='''<p>Entre 18 e 19 de novembro, o Parlamento votou centenas de propostas de alteração ao Orçamento do Estado para 2027 (OE2027). Na habitação, a maioria foi chumbada, mas passaram medidas com impacto direto em quem tem casa para vender, crédito para pagar ou casa para arrendar. <b>Atualização a 3 de dezembro:</b> o Orçamento foi aprovado na votação final global a 24 de novembro, com os votos a favor do PSD e do CDS-PP e a abstenção do PS e do JPP. Falta a promulgação e, em algumas medidas, a regulamentação.</p>
<h2>1. Vender a segunda casa sem pagar mais-valias (até 300 mil euros)</h2>
<p>Foi aprovada uma proposta do PS que <b>isenta de IRS as mais-valias</b> na venda de segundas habitações, casas vazias ou outros imóveis que não sejam a habitação própria e permanente do vendedor. A condição: a casa tem de ir para a <b>habitação própria e permanente do comprador</b> ou para <b>arrendamento acessível</b>.</p>
<ul><li><b>Vendas até 300 000 €:</b> isenção total das mais-valias.</li>
<li><b>Vendas entre 300 000 € e 500 000 €:</b> só 25% da mais-valia conta para IRS.</li>
<li><b>Prazo:</b> regime excecional de 1 de janeiro de 2027 a 31 de dezembro de 2029.</li>
<li><b>Amortização do crédito:</b> a proposta recupera também a isenção quando o dinheiro da venda serve para amortizar o crédito à habitação própria e permanente, em determinadas condições.</li></ul>
<p>A proposta passou com o voto a favor do Chega e os votos contra do PSD, CDS-PP, PCP e BE. O objetivo declarado é pôr no mercado casas que hoje estão paradas.</p>
<h2>2. Amortizar o crédito à habitação sem comissão</h2>
<p>Foi aprovada a proposta da AD que <b>suspende em 2027 a comissão de reembolso antecipado</b> nos créditos à habitação com taxa variável. Passou também a proposta do PS que <b>elimina essa comissão de forma permanente</b> nos períodos de taxa variável, incluindo os contratos de taxa mista enquanto estiverem em taxa variável. A medida não abrange os contratos de taxa fixa nem o período fixo da taxa mista.</p>
<h2>3. Garantia pública para senhorios</h2>
<p>Por proposta do PS, o Governo fica obrigado a criar, durante 2027, a <b>Garantia Pública de Segurança no Arrendamento Habitacional</b>, a que podem aderir os senhorios que pratiquem rendas acessíveis. O objetivo é reduzir o risco de falta de pagamento e facilitar o acesso ao arrendamento. As regras ainda vão ser definidas pelo Governo.</p>
<h2>4. Jovens até 35 anos: garantia pública também para construir</h2>
<p>Uma proposta do PSD e do CDS-PP alarga a garantia pública do crédito à habitação à <b>construção da primeira habitação própria e permanente</b> de jovens até aos 35 anos: financiamento até 100% do terreno e da obra, incluindo construção modular e pré-fabricada, <b>isenção de IMT na compra do terreno</b> e três anos de carência de capital e juros. A garantia pública na compra da primeira casa mantém-se em 2027, e a isenção de IMT para jovens sobe para imóveis até 338 141 euros.</p>
<h2>5. Outras medidas aprovadas</h2>
<p>Segundo o balanço do jornal Público, passaram ainda medidas de apoio a profissionais essenciais (saúde, ensino, segurança e proteção civil), apoio à renda para pensionistas com rendimentos reduzidos, apoio a pessoas em situação de sem-abrigo, o alargamento do Porta 65+ às vítimas de violência doméstica e regras sobre a gestão e a transferência de imóveis públicos para os municípios.</p>
<h2>O que isto pode significar no Grande Porto</h2>
<p>Quem tem uma segunda casa, uma casa herdada ou um apartamento vazio passa a ter uma janela de três anos para vender com menos imposto, desde que o comprador vá morar na casa ou a arrende a preço acessível. Na prática, o valor de venda passa a contar mais do que nunca: abaixo dos 300 mil euros a isenção é total.</p>
<p>Cada caso é diferente. Antes de decidir, fale com um contabilista ou consultor fiscal: este artigo é informativo e não substitui aconselhamento fiscal ou jurídico.</p>
<p><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=oe2027" style="display:inline-block;background:#D4B562;color:#12284B;font-weight:700;padding:14px 24px;border-radius:999px;text-decoration:none">Saber quanto vale a minha casa</a></p>
<p style="font-size:.9em;color:#666">Fontes: <a href="https://eco.sapo.pt/2026/11/19/parlamento-aprova-isencao-de-mais-valias-ate-300-mil-euros-para-por-casas-no-mercado/" target="_blank" rel="noopener">ECO</a>, <a href="https://observador.pt/2026/11/19/isencao-de-mais-valia-nas-vendas-de-segundas-casas-ate-300-mil-euros-ou-na-amortizacao-do-credito-a-habitacao-conforme-proposto-pelo-ps/" target="_blank" rel="noopener">Observador</a>, <a href="https://rr.pt/noticia/politica/2026/11/18/oe2027-aprovada-a-suspensao-da-comissao-de-reembolso-antecipado-de-creditos-a-habitacao/494182/" target="_blank" rel="noopener">Renascença</a>, <a href="https://executivedigest.sapo.pt/oe2027-governo-obrigado-a-criar-garantia-publica-para-pagamento-de-rendas-proposta-pelo-ps/" target="_blank" rel="noopener">Executive Digest/Lusa</a>, <a href="https://www.dn.pt/pol%C3%ADtica/oe2027-psd-critica-ps-por-rejeio-de-artigo-essencial-gesto-oramental" target="_blank" rel="noopener">DN</a> e Público. Votação final: <a href="https://www.rtp.pt/noticias/politica/proposta-de-orcamento-do-estado-para-2027-aprovada-em-votacao-final-global_e1781227" target="_blank" rel="noopener">RTP</a>. Autoconstrução: <a href="https://www.doutorfinancas.pt/?p=219699" target="_blank" rel="noopener">Doutor Finanças</a>. IMT jovem: <a href="https://dinheirovivo.dn.pt/economia/oe2027-confirma-poltica-de-habitao-do-governo-mesmo-com-quebra-de-receitas-de-imi-e-imt" target="_blank" rel="noopener">Dinheiro Vivo</a>.</p>''',
         dica='Tem uma segunda casa abaixo dos 300 mil euros? Antes de decidir, peça uma avaliação: o valor de venda pode fazer a diferença entre isenção total e imposto.',
         veredito='Orçamento aprovado a 24 de novembro. Falta a promulgação e, em algumas medidas, a regulamentação: vale a pena preparar já a venda ou a compra.',
         cta='''<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">
<div><b>Pensa vender, comprar ou arrendar? Fale connosco!</b>
<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, ajudam a perceber o valor do seu imóvel e acompanham cada processo do primeiro contacto à escritura.</p>
<div class="clr"><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=oe2027">Pedir avaliação</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20artigo%20sobre%20o%20OE2027%20e%20a%20habita%C3%A7%C3%A3o%20e%20gostava%20de%20falar%20sobre%20o%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Casemiro · WhatsApp 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20li%20o%20artigo%20sobre%20o%20OE2027%20e%20a%20habita%C3%A7%C3%A3o%20e%20gostava%20de%20falar%20sobre%20o%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Francisco · 912 706 395</a></div>
<small>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>''',
         links=[('Pedir a avaliação', '/cordiallevel/avaliacao/'), ('Ver os imóveis da Cordial Level', '/cordiallevel/'), ('Canal da Cordial Level no YouTube', 'https://www.youtube.com/@CordialLevelPT')]),
    dict(slug='quanto-vale-a-sua-casa-avaliacao-cordial-level', cat='mercados', date='2026-11-15',
         title='Quanto vale a sua casa? Porque um valor de portal não é uma avaliação',
         desc='A Cordial Level lança a avaliação de imóveis gratuita no Porto, Matosinhos, Leça da Palmeira, Maia, Gaia e Vila do Conde: comparação com vendas reais, visita ao imóvel e pedido em dois minutos por WhatsApp.',
         img='/img/blog/avaliacao-cordial-level.jpg', img_cap='Avaliação de imóveis Cordial Level · arte Usina Vídeos',
         lead='Quem pensa vender casa começa quase sempre pela mesma pergunta: quanto vale? A resposta certa não está num simulador.',
         body='''<p>A <b>Cordial Level</b> (CENTURY 21 Arquitectos) abriu uma página própria para os proprietários do <b>Porto, Matosinhos, Leça da Palmeira, Maia, Gaia e Vila do Conde</b> pedirem a avaliação de mercado do seu imóvel. É gratuita, sem compromisso, e o pedido segue em dois minutos por WhatsApp, diretamente para os consultores.</p>
<p><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=avaliacao" style="display:inline-block;background:#D4B562;color:#12284B;font-weight:700;padding:14px 24px;border-radius:999px;text-decoration:none">Pedir a avaliação da minha casa</a></p>
<h2>Uma casa são três casas</h2>
<p>No Panorama Imobiliário PT, o consultor <b>Francisco Medeiros</b> explicou a ideia com uma imagem simples: há a casa onde o proprietário vive, com os seus móveis e a sua história; a casa que é preparada para fotografia e vídeo; e a casa que o comprador vai ver. São três olhares diferentes, e o preço tem de falar com o último.</p>
<figure class="bf"><a href="https://www.youtube.com/watch?v=7SPYD5xZ5Hg&amp;t=992s" target="_blank" rel="noopener"><img src="/cordiallevel/img/panorama-credito-jovem-2027.jpg" alt="Francisco Medeiros no Panorama Imobiliário PT" width="960" height="540" loading="lazy"></a><figcaption>Francisco Medeiros no Panorama Imobiliário PT #3 · ver a partir dos 16:32</figcaption></figure>
<h2>Porque o simulador não chega</h2>
<ul><li><b>Usa preços pedidos, não preços de venda.</b> Um anúncio igual ao seu no mesmo prédio pode estar à venda há dois anos, porque o mercado não paga esse valor.</li>
<li><b>Não vê o imóvel.</b> Obras, exposição solar, vistas e estado do prédio mudam o valor, e só uma visita os mostra.</li>
<li><b>Não diz como vender.</b> O valor certo vem acompanhado de um plano: preparação, fotografia, vídeo e divulgação.</li></ul>
<p>Na avaliação da Cordial Level, o imóvel é comparado com vendas reais na zona e o consultor usa também os métodos do rendimento e do custo, antes de afinar o valor ao que só a visita revela.</p>
<h2>Como funciona</h2>
<ol><li><b>Faz o pedido</b> na <a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=avaliacao">página de avaliação</a>: zona, tipo de imóvel e quando pensa vender.</li>
<li><b>O consultor marca a visita</b> consigo, à hora que lhe der jeito.</li>
<li><b>Recebe o valor de mercado</b> e, se quiser vender, o plano para o fazer. Não fica obrigado a nada.</li></ol>
<h2>E se decidir vender</h2>
<p>Os imóveis da Cordial Level são apresentados com produção da Usina Vídeos: vídeo-reportagem, fotografia, drone e uma página própria. Veja os exemplos do <a href="/cordiallevel/perafita/">T2 em Perafita</a>, do <a href="/cordiallevel/t3leca/">T3 em Leça da Palmeira</a> e da <a href="/cordiallevel/casaraofoz/">moradia na Foz do Douro</a>.</p>''',
         dica='Antes de pôr a casa à venda, peça uma avaliação com visita. Começar com o preço certo poupa meses de anúncio parado e descidas de preço.',
         veredito='Um proprietário informado decide melhor. Uma avaliação gratuita e sem compromisso é o primeiro passo certo.',
         cta='''<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">
<div><b>Quer saber quanto vale a sua casa? Fale connosco!</b>
<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, fazem a avaliação e acompanham cada processo do primeiro contacto à escritura.</p>
<div class="clr"><a href="/cordiallevel/avaliacao/?utm_source=blog&amp;utm_campaign=avaliacao">Pedir avaliação</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20artigo%20sobre%20avalia%C3%A7%C3%A3o%20e%20gostava%20de%20saber%20quanto%20vale%20o%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Casemiro · WhatsApp 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20li%20o%20artigo%20sobre%20avalia%C3%A7%C3%A3o%20e%20gostava%20de%20saber%20quanto%20vale%20o%20meu%20im%C3%B3vel." target="_blank" rel="noopener">Francisco · 912 706 395</a></div>
<small>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>''',
         links=[('Pedir a avaliação', '/cordiallevel/avaliacao/'), ('Ver o Panorama Imobiliário PT #3', 'https://youtu.be/7SPYD5xZ5Hg'), ('Ver a Cordial Level', '/cordiallevel/')]),
    dict(slug='casas-mais-caras-que-rendimentos-portugal-eurostat', cat='mercados', date='2026-11-10',
         title='Casas 60,8% mais caras face aos rendimentos: o que o dado do Eurostat significa para quem compra e para quem vende',
         desc='Entre 2015 e 2025, o rácio entre o preço das casas e os rendimentos subiu 60,8% em Portugal, a maior subida da UE (média: 6,8%). O comentário do Panorama Imobiliário.',
         img='/img/blog/racio-casas-rendimentos.jpg', img_cap='Leça da Palmeira, Matosinhos · drone Usina Vídeos',
         lead='Em dez anos, as casas em Portugal ficaram muito mais caras do que os salários conseguiram acompanhar. Segundo o Eurostat, nenhum outro país da União Europeia viu essa distância crescer tanto.',
         body='''<p>Os dados foram divulgados a 9 de novembro pelo <b>Eurostat</b>. O indicador compara a evolução do preço das casas com a do rendimento disponível das famílias por pessoa. Entre <b>2015 e 2025</b>, esse rácio subiu <b>60,8% em Portugal</b>. Na média da União Europeia, a subida foi de <b>6,8%</b>, quase nove vezes menos.</p>
<h2>Portugal à frente de todos</h2>
<figure class="bf" style="background:#fff;border:1px solid #E3DED6;border-radius:16px;padding:16px"><svg viewBox="0 0 520 380" width="100%" role="img" aria-label="Variação do rácio entre preço das casas e rendimentos, 2015 a 2025, Eurostat" style="font-family:Mulish,system-ui,sans-serif;max-width:620px;display:block;margin:0 auto"><line x1="250" y1="4" x2="250" y2="374" stroke="#A9A3A0"/><text x="240" y="31" text-anchor="end" font-size="19" font-weight="800" fill="#3B3634">Portugal</text><text x="434.3" y="31" font-size="19" font-weight="800" fill="#3B3634">+60,8%</text><rect x="250.0" y="12" width="176.3" height="26" rx="4" fill="#B8962E"/><text x="240" y="71" text-anchor="end" font-size="19" font-weight="400" fill="#3B3634">Países Baixos</text><text x="357.5" y="71" font-size="19" font-weight="800" fill="#3B3634">+34,3%</text><rect x="250.0" y="52" width="99.5" height="26" rx="4" fill="#8FA3BF"/><text x="240" y="111" text-anchor="end" font-size="19" font-weight="400" fill="#3B3634">Hungria</text><text x="334.9" y="111" font-size="19" font-weight="800" fill="#3B3634">+26,5%</text><rect x="250.0" y="92" width="76.8" height="26" rx="4" fill="#8FA3BF"/><text x="240" y="151" text-anchor="end" font-size="19" font-weight="400" fill="#3B3634">Chéquia</text><text x="332.8" y="151" font-size="19" font-weight="800" fill="#3B3634">+25,8%</text><rect x="250.0" y="132" width="74.8" height="26" rx="4" fill="#8FA3BF"/><text x="240" y="191" text-anchor="end" font-size="19" font-weight="400" fill="#3B3634">Espanha</text><text x="329.1" y="191" font-size="19" font-weight="800" fill="#3B3634">+24,5%</text><rect x="250.0" y="172" width="71.0" height="26" rx="4" fill="#8FA3BF"/><text x="240" y="231" text-anchor="end" font-size="19" font-weight="800" fill="#3B3634">Média UE-27</text><text x="277.7" y="231" font-size="19" font-weight="800" fill="#3B3634">+6,8%</text><rect x="250.0" y="212" width="19.7" height="26" rx="4" fill="#1B3A6B"/><text x="260" y="271" font-size="19" fill="#3B3634">Bulgária</text><text x="195.0" y="271" text-anchor="end" font-size="19" font-weight="800" fill="#3B3634">−16,2%</text><rect x="203.0" y="252" width="47.0" height="26" rx="4" fill="#C9D2DE"/><text x="260" y="311" font-size="19" fill="#3B3634">Finlândia</text><text x="168.9" y="311" text-anchor="end" font-size="19" font-weight="800" fill="#3B3634">−25,2%</text><rect x="176.9" y="292" width="73.1" height="26" rx="4" fill="#C9D2DE"/><text x="260" y="351" font-size="19" fill="#3B3634">Roménia</text><text x="117.9" y="351" text-anchor="end" font-size="19" font-weight="800" fill="#3B3634">−42,8%</text><rect x="125.9" y="332" width="124.1" height="26" rx="4" fill="#C9D2DE"/></svg><figcaption>Variação do rácio entre o preço das casas e o rendimento das famílias, 2015–2025 · Eurostat</figcaption></figure>
<p>O rácio subiu em 17 países e desceu em 10. Atrás de Portugal ficam os Países Baixos (+34,3%), a Hungria (+26,5%), a Chéquia (+25,8%) e Espanha (+24,5%). No sentido contrário, a Roménia (−42,8%), a Finlândia (−25,2%) e a Bulgária (−16,2%) viram os rendimentos crescer mais depressa do que as casas.</p>
<h2>2025: o fosso voltou a abrir</h2>
<p>Depois de um ligeiro alívio em 2024 (−0,5%), o rácio português voltou a subir <b>12,1% em 2025</b>, contra 1,9% na média europeia. Face à média histórica desde 2000, Portugal está quase <b>37% acima</b>; a UE está praticamente na média.</p>
<table class="bt"><thead><tr><th>Indicador</th><th>Portugal</th><th>UE-27</th></tr></thead><tbody>
<tr><td>Variação 2015–2025</td><td>+60,8%</td><td>+6,8%</td></tr>
<tr><td>Variação em 2025</td><td>+12,1%</td><td>+1,9%</td></tr>
<tr><td>Face à média histórica (desde 2000)</td><td>≈ +37%</td><td>≈ 0%</td></tr></tbody></table>
<h2>O que o número diz, e o que não diz</h2>
<p>O próprio Eurostat avisa: este indicador mostra a <b>evolução</b>, não onde as casas são mais caras. Para medir o esforço real de comprar casa é preciso olhar também para os anos de rendimento necessários, as taxas de juro, as condições do crédito e o peso da habitação no orçamento das famílias.</p>
<h2>O comentário do Panorama Imobiliário</h2>
<p><b>Para quem compra</b>, o dado confirma o que se sente nas visitas: o salário de hoje compra menos casa do que há dez anos. Daí a importância de olhar para além do centro, para zonas bem servidas por transportes como Matosinhos, Perafita ou a Maia, e de aproveitar os apoios em vigor, como a garantia pública para jovens até 35 anos.</p>
<p><b>Para quem vende</b>, o aviso é o contrário: com o orçamento das famílias no limite, o comprador compara tudo. Preço ajustado ao mercado e uma apresentação que mostre o imóvel como ele é (fotografia, vídeo, visita 3D) fazem a diferença entre vender em semanas ou ficar meses à espera.</p>
<h2>Cordial Level Shopping: três imóveis até 350 000 €</h2>
<table class="bt"><thead><tr><th>Imóvel</th><th>Área útil</th><th>Preço</th></tr></thead><tbody>
<tr><td><a href="/cordiallevel/perafita/">T2 remodelado com garagem e arrumos, Perafita</a></td><td>83 m²</td><td>258 000 €</td></tr>
<tr><td><a href="/cordiallevel/cedofeita/">T1 duplex quase novo, Cedofeita, Porto</a></td><td>59 m²</td><td>289 000 €</td></tr>
<tr><td><a href="/cordiallevel/anteroquental/">T2 remodelado na Antero de Quental, Porto</a></td><td>77,30 m²</td><td>349 000 €</td></tr></tbody></table>
<p class="cap">Preços e disponibilidade sujeitos a confirmação · Cordial Level | CENTURY 21 Arquitectos · AMI 11414</p>
<p>O tema é o ponto de partida do próximo episódio do podcast <b>Panorama Imobiliário PT</b>.</p>
<p class="cap">Fontes: <a href="https://ec.europa.eu/eurostat/databrowser/view/tipsho60/default/table" target="_blank" rel="noopener">Eurostat, rácio preço da habitação/rendimento</a> · <a href="https://observador.pt/2026/11/09/racio-entre-precos-das-casas-e-rendimentos-sobe-mais-de-60-em-portugal-numa-decada/" target="_blank" rel="noopener">Observador/Lusa, 9 nov. 2026</a> · <a href="https://executivedigest.sapo.pt/casas-ficaram-muito-mais-caras-face-aos-rendimentos-portugal-regista-aumento-quase-nove-vezes-superior-a-media-da-ue/" target="_blank" rel="noopener">Executive Digest, 9 nov. 2026</a> · <a href="https://sicnoticias.pt/economia/2026-11-09-racio-entre-preco-das-casas-e-rendimentos-subiu-mais-de-60-em-portugal-na-ultima-decada-7cd14f0f" target="_blank" rel="noopener">SIC Notícias</a>.</p>''',
         dica='Antes de procurar casa, faça a conta ao contrário: parta da prestação que cabe no seu orçamento e só depois defina o preço máximo. Uma simulação de crédito leva minutos e evita visitas a casas fora do alcance.',
         veredito='O número é duro, mas não é o fim da linha: com o preço certo, a zona certa e o crédito bem preparado, continua a haver bons negócios para quem compra e para quem vende.',
         cta='''<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">
<div><b>Quer saber quanto pode comprar, ou quanto vale o seu imóvel hoje? Fale connosco!</b>
<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, ajudam a preparar o crédito, a avaliação e a venda, do primeiro contacto à escritura.</p>
<div class="clr"><a href="/cordiallevel/">Ver a Cordial Level</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20Panorama%20Imobili%C3%A1rio%20sobre%20o%20pre%C3%A7o%20das%20casas%20e%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es." target="_blank" rel="noopener">Casemiro · 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20li%20o%20Panorama%20Imobili%C3%A1rio%20sobre%20o%20pre%C3%A7o%20das%20casas%20e%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es." target="_blank" rel="noopener">Francisco · 912 706 395</a></div>
<small>Chamada para a rede móvel nacional · Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>''',
         links=[('Ver os imóveis da Cordial Level', '/cordiallevel/'), ('Episódios no YouTube', 'https://www.youtube.com/@CordialLevelPT')]),
    dict(slug='do-papel-a-tela-foz-do-douro', cat='bastidores', date='2026-11-09',
         title='Do papel à tela: um voo pela Foz do Douro',
         desc='Drone e câmara na mão pela Foz do Douro, dos molhes ao Jardim do Passeio Alegre: o novo filme de bastidores da Usina Vídeos, com Freire Neto e Sandra Freire.',
         img='/img/blog/foz-do-papel-a-tela.jpg', img_cap='Foz do Douro vista de cima · drone Usina Vídeos',
         lead='Quando o Douro encontra o Atlântico, o cenário fala por si. Fomos à Foz com o drone e a câmara para mostrar como a Usina transforma um guião em imagem.',
         body='''<p>Nesta gravação na <b>Foz do Douro</b>, no Porto, <b>Freire Neto</b> e <b>Sandra Freire</b> captaram cada detalhe: os molhes e o farol, a marginal entre palmeiras, a Fortaleza de São João da Foz e o <b>Jardim do Passeio Alegre</b> com as cores do outono.</p>
<figure class="bf"><video controls playsinline preload="none" poster="/img/blog/foz-do-papel-a-tela.jpg" style="width:100%;border-radius:16px;background:#000;aspect-ratio:16/9"><source src="/media/foz-do-papel-a-tela.mp4" type="video/mp4"></video><figcaption>Do papel à tela · Foz do Douro, Porto · produção e edição Usina Vídeos</figcaption></figure>
<h2>Décadas de história, a mesma vontade</h2>
<p>Desde 1997, acompanhámos a passagem do jornal para a era das redes sociais. O que nos move continua igual: contar boas histórias, gerar impacto real e entregar soluções completas em jornalismo, marketing e comunicação.</p>
<h2>Como foi feito</h2>
<ul><li><b>Drone</b> (DJI Mini 4 Pro) sobre os molhes, a marginal e o rio.</li>
<li><b>Câmara em terra</b>, com planos de pormenor no paredão e no jardim.</li>
<li><b>Edição e música</b> pensadas para Reels, YouTube e site, num só filme.</li></ul>
<p>É o mesmo método que usamos nas vídeo-reportagens de imóveis, como o <a href="/t4coral/">Condomínio Coral, na Foz</a>, e nos trabalhos para a <a href="/cordiallevel/">Cordial Level</a>.</p>
<p><a href="https://youtu.be/_DmRtHWTy2k" target="_blank" rel="noopener">Veja o filme no YouTube, no canal Dicas do Freire ↗</a> · <a href="https://www.instagram.com/reel/Deu9izSoAB6/" target="_blank" rel="noopener">e no Instagram do @neofreireportugal ↗</a></p>''',
         dica='Grave a sua zona com luz de manhã cedo ou ao fim da tarde: o céu e o rio ficam com mais cor e menos reflexos.',
         veredito='Um lugar bem filmado vende-se sozinho. É isso que fazemos por imóveis, marcas e cidades.',
         links=[('Ver o filme no YouTube (Dicas do Freire)', 'https://youtu.be/_DmRtHWTy2k'), ('Pedir um orçamento por WhatsApp', WA), ('Ver o canal Dicas do Freire', 'https://www.youtube.com/@DicasdoFreire')]),
    dict(slug='cordial-level-nas-lives-motores-e-acao', cat='cases', date='2026-11-07',
         title='Cordial Level estreia-se nas lives do Motores e Ação',
         desc='A partir de agora, a Cordial Level é exibida e divulgada nas lives do Motores e Ação. A estreia foi na sexta-feira, 6 de novembro, com Freire Neto.',
         img='/img/blog/merchan-cordial-mea.jpg', img_cap='Merchan da Cordial Level na live SEXTOU do Motores e Ação · Usina Vídeos',
         lead='Quem pensa em morar ou investir em Portugal passa a encontrar a Cordial Level todas as semanas nas lives do Motores e Ação, um canal com mais de 20 anos.',
         body='''<p>A estreia foi na <b>sexta-feira, 6 de novembro</b>, na live <b>SEXTOU</b> do Motores e Ação, com <b>Freire Neto</b> e Edward Sousa. A meio da conversa sobre o mercado automóvel, entrou o novo parceiro do canal: a <b>Cordial Level</b>, equipa dos consultores <b>Casemiro Ramos</b> e <b>Francisco Medeiros</b>, da CENTURY 21 Arquitectos.</p>
<figure class="bf"><video controls playsinline preload="none" poster="/img/blog/merchan-cordial-mea.jpg" style="width:100%;border-radius:16px;background:#000;aspect-ratio:16/9"><source src="/cordiallevel/media/merchan-mea-16x9.mp4" type="video/mp4"></video><figcaption>Morar ou investir em Portugal: o merchan da Cordial Level na live SEXTOU · edição Usina Vídeos</figcaption></figure>
<h2>"Eu vivi isso na pele"</h2>
<p>Freire Neto mudou-se do Brasil para Portugal em 2023 e conhece as dúvidas de quem chega: onde procurar casa, em quem confiar, que freguesia ou zona escolher. É essa experiência que leva para a recomendação: para morar, arrendar, comprar ou investir, a Cordial Level acompanha o processo do primeiro contacto à escritura.</p>
<h2>Um canal com mais de 20 anos</h2>
<p>O <b>Motores e Ação</b> atua no mercado brasileiro desde 2002 e, desde 2023, produz também conteúdos em Portugal. Tem mais de 110 mil inscritos no YouTube e lives semanais com notícias, lançamentos e ofertas. É uma audiência de brasileiros e portugueses, muitos deles a pensar em viver ou investir em Portugal.</p>
<h2>O que a Usina Vídeos produziu</h2>
<ul><li><b>Faixa de merchan na live</b>, com a marca, os dois consultores e o endereço usinavideos.pt/cordiallevel.</li>
<li><b>Vídeo para o YouTube</b> da Cordial Level, com legendas e cartão final de contactos.</li>
<li><b>Reel e Short verticais</b> com o essencial em 40 segundos.</li>
<li><b>Carrossel e story</b> para o Instagram e o Facebook.</li></ul>
<figure class="bf" style="max-width:420px;margin-left:auto;margin-right:auto"><video controls playsinline preload="none" poster="/cordiallevel/img/social/merchan-mea/reel-capa.jpg" style="width:100%;border-radius:16px;background:#000;aspect-ratio:9/16"><source src="/cordiallevel/media/merchan-mea-reel.mp4" type="video/mp4"></video><figcaption>Versão vertical para Reels e Shorts · Usina Vídeos</figcaption></figure>
<h2>Contactos</h2>
<div style="display:flex;gap:14px;align-items:center;margin:14px 0"><img src="/cordiallevel/img/casemiro.jpg" alt="Casemiro Ramos" width="84" height="84" loading="lazy" style="width:84px;height:84px;border-radius:50%;object-fit:cover;border:3px solid #B8962E;flex:none"><p style="margin:0"><b>Casemiro Ramos</b>, Consultor<br><a href="https://wa.me/351935101667">WhatsApp 935 101 667</a><br><a href="https://www.century21.pt/consultores/cramos">century21.pt/consultores/cramos</a></p></div>
<div style="display:flex;gap:14px;align-items:center;margin:14px 0"><img src="/cordiallevel/img/francisco.jpg" alt="Francisco Medeiros" width="84" height="84" loading="lazy" style="width:84px;height:84px;border-radius:50%;object-fit:cover;border:3px solid #B8962E;flex:none"><p style="margin:0"><b>Francisco Medeiros</b>, Consultor<br><a href="tel:+351912706395">912 706 395</a><br><a href="mailto:franciscomedeiros@century21.pt">franciscomedeiros@century21.pt</a></p></div>
<p>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</p>''',
         dica='Uma parceria de conteúdo rende mais quando o mesmo momento vira várias peças: a live, o vídeo do YouTube, o Reel, o carrossel e o artigo.',
         veredito='Credibilidade de quem viveu a mudança, ao serviço de quem a está a planear.',
         links=[('Ver a Cordial Level e os imóveis', '/cordiallevel/'), ('Ver a live completa no YouTube', 'https://www.youtube.com/watch?v=bJhROYiy-VU&t=3168s'), ('Canal da Cordial Level no YouTube', 'https://www.youtube.com/@CordialLevelPT')]),
    dict(slug='t2-perafita-cordial-level', cat='mercados', date='2026-11-04',
         title='T2 em Perafita: uma oportunidade especial com a Cordial Level',
         desc='Já à venda: T2 remodelado em Perafita, Matosinhos, com 83 m², lugar de garagem e arrumos, ao lado da A28, por 258 000 €. Vídeo com Francisco Medeiros e visita virtual 3D.',
         img='/img/blog/perafita-t2.jpg', img_cap='Francisco Medeiros em Perafita · vídeo Usina Vídeos',
         lead='Já à venda por 258 000 €: um T2 remodelado em Perafita, com 83 m², lugar de garagem grande e arrumos, ao lado da A28.',
         body='''<p>Prometemos e cumprimos: depois dos dias de gravação, chega o primeiro vídeo. O T2 fica em <b>Perafita, no concelho de Matosinhos</b>, e é apresentado pelo <b>Francisco Medeiros</b>, consultor da Cordial Level.</p>
<figure class="bf" style="max-width:420px;margin-left:auto;margin-right:auto"><video controls playsinline preload="none" poster="/cordiallevel/img/perafita-t2-capa.jpg" style="width:100%;border-radius:16px;background:#000;aspect-ratio:9/16"><source src="/cordiallevel/media/perafita-t2.mp4" type="video/mp4"></video><figcaption>T2 em Perafita, apresentado por Francisco Medeiros · vídeo Usina Vídeos</figcaption></figure>
<h2>Porque é uma boa oportunidade</h2>
<ul><li><b>Localização estratégica</b>, ao lado da A28.</li>
<li>Perto de <b>escolas</b> e de <b>transportes públicos</b>.</li>
<li>T2 em <b>excelentes condições</b>, por um <b>preço muito bom</b>.</li></ul>
<h2>Já à venda: 258 000 €</h2>
<ul><li><b>T2</b> com 83 m² úteis e 100,6 m² de área bruta, 1 casa de banho.</li>
<li><b>Remodelado:</b> cozinha remodelada, pavimento flutuante, caixilharia dupla com vidro duplo e isolamento exterior em capoto.</li>
<li><b>Lugar de garagem grande</b> e <b>espaço de arrumos</b>.</li>
<li>Edifício de 2003 · certificado energético D · ref. <a href="https://century21.pt/ref/C0393-01754" target="_blank" rel="noopener">C0393-01754</a>.</li></ul>
<p>Para marcar uma visita, fale diretamente com o Francisco Medeiros ou com o Casemiro Ramos.</p>
<h2>Tem um imóvel na zona?</h2>
<p>Se tem um apartamento para vender ou arrendar em Perafita ou nas redondezas, a Cordial Level está pronta para ajudar. Como explica o Francisco, quantos mais imóveis tivermos na mesma zona, maior é a procura que conseguimos atrair para todos.</p>
<h2>O que a Usina Vídeos produziu</h2>
<p>Para este T2, a Usina Vídeos fez a tradicional <b>reportagem de fotografia e vídeo</b> e a <b>visita virtual 3D</b>. Produzimos também um teaser com o consultor <b>Francisco Medeiros</b> (Cordial Level | CENTURY 21 Arquitectos), já publicado em todas as redes sociais da Cordial Level.</p>
<figure class="bf"><img src="/cordiallevel/perafita/img/pf-fachada.jpg" alt="Fachada do edifício do T2 em Perafita" width="1920" height="1072" loading="lazy"><figcaption>O edifício em Perafita · fotografia Usina Vídeos</figcaption></figure>
<figure class="bf"><img src="/cordiallevel/perafita/img/pf-transportes.jpg" alt="Paragem de autocarro em frente ao edifício" width="1920" height="1080" loading="lazy"><figcaption>Transportes públicos à porta · fotografia Usina Vídeos</figcaption></figure>
<p><a href="/cordiallevel/perafita/">Veja a apresentação completa do imóvel</a>, com fotografias, vídeo e mapa, ou <a href="https://realsee.ai/JVLLgJmB" target="_blank" rel="noopener">percorra-o na visita virtual 3D</a>. Também há uma <a href="/web-stories/t2-perafita/">web story</a> para ver no telemóvel.</p>
<p class="cap">Fotografias tratadas digitalmente para cor e luz.</p>''',
         dica='Se um imóvel lhe interessa, marque a visita cedo. As boas oportunidades em Matosinhos não ficam muito tempo no mercado.',
         veredito='Um vídeo curto, com o consultor no local: quem procura casa percebe o imóvel antes de sair de casa.',
         cta='''<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">
<div><b>Quer saber mais sobre o T2 em Perafita ou marcar uma visita? Fale connosco!</b>
<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, acompanham cada processo do primeiro contacto à escritura.</p>
<div class="clr"><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20vi%20o%20v%C3%ADdeo%20do%20T2%20em%20Perafita%20e%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es." target="_blank" rel="noopener">Francisco · 912 706 395</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20vi%20o%20v%C3%ADdeo%20do%20T2%20em%20Perafita%20e%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es." target="_blank" rel="noopener">Casemiro · 935 101 667</a><a href="mailto:franciscomedeiros@century21.pt?subject=T2%20em%20Perafita">franciscomedeiros@century21.pt</a></div>
<small>Chamada para a rede móvel nacional · Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>''',
         links=[('Ver a apresentação do imóvel', '/cordiallevel/perafita/'), ('Visita virtual 3D', 'https://realsee.ai/JVLLgJmB'), ('Ver a Cordial Level', '/cordiallevel/')]),
    dict(slug='em-breve-t2-perafita-moradia-senhora-da-hora', cat='bastidores', date='2026-11-03',
         title='Em breve: T2 em Perafita e moradia T3+T2+T2 na Senhora da Hora',
         desc='Dias de gravação na CENTURY 21: dois imóveis em Matosinhos chegam em breve às redes sociais e aos portais. Saiba como ser o primeiro a conhecer os detalhes.',
         img='/img/blog/em-breve/moradia-drone.jpg', img_cap='Moradia na Senhora da Hora, Matosinhos · drone Usina Vídeos',
         lead='Foram dias de drone no ar e câmara na mão. Duas novas oportunidades da CENTURY 21 estão quase prontas para chegar ao mercado.',
         body='''<p>A Usina Vídeos esteve a gravar dois imóveis em Matosinhos. As fotos, os vídeos e todos os detalhes vão ser publicados em breve nas nossas redes sociais e nos principais portais imobiliários.</p>
<h2>T2 em Perafita · Cordial Level</h2>
<figure class="bf"><img src="/img/blog/em-breve/predio-perafita.jpg" alt="Edifício do apartamento T2 em Perafita" width="1600" height="901" loading="lazy"><figcaption>Perafita, Matosinhos · Usina Vídeos</figcaption></figure>
<p>Um apartamento T2 em Perafita, no concelho de Matosinhos, com a <b>Cordial Level</b>.</p>
<div style="display:flex;flex-wrap:wrap;gap:22px;margin-top:18px"><div style="display:flex;align-items:center;gap:12px"><img src="/cordiallevel/img/casemiro.jpg" alt="Casemiro Ramos" width="64" height="64" style="border-radius:50%;border:3px solid #C9A45C;object-fit:cover" loading="lazy"><span><b>Casemiro Ramos</b> · Consultor<br><a href="https://wa.me/351935101667" target="_blank" rel="noopener">935 101 667</a></span></div><div style="display:flex;align-items:center;gap:12px"><img src="/cordiallevel/img/francisco.jpg" alt="Francisco Medeiros" width="64" height="64" style="border-radius:50%;border:3px solid #C9A45C;object-fit:cover" loading="lazy"><span><b>Francisco Medeiros</b> · Consultor<br><a href="https://wa.me/351912706395" target="_blank" rel="noopener">912 706 395</a></span></div></div>
<p class="cap">Cordial Level | CENTURY 21 Arquitectos · AMI 11414</p>
<h2>Moradia T3+T2+T2 na Senhora da Hora</h2>
<figure class="bf"><img src="/img/blog/em-breve/moradia-frente.jpg" alt="Fachada da moradia na Senhora da Hora" width="1600" height="939" loading="lazy"><figcaption>Senhora da Hora, Matosinhos · Usina Vídeos</figcaption></figure>
<p>Uma moradia T3+T2+T2 na Senhora da Hora, também em Matosinhos, com o consultor <b>José Bacelar</b>.</p>
<div style="display:flex;align-items:center;gap:12px;margin-top:18px"><img src="/img/blog/em-breve/jose-bacelar.jpg" alt="José Bacelar" width="64" height="64" style="border-radius:50%;border:3px solid #C9A45C;object-fit:cover" loading="lazy"><span><b>José Bacelar</b> · Consultor<br><a href="https://wa.me/351917103516" target="_blank" rel="noopener">917 103 516</a> · <a href="mailto:josembacelar@century21.pt">josembacelar@century21.pt</a></span></div>
<p class="cap">José Bacelar · CENTURY 21 Arquitectos III · AMI 23921</p>
<h2>Bastidores</h2>
<figure class="bf"><img src="/img/blog/em-breve/bastidores-drone.jpg" alt="Freire Neto a pilotar o drone durante a gravação" width="1600" height="1352" loading="lazy"><figcaption>Freire Neto a pilotar o drone · Usina Vídeos</figcaption></figure>
<p>Cada imóvel tem fotografia, vídeo e imagens aéreas. Assim, quem procura casa percebe logo o imóvel e a zona, antes de marcar a visita.</p>
<figure class="bf"><img src="/img/blog/em-breve/envolvente-1.jpg" alt="Vista aérea da zona, com vias de acesso" width="1600" height="900" loading="lazy"><figcaption>Imagem aérea da zona · drone Usina Vídeos</figcaption></figure>
<h2>Quer ser o primeiro a saber?</h2>
<p>Envie o seu <b>nome e apelido</b>, o <b>e-mail</b> e o <b>número de telemóvel</b> por WhatsApp para o <a href="https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20quero%20saber%20os%20detalhes%20do%20T2%20em%20Perafita%20e%20da%20moradia%20na%20Senhora%20da%20Hora.%20Nome%3A%20%20E-mail%3A%20%20Telem%C3%B3vel%3A%20" target="_blank" rel="noopener">912 988 971</a> ou para <a href="mailto:freireneto@me.com?subject=Em%20breve%3A%20T2%20Perafita%20e%20moradia%20Senhora%20da%20Hora">freireneto@me.com</a>. Recebe os detalhes antes de serem publicados. Os seus dados servem só para o contactar sobre estes imóveis.</p>''',
         dica='Se procura casa em Matosinhos, tenha já a simulação de crédito feita. Quando um bom imóvel chega ao mercado, quem está pronto visita primeiro.',
         veredito='Boas imagens chegam antes do anúncio: quem segue as nossas redes vê primeiro.',
         links=[('Pedir os detalhes por WhatsApp', 'https://wa.me/351912988971?text=Ol%C3%A1%20Freire%2C%20quero%20saber%20os%20detalhes%20do%20T2%20em%20Perafita%20e%20da%20moradia%20na%20Senhora%20da%20Hora.'), ('Ver a Cordial Level', '/cordiallevel/')]),
    dict(slug='dois-sites-novos-usinavideos-motoreseacao', cat='cases', date='2026-11-02',
         title='Dois sites novos no ar: usinavideos.pt e motoreseacao.com',
         desc='A Usina Vídeos e o Motores e Ação estrearam sites novos. Mostramos as capas, as secções e o que cada um oferece.',
         img='/img/blog/sites-novos/capa.jpg', img_cap='usinavideos.pt e motoreseacao.com · arte Usina Vídeos',
         lead='A produtora e o jornalismo automóvel nasceram juntos em 2002. Agora têm casa nova na internet, feita com o mesmo método que usamos para os clientes.',
         body='''<p>São dois sites com objetivos diferentes. O <b>usinavideos.pt</b> mostra o que a Usina Vídeos faz e como pedir um orçamento. O <b>motoreseacao.com</b> é onde o <b>Motores e Ação</b> publica notícias, testes e ofertas todos os dias. Os dois foram pensados primeiro para o telemóvel.</p>
<h2>usinavideos.pt: a produtora</h2>
<figure class="bf"><img src="/img/blog/sites-novos/usina-capa.jpg" alt="Capa do site usinavideos.pt com vista de drone da Foz do Douro" width="1600" height="1000" loading="lazy"><figcaption>Capa do usinavideos.pt · Foz do Douro, drone Usina Vídeos</figcaption></figure>
<p>Na capa está logo o essencial: o que fazemos, para quem e um botão para pedir orçamento por WhatsApp. O site está em <b>português, inglês e espanhol</b>.</p>
<figure class="bf"><img src="/img/blog/sites-novos/usina-servicos.jpg" alt="Secção de serviços: vídeo, fotografia, drone, redes sociais, sites e campanhas" width="1600" height="983" loading="lazy"><figcaption>Serviços: vídeo e reportagem, fotografia, drone, redes sociais, sites e campanhas</figcaption></figure>
<ul><li><b>Serviços:</b> vídeo e reportagem, fotografia, drone, conteúdo para redes sociais, sites e campanhas de marketing digital.</li>
<li><b>Trabalhos:</b> projetos recentes, publicados com autorização, como a Cordial Level, o Condomínio Coral na Foz e o CDJ Régio.</li>
<li><b>Sites, apresentações e podcasts:</b> exemplos reais, do site da Cordial Level ao Panorama Imobiliário PT.</li>
<li><b>Blog e web stories:</b> bastidores, mercado e dicas, também em formato vertical.</li></ul>
<figure class="bf"><img src="/img/blog/sites-novos/usina-trabalhos.jpg" alt="Secção de trabalhos com a Cordial Level e o Condomínio Coral" width="1600" height="1250" loading="lazy"><figcaption>Trabalhos recentes, publicados com autorização dos clientes</figcaption></figure>
<figure class="bf"><img src="/img/blog/sites-novos/usina-sites.jpg" alt="Secção de sites, apresentações digitais e podcasts" width="1600" height="912" loading="lazy"><figcaption>Sites, apresentações digitais e podcasts, com exemplos</figcaption></figure>
<h2>motoreseacao.com: jornalismo automóvel desde 2002</h2>
<figure class="bf"><img src="/img/blog/sites-novos/mea-capa.jpg" alt="Capa do site motoreseacao.com com a barra de última hora e os destaques" width="1600" height="1025" loading="lazy"><figcaption>Capa do motoreseacao.com, com a barra "Última hora" e o destaque da semana</figcaption></figure>
<p>O Motores e Ação ficou mais rápido e mais fácil de ler no telemóvel. Tem notícias e lançamentos do Brasil e de Portugal, testes, ofertas e o espaço Europa.</p>
<ul><li><b>Última hora:</b> as notícias do dia, numa barra no topo.</li>
<li><b>Shorts e web stories:</b> as notícias em menos de um minuto, em vertical.</li>
<li><b>Canal no YouTube:</b> mais de 114 mil inscritos, com lançamentos, testes e lives.</li>
<li><b>Mídia kit:</b> para marcas e stands que querem anunciar.</li></ul>
<figure class="bf"><img src="/img/blog/sites-novos/mea-shorts.jpg" alt="Secções Shorts da semana, redes sociais e Web Stories do Motores e Ação" width="1600" height="1473" loading="lazy"><figcaption>Shorts da semana, redes sociais e web stories</figcaption></figure>
<figure class="bf"><img src="/img/blog/sites-novos/mea-midia.jpg" alt="Faixa do mídia kit do Motores e Ação" width="1600" height="405" loading="lazy"><figcaption>Anuncie no Motores e Ação: mídia kit</figcaption></figure>
<h2>Um site que trabalha pelo seu negócio</h2>
<p>O que fizemos para nós é o que fazemos para os clientes: páginas rápidas, conteúdo próprio em vídeo e foto, contacto direto por WhatsApp e tudo ligado às redes sociais.</p>
<figure class="bf" style="max-width:420px"><img src="/img/blog/sites-novos/arte-post.jpg" alt="Arte de divulgação dos dois sites novos" width="1080" height="1350" loading="lazy"><figcaption>Arte de divulgação nas redes sociais</figcaption></figure>''',
         dica='Antes de investir em anúncios, veja o seu site no telemóvel durante um minuto. Se não percebe logo o que faz e como contactar, os anúncios vão gastar dinheiro.',
         veredito='Dois sites, a mesma escola: conteúdo próprio, rapidez e um contacto a um toque.',
         links=[('Visitar usinavideos.pt', '/'), ('Visitar motoreseacao.com', 'https://www.motoreseacao.com/?utm_source=usinavideos&utm_medium=blog&utm_campaign=sites-novos'), ('Pedir orçamento por WhatsApp', WA)]),
    dict(slug='panorama-imobiliario-credito-jovem-2027', cat='mercados', date='2026-10-29',
         title='Panorama Imobiliário PT: crédito jovem em 2027 e três imóveis para conhecer',
         desc='No novo episódio, Francisco Medeiros e Freire Neto falam do mercado, da angariação e do crédito jovem, e apresentam três imóveis da Cordial Level.',
         img='/web-stories/panorama-credito-jovem-2027/img/capa-blog.jpg', img_cap='Piscinas das Marés, Leça da Palmeira · drone Usina Vídeos',
         lead='A garantia pública para jovens está garantida até ao fim do ano. Para 2027 há uma proposta, mas ainda não há decisão. É o ponto de partida do novo episódio do Panorama Imobiliário PT.',
         body='''<p>Gravado na CENTURY 21 Arquitectos, o episódio junta <b>Francisco Medeiros</b>, consultor da Cordial Level, e <b>Freire Neto</b>, da Usina Vídeos. Em cima da mesa: o mercado, a angariação, o crédito jovem, o que diferencia a Cordial Level, a rede CENTURY 21 e o trabalho de consultoria até à escritura.</p>
<div style="display:flex;flex-wrap:wrap;gap:22px;margin-top:20px"><div style="display:flex;align-items:center;gap:12px"><img src="/web-stories/panorama-credito-jovem-2027/img/francisco.png" alt="Francisco Medeiros" width="72" height="72" style="border-radius:50%;border:3px solid #C9A45C" loading="lazy"><span><b>Francisco Medeiros</b><br>Consultor · Cordial Level</span></div><div style="display:flex;align-items:center;gap:12px"><img src="/web-stories/panorama-credito-jovem-2027/img/freire.png" alt="Freire Neto" width="72" height="72" style="border-radius:50%;border:3px solid #C9A45C" loading="lazy"><span><b>Freire Neto</b><br>Jornalista · Usina Vídeos</span></div></div>
<h2>Crédito jovem: o que está em vigor</h2>
<ul><li>Jovens dos <b>18 aos 35 anos</b>, com morada fiscal em Portugal, a comprar a <b>primeira habitação própria e permanente</b>.</li>
<li>O Estado garante até <b>15%</b> do valor e o banco pode financiar até <b>100%</b>.</li>
<li>Imóveis até <b>450 000 €</b>. A aprovação do crédito é sempre do banco.</li></ul>
<p>Segundo o Banco de Portugal, até junho de 2026 foram assinados <b>40 148 contratos</b> com garantia pública, num total de 8,3 mil milhões de euros.</p>
<h2>E em 2027?</h2>
<p>A garantia cobre contratos assinados até 31 de dezembro de 2026. A proposta de Orçamento do Estado para 2027, entregue a 8 de outubro, prevê mantê-la, bem como as isenções de IMT e Imposto do Selo. O ministro das Finanças disse, porém, que a decisão formal ainda não foi tomada.</p>
<h2>O que muda para quem vende</h2>
<p>Há muitos compradores jovens com financiamento à procura de casas até 450 000 €. Mas procura não chega: o preço certo e uma boa apresentação continuam a decidir a venda.</p>
<h2>Cordial Level Shopping</h2>
<table class="bt"><thead><tr><th>Imóvel</th><th>Área útil</th><th>Preço</th></tr></thead><tbody>
<tr><td><a href="/cordiallevel/anteroquental/">T2 remodelado na Antero de Quental, Porto</a></td><td>77,30 m²</td><td>349 000 €</td></tr>
<tr><td><a href="/cordiallevel/t3leca/">T3 com suíte e 2 lugares de garagem, Leça da Palmeira</a></td><td>138 m²</td><td>550 000 €</td></tr>
<tr><td><a href="/cordiallevel/casaraofoz/">Moradia T4 com vista de mar, Foz do Douro</a></td><td>165 m²</td><td>875 000 €</td></tr></tbody></table>
<p class="cap">Preços e disponibilidade sujeitos a confirmação · Cordial Level | CENTURY 21 Arquitectos · AMI 11414</p>
<figure class="bf"><img src="/cordiallevel/anteroquental/img/aq-lapa.jpg" alt="Igreja da Lapa e Rua Antero de Quental vistas de drone" loading="lazy"><figcaption>Rua Antero de Quental, junto à Igreja da Lapa · drone Usina Vídeos</figcaption></figure>
<p>O T2 da Antero de Quental é o único dos três dentro do limite da garantia pública para jovens.</p>
<p>Veja também a <a href="/web-stories/panorama-credito-jovem-2027/">web story do episódio</a>.</p>
<p class="cap">Fontes: <a href="https://www.idealista.pt/news/financas/credito-a-habitacao/2026/10/08/78113-garantia-publica-e-isencao-de-imt-mantem-se-para-jovens-em-2027" target="_blank" rel="noopener">idealista/news, 8 out. 2026</a> · <a href="https://www.literaciafinanceira.pt/artigos/credito-habitacao-jovem" target="_blank" rel="noopener">Literacia Financeira, dados do Banco de Portugal</a> · <a href="https://portugal.gov.pt/pt/gc24/comunicacao/noticias/garantia-publica-o-que-e-e-como-funciona" target="_blank" rel="noopener">Governo de Portugal</a>. Informação geral, situação a 27 de outubro de 2026; não dispensa simulação junto do banco.</p>''',
         dica='Se tem até 35 anos, não deixe a simulação para dezembro. Um processo de crédito demora semanas, e o prazo certo hoje é 31 de dezembro.',
         veredito='Uma gravação, várias peças: episódio, cortes, carrossel, web story e este artigo. Assim um tema chega a quem procura casa e a quem quer vender.',
         cta='''<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">
<div><b>Quer comprar com a garantia pública ou saber quanto vale o seu imóvel? Fale connosco!</b>
<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, acompanham cada processo do primeiro contacto à escritura.</p>
<div class="clr"><a href="/cordiallevel/">Ver a Cordial Level</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20vi%20o%20Panorama%20Imobili%C3%A1rio%20e%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es." target="_blank" rel="noopener">Casemiro · 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20vi%20o%20Panorama%20Imobili%C3%A1rio%20e%20gostaria%20de%20mais%20informa%C3%A7%C3%B5es." target="_blank" rel="noopener">Francisco · 912 706 395</a></div>
<small>Chamada para a rede móvel nacional · Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>''',
         links=[('Ver o episódio no YouTube', 'https://www.youtube.com/@CordialLevelPT'), ('Ver a web story', '/web-stories/panorama-credito-jovem-2027/')]),
    dict(slug='credito-jovem-comprar-casa-sem-entrada', cat='mercados', date='2026-10-27',
         title='Crédito jovem: tem menos de 35 anos? Saiba como comprar casa sem entrada',
         desc='Garantia pública de até 15% e isenção de IMT e Imposto do Selo: quem tem direito, o que é preciso e até quando, em 2026.',
         img='/cordiallevel/anteroquental/img/aq-1.jpg', img_cap='T2 Antero de Quental, Porto · Cordial Level | CENTURY 21 Arquitectos · AMI 11414',
         lead='Para quem tem até 35 anos, a entrada deixou de ser o maior obstáculo. O Estado pode ser fiador de até 15% do valor da casa, e o banco pode financiar a compra a 100%.',
         body='''<p>São duas medidas que se somam: a <b>garantia pública</b> no crédito à habitação e a <b>isenção de IMT e Imposto do Selo</b> na compra da primeira casa. A garantia está em vigor para contratos assinados até 31 de dezembro de 2026.</p>
<h2>Como funciona a garantia pública</h2>
<p>O Estado garante ao banco até 15% do valor da compra, a parte que normalmente seria a entrada. Numa casa de 200 000 €, são 30 000 € que deixam de ter de sair do bolso. A garantia dura 10 anos a contar da assinatura do contrato.</p>
<h2>Quem tem direito</h2>
<ul><li>Entre <b>18 e 35 anos</b>, com domicílio fiscal em Portugal.</li>
<li>Rendimentos até ao <b>8.º escalão de IRS</b>.</li>
<li>Sem outra habitação em seu nome, total ou parcialmente.</li>
<li>Compra da <b>primeira habitação própria e permanente</b>, até <b>450 000 €</b>.</li>
<li>Sem dívidas às Finanças nem à Segurança Social.</li>
<li>Se forem dois compradores, ambos têm de cumprir as condições.</li></ul>
<p>A decisão final é sempre do banco, que continua a avaliar o risco e a taxa de esforço.</p>
<h2>IMT e Imposto do Selo: quanto se poupa</h2>
<table class="bt"><thead><tr><th>Valor da casa (2026)</th><th>IMT e Imposto do Selo</th></tr></thead><tbody>
<tr><td>Até 330 539 €</td><td>Isenção total</td></tr>
<tr><td>De 330 539 € a 660 982 €</td><td>Isenção parcial: paga só sobre o valor acima de 330 539 €</td></tr>
<tr><td>Acima de 660 982 €</td><td>Sem isenção</td></tr></tbody></table>
<p>Para a isenção: até 35 anos à data da escritura, não ser dependente no IRS desse ano e não ter tido casa em seu nome nos últimos três anos.</p>
<h2>O que é preciso</h2>
<ul><li>Documento de identificação e NIF.</li>
<li>Últimas declarações de IRS e recibos de vencimento.</li>
<li>Declarações de não dívida às Finanças e à Segurança Social.</li>
<li>Mapa de responsabilidades do Banco de Portugal.</li>
<li>Dados do imóvel: caderneta predial, certidão permanente e certificado energético.</li></ul>
<h2>Uma medida em crescimento</h2>
<p>Até novembro de 2025 foram assinados <b>22 933 contratos</b> com garantia pública. Em setembro de 2026 o Governo voltou a reforçar o montante da garantia em 100 milhões de euros.</p>
<p class="cap">Fontes: <a href="https://portugal.gov.pt/pt/gc24/comunicacao/noticias/garantia-publica-o-que-e-e-como-funciona" target="_blank" rel="noopener">Governo de Portugal</a> · <a href="https://www.santander.pt/salto/imt-jovem" target="_blank" rel="noopener">Santander, IMT jovem (atualizado em maio de 2026)</a> · <a href="https://observador.pt/2026/09/02/governo-reforca-em-100-milhoes-de-euros-garantia-publica-para-credito-a-habitacao-a-jovens/" target="_blank" rel="noopener">Observador, 2 set. 2026</a> · <a href="https://observador.pt/2026/01/05/mais-de-metade-da-garantia-do-estado-para-jovens-utilizada-ate-novembro/" target="_blank" rel="noopener">Observador, 5 jan. 2026</a>. Informação geral; não dispensa a confirmação junto do banco e das Finanças.</p>''',
         dica='Antes de procurar casa, peça ao banco uma simulação com a garantia pública. Saber o valor máximo aprovado poupa visitas e dá força na negociação.',
         veredito='Para quem tem até 35 anos, 2026 é a janela: garantia até ao fim do ano e impostos de compra a zero até 330 539 €.',
         cta='''<div class="clb"><img src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level" width="1156" height="754" loading="lazy">
<div><b>Gostava de saber mais sobre o tema e avaliar o seu perfil? Fale connosco!</b>
<p>Casemiro Ramos e Francisco Medeiros, consultores da Cordial Level, ajudam a preparar a compra com a garantia pública, do crédito à escritura. Tema também em breve no podcast Panorama Imobiliário PT.</p>
<div class="clr"><a href="/cordiallevel/">Ver a Cordial Level</a><a href="https://wa.me/351935101667?text=Ol%C3%A1%20Casemiro%2C%20li%20o%20artigo%20sobre%20cr%C3%A9dito%20jovem%20e%20gostava%20de%20avaliar%20o%20meu%20perfil." target="_blank" rel="noopener">Casemiro · 935 101 667</a><a href="https://wa.me/351912706395?text=Ol%C3%A1%20Francisco%2C%20li%20o%20artigo%20sobre%20cr%C3%A9dito%20jovem%20e%20gostava%20de%20avaliar%20o%20meu%20perfil." target="_blank" rel="noopener">Francisco · 912 706 395</a><a href="https://century21.pt/consultores/cramos" target="_blank" rel="noopener">century21.pt/consultores/cramos</a></div>
<small>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</small></div></div>''',
         links=[('Ver os imóveis da Cordial Level', '/cordiallevel/'), ('Ver o Panorama Imobiliário PT', 'https://www.youtube.com/@CordialLevelPT')]),
    dict(slug='home-staging-antes-da-reportagem', cat='comunicacao', date='2026-10-27',
         title='Home staging: o que fazer antes da sessão de fotografia e vídeo',
         desc='Arrumação, limpeza, luz e a ajuda de proprietários, inquilinos e consultor: o checklist para fotos e vídeos de imóveis que geram contactos.',
         img='/cordiallevel/t3leca/img/leca-1.jpg',
         lead='A câmara só mostra o que lá está. Um imóvel bem preparado rende mais no ecrã do que qualquer edição.',
         body='''<p>Antes de qualquer visita, o comprador vê o imóvel nas fotografias e no vídeo. É aí que decide se marca. Por isso a preparação, o chamado <b>home staging</b>, começa antes de chegarmos com a câmara.</p>
<p>Os números vêm dos Estados Unidos, mas a lógica é a mesma cá: no relatório de 2025 da associação nacional de mediadores (NAR), <b>83%</b> dos agentes de compradores dizem que um imóvel preparado ajuda o comprador a imaginar-se lá a viver, e <b>49%</b> dos agentes de vendedores viram o tempo de venda baixar. As divisões mais preparadas são a sala, o quarto principal e a cozinha.</p>
<h2>1. Arrumar e despersonalizar</h2>
<p>Menos é mais. Guardar objetos pessoais, fotografias de família, ímanes do frigorífico, produtos à vista na casa de banho e cabos soltos. Bancadas e mesas quase vazias.</p>
<h2>2. Limpeza a fundo</h2>
<p>Vidros, espelhos, inox e torneiras apanham tudo. Camas feitas, toalhas lavadas e iguais, chão sem marcas. Arejar a casa antes da sessão.</p>
<h2>3. Luz, sempre</h2>
<p>Estores e cortinas abertos, todas as luzes acesas, lâmpadas a funcionar e da mesma cor. Marcar a sessão para a hora de melhor luz natural do imóvel.</p>
<h2>4. Pequenos arranjos</h2>
<p>Lâmpadas fundidas, puxadores soltos, manchas e torneiras a pingar. Na fotografia, um defeito pequeno parece maior.</p>
<figure class="bf"><img src="/cordiallevel/t3leca/img/leca-14.jpg" alt="Quarto preparado para a sessão, T3 em Leça da Palmeira" loading="lazy"><figcaption>Quarto preparado para a reportagem · Cordial Level | CENTURY 21 Arquitectos · AMI 11414</figcaption></figure>
<h2>5. Proprietários e inquilinos do mesmo lado</h2>
<p>Avisar com dias de antecedência, combinar o horário e explicar o que vai ser filmado. Pedir que retirem carros da entrada e da garagem, levem os animais e guardem objetos de valor. Uma casa habitada pode ficar impecável, se todos souberem o plano.</p>
<h2>6. O consultor antes e durante</h2>
<ul><li><b>Antes:</b> visita prévia, lista das divisões e dos pontos fortes, chaves, planta e acessos (garagem, arrecadação, terraço).</li>
<li><b>No dia:</b> chegar antes da equipa, abrir estores, acender luzes, dar os últimos retoques e estar pronto para aparecer no vídeo.</li></ul>
<table class="bt"><thead><tr><th>Divisão</th><th>O que preparar</th></tr></thead><tbody>
<tr><td>Sala</td><td>Sofá alinhado, almofadas, mesa livre, luz natural e artificial</td></tr>
<tr><td>Quarto</td><td>Cama feita com roupa clara, mesas de cabeceira quase vazias</td></tr>
<tr><td>Cozinha</td><td>Bancadas livres, inox limpo, nada no lava-loiça</td></tr>
<tr><td>Casa de banho</td><td>Toalhas iguais, sem produtos à vista, tampa da sanita fechada</td></tr>
<tr><td>Exterior</td><td>Varanda, jardim e entrada arrumados, sem carros à frente</td></tr></tbody></table>
<h2>O exemplo da Cordial Level</h2>
<p>Na Cordial Level, os consultores <b>Casemiro Ramos</b> e <b>Francisco Medeiros</b> chegam sempre antes ao imóvel e deixam tudo impecável: ambientes arrumados, iluminados e preparados ao pormenor. É esse cuidado com o home staging que se vê depois nas reportagens dos imóveis que anunciam.</p>
<figure class="bf"><img src="/cordiallevel/t3leca/img/leca-18.jpg" alt="Casa de banho preparada para a sessão" loading="lazy"><figcaption>Cordial Level | CENTURY 21 Arquitectos · AMI 11414</figcaption></figure>
<h2>Porque não deixar para a IA</h2>
<p>Arrumar ou limpar os ambientes depois, com inteligência artificial, parece mais fácil, mas não é:</p>
<ul><li><b>Muda as características reais do espaço</b> e cria expectativas que a visita desfaz.</li>
<li><b>Exige horas de pós-produção</b> em cada fotografia e atrasa a entrega.</li>
<li><b>Gera custos extra</b> que uma hora de arrumação evita.</li></ul>
<p>A IA fica para o que faz sentido: simulações de decoração ou de obra em imóveis vazios, sempre identificadas como tal. O resto resolve-se antes de a câmara chegar.</p>
<p class="cap">Fontes: <a href="https://www.nar.realtor/newsroom/nar-report-reveals-home-staging-boosts-sale-prices-and-reduces-time-on-market" target="_blank" rel="noopener">NAR, 2025 Profile of Home Staging</a> · <a href="https://www.imovirtual.com/noticias/imobiliario/importancia-home-staging" target="_blank" rel="noopener">Imovirtual, a importância do home staging</a></p>''',
         dica='Na véspera, envie ao proprietário ou inquilino este checklist por WhatsApp. No dia, chegue 30 minutos antes da equipa.',
         veredito='Home staging não é decoração cara. É método, limpeza e luz, e começa no consultor.',
         links=[('Ver os imóveis da Cordial Level', '/cordiallevel/'), ('Peça orçamento pelo WhatsApp', WA)]),
    dict(slug='bastidores-condominio-coral-foz', cat='bastidores', date='2026-10-27',
         title='Bastidores: como produzimos o T4+1 do Condomínio Coral, na Foz',
         desc='Fotografia, drone, vídeo com a consultora e uma página em quatro línguas: o making of de um imóvel premium na Foz do Douro.',
         img='/img/coral-fachada.jpg',
         lead='Um imóvel premium não se vende com três fotos e um texto. Precisa de ser mostrado por inteiro: por dentro, de cima e por quem o conhece.',
         body='''<p>O T4+1 do Condomínio Coral, na Foz do Douro, é uma construção nova com 236 m², quatro suítes e terraços. A consultora <b>Cheila Monteiro</b> (CENTURY 21 Arquitectos II · AMI 11414) pediu-nos tudo numa só produção.</p>
<h2>O que fizemos</h2>
<ul><li><b>Fotografia</b> de interiores e exteriores, com tratamento de cor e luz.</li>
<li><b>Drone</b> sobre a Foz, para mostrar o imóvel no território: mar, acessos e vizinhança.</li>
<li><b>Vídeo com a consultora em cena</b>, a apresentar o imóvel à câmara.</li>
<li><b>Página própria do imóvel</b> em português, inglês, espanhol e francês, com uma simulação identificada como IA.</li></ul>
<figure class="bf"><img src="/img/coral-drone.jpg" alt="Drone sobre o Condomínio Coral, Foz do Douro" loading="lazy"><figcaption>Drone Usina Vídeos · Foz do Douro</figcaption></figure>
<h2>Porque é que funciona</h2>
<p>Quem compra na Foz compara muito e muitas vezes está fora do país. O vídeo dá confiança, o drone responde à pergunta «onde fica?» e a página em quatro línguas evita o reencaminhamento de PDFs e fotos soltas.</p>
<div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/qwL_NxCdlNY?rel=0" title="Vídeo do Condomínio Coral com Cheila Monteiro" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>''',
         dica='Grave o consultor sempre no próprio imóvel e no fim do vídeo. É o rosto que o comprador vai procurar quando ligar.',
         veredito='Um briefing, uma produção, quatro entregáveis. É este o padrão que propomos para qualquer imóvel premium.',
         links=[('Ver a apresentação do Coral', '/t4coral/'), ('Ver o vídeo no YouTube', 'https://youtu.be/qwL_NxCdlNY')]),
    dict(slug='5-regras-video-que-gera-contactos', cat='comunicacao', date='2026-10-27',
         title='5 regras para um vídeo que gera contactos',
         desc='Gancho, legendas, formatos, contacto no ecrã e resposta rápida: o que separa um vídeo bonito de um vídeo que traz clientes.',
         img='/img/foz-drone.jpg',
         lead='Um vídeo bonito não chega. O que conta é quantas pessoas falam consigo depois de o ver.',
         body='''<p>Seja um imóvel, um carro, uma loja ou um clube, as regras são as mesmas. São as que aplicamos em todas as produções da Usina.</p>
<h2>1. Ganhe os primeiros 2 segundos</h2><p>Comece pelo melhor plano ou por uma frase forte. Nas redes, quem não fica no início não chega ao fim.</p>
<h2>2. Legende tudo</h2><p>Muita gente vê vídeos sem som. Legendas grandes, fora da zona dos botões do Instagram.</p>
<h2>3. Um vídeo, vários formatos</h2>
<table class="bt"><thead><tr><th>Formato</th><th>Duração</th><th>Onde</th></tr></thead><tbody>
<tr><td>Horizontal 16:9</td><td>1 a 3 min</td><td>YouTube, site, apresentações</td></tr>
<tr><td>Vertical 9:16</td><td>15 a 45 s</td><td>Reels, Shorts, TikTok, anúncios</td></tr>
<tr><td>Quadrado 1:1</td><td>15 a 30 s</td><td>Feed e carrosséis</td></tr></tbody></table>
<h2>4. Contacto sempre no ecrã</h2><p>Nome, telefone ou WhatsApp sempre que a pessoa aparece e no fim. Quem quer ligar não deve ter de procurar.</p>
<h2>5. Responda depressa</h2><p>O vídeo traz o contacto; a resposta rápida e cordial fecha a visita, a reunião ou a venda.</p>''',
         dica='Prepare antes do lançamento três mensagens de resposta: primeiro contacto, seguimento e confirmação de visita ou reunião.',
         veredito='Produção boa é a que gera conversas. Medimos o sucesso em contactos, não em visualizações.',
         links=[('Peça orçamento pelo WhatsApp', WA)]),
    dict(slug='usina-videos-e-motores-e-acao', cat='cases', date='2026-10-27',
         title='Usina Vídeos e Motores e Ação: a mesma casa desde 2002',
         desc='A produtora e a marca de jornalismo automóvel nasceram juntas. O que uma aprende, a outra aplica.',
         img='/img/mea-toro.jpg', img_cap='Fiat Toro Ranch · imagem Fiat',
         lead='O Motores e Ação é a prova diária do que a Usina faz para os clientes: conteúdo regular, com credibilidade, que gera audiência e negócio.',
         body='''<p>A Usina Vídeos foi criada em 2002 por <b>Freire Neto</b>, o mesmo ano em que nasceu o <b>Motores e Ação</b>, marca de jornalismo automóvel com mais de 115 mil inscritos no YouTube, no Brasil e em Portugal.</p>
<h2>O que passa de um lado para o outro</h2>
<ul><li><b>Ritmo:</b> gravar uma vez e distribuir em todo o lado: vídeo longo, Reels, carrosséis e artigo.</li>
<li><b>Rigor:</b> números e preços só de fontes oficiais.</li>
<li><b>Linguagem:</b> reportagem, não publicidade. O espectador percebe a diferença.</li></ul>
<p>É este método que levamos a imobiliárias, stands, clubes, lojas e empresas.</p>''',
         dica='Escolha um formato que consiga manter todas as semanas. A regularidade constrói mais audiência do que um vídeo isolado.',
         veredito='Duas marcas, a mesma escola: comunicação feita por jornalistas, ao serviço de quem precisa de ser visto.',
         links=[('Ler o Motores e Ação', 'https://www.motoreseacao.com/?utm_source=usinavideos&utm_medium=blog&utm_campaign=usina'), ('Ver o canal no YouTube', 'https://www.youtube.com/@motoreseacao')]),
]

MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']


def data_pt(d):
    y, m, dd = d.split('-')
    return f'{int(dd)} de {MESES[int(m) - 1]} de {y}'


BLOG_CSS = '''
.bh{padding:56px 0 24px}.bh h1{font-size:clamp(32px,4.6vw,54px);line-height:1.05;margin-top:10px}
.bcats{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}.bcats span{font-size:13px;font-weight:800;padding:7px 12px;border-radius:999px;background:#fff;border:1px solid #E3DED6}
.bgrid{display:grid;gap:18px;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));padding-bottom:72px}
.bc{display:flex;flex-direction:column;background:#fff;border:1px solid #E3DED6;border-top:5px solid var(--c);border-radius:18px;overflow:hidden;text-decoration:none;color:inherit}
.bc img{width:100%;aspect-ratio:16/9;object-fit:cover}.bc div{padding:18px 20px 22px}.bc span{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--c)}
.bc h3{font-size:21px;line-height:1.2;margin-top:6px;color:var(--ink)}.bc p{margin-top:8px;font-size:15px}.bc em{display:block;margin-top:12px;font-style:normal;font-size:13px;color:var(--muted)}
.art{max-width:760px;margin:0 auto;padding:44px 0 72px}.art h1{font-size:clamp(30px,4.2vw,46px);line-height:1.08;margin-top:10px}
.art .meta{margin-top:14px;font-size:14px;color:var(--muted)}.art .hero{display:block;min-height:0;width:100%;height:auto;border-radius:18px;margin-top:26px;aspect-ratio:16/9;object-fit:cover}
.art .cap{position:static;font-size:12px;color:var(--muted);margin-top:6px}
.art .imp{margin-top:26px;font-size:21px;line-height:1.45;font-weight:700;color:var(--ink);border-left:5px solid var(--y);padding-left:18px}
.art h2{font-size:26px;margin-top:34px}.art p,.art li{font-size:18px;line-height:1.65}.art p{margin-top:14px}.art ul{margin-top:14px;padding-left:22px;display:grid;gap:8px}
.art .bf{margin:26px 0 0}.art .bf img{width:100%;height:auto;border-radius:16px}.art figcaption{font-size:12px;color:var(--muted);margin-top:6px}
.art .yt{position:relative;aspect-ratio:16/9;margin-top:26px;border-radius:16px;overflow:hidden;background:#000}.art .yt iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.bt{width:100%;border-collapse:collapse;margin-top:16px;background:#fff;border-radius:12px;overflow:hidden;font-size:16px}.bt th,.bt td{padding:12px 14px;border-bottom:1px solid #E3DED6;text-align:left}.bt th{background:var(--ink);color:#fff;font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.dica{margin-top:30px;background:#FFF7E3;border:1px solid #F1D592;border-radius:16px;padding:20px 22px}.dica b{display:block;font-size:15px;color:var(--ink)}.dica p{margin-top:6px!important}
.ver{margin-top:18px;background:var(--ink);color:#E9E5E1;border-radius:16px;padding:20px 22px}.ver b{display:block;color:var(--y);font-size:13px;letter-spacing:.14em;text-transform:uppercase}.ver p{margin-top:6px!important;color:#E9E5E1}
.cdx{margin-top:30px;padding:24px;border:1px solid #E4DCC8;border-radius:18px;background:#FBF8F1}.cdk{font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#9A7B22}.cdx h2{margin-top:10px!important}
.cdg{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin-top:14px}.cdc{display:block;text-decoration:none;color:#0F2438;background:#fff;border-radius:14px;overflow:hidden;border:1px solid #EEE6D3}.cdc img{width:100%!important;height:190px!important;max-height:190px!important;object-fit:cover;display:block;margin:0!important;border-radius:0!important}.cdc span{display:block;font-size:12px;font-weight:700;color:#9A7B22;margin:10px 12px 0}.cdc b{display:block;font-size:16px;line-height:1.3;margin:4px 12px 0}.cdc em{display:block;font-style:normal;font-weight:800;margin:6px 12px 12px;color:#1B3A6B}
.cds{margin-top:10px}.cds li{margin:8px 0}.cdm{margin-top:12px!important;font-size:15px!important}@media(max-width:560px){.cdg{grid-template-columns:1fr}}
.clb{margin-top:26px;display:grid;grid-template-columns:110px 1fr;gap:18px;align-items:center;background:#0F2438;color:#E6E1D6;border-radius:18px;padding:22px;border-bottom:5px solid #C9A45C}
.clb img{width:110px;height:auto}.clb b{display:block;color:#fff;font-size:19px;line-height:1.3}.clb p{margin-top:8px!important;font-size:16px!important;color:#D7D2C6}
.clr{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.clr a{background:#C9A45C;color:#0F2438;font-weight:800;font-size:14px;padding:9px 14px;border-radius:999px;text-decoration:none}
.clb small{display:block;margin-top:10px;font-size:12px;color:#B9B3A6}@media(max-width:560px){.clb{grid-template-columns:1fr}.clb img{width:90px}}
.autor{display:flex;gap:14px;align-items:center;margin-top:30px;padding:14px 16px;border:1px solid #E3DED6;border-radius:14px;background:#fff}.autor img{width:64px;height:64px;border-radius:50%;object-fit:cover;border:3px solid #E5AE29;flex:none}.autor b{display:block;color:var(--ink)}.autor span{display:block;font-size:14px;color:#5E5855;line-height:1.4}.autor small{display:block;font-size:11px;color:#8A8380;margin-top:2px}.sig{margin-top:26px;font-weight:800;color:var(--ink)}.blinks{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
'''


def head(title, desc, url, img, kind, ld):
    return f'''<!doctype html>
<html lang="pt-PT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:type" content="{kind}"><meta property="og:image" content="{BASE}{img}"><meta property="og:site_name" content="Usina Vídeos"><meta property="og:locale" content="pt_PT">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="Blog Usina Vídeos" href="{BASE}/blog/feed.xml">
<meta name="theme-color" content="#141213">
<link rel="icon" href="/img/logo/usina-simbolo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Mulish:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}{MEA_CSS}{BLOG_CSS}{SOCIAL_CSS}</style>
</head>
<body>
<nav class="nav" aria-label="Menu"><div class="wrap">
  <a class="logo" href="/"><img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos" width="1367" height="298"></a>
  <div class="links" style="display:flex"><a href="/">Início</a><a href="/blog/">Blog</a><a href="/#trabalhos">Trabalhos</a></div>
  <a class="btn y" href="{WA}" target="_blank" rel="noopener">Peça orçamento</a>
</div></nav>
'''


FOOT = f'''<section style="padding:0 0 56px"><div class="wrap">{social_banner('usina')}</div></section>
<footer><div class="wrap" style="display:block;margin-bottom:28px">{mea_banner('pt', 'usinavideos_blog')}</div><div class="wrap">
  <a href="/" aria-label="Usina Vídeos · página inicial"><img src="/img/logo/usina-horizontal-claro.svg" alt="Usina Vídeos" width="1367" height="298"></a>
  <span>Produtora de conteúdo e comunicação · Norte e todo o Portugal · © Usina Vídeos</span>
</div></footer>
<a class="fab" href="{WA}" target="_blank" rel="noopener" aria-label="Fale connosco no WhatsApp">{WA_SVG}</a>
</body>
</html>
'''

PUB = {'@type': 'Organization', '@id': BASE + '/#usina', 'name': 'Usina Vídeos', 'logo': {'@type': 'ImageObject', 'url': BASE + '/img/logo/usina-horizontal-1200.png'}}
AUTHOR = {'@type': 'Person', 'name': 'Freire Neto', 'url': 'https://www.linkedin.com/in/freireneto/'}


def t_img(src):
    t = src.replace('.jpg', '-t.jpg')
    return t if os.path.exists(os.path.join(ROOT, t.lstrip('/'))) else src


def card(p, i):
    return (f'<a class="bc" href="/blog/{p["slug"]}/" style="--c:{COLORS[i % 3]}"><img src="{t_img(p["img"])}" alt="" loading="lazy">'
            f'<div><span>{e(CATS[p["cat"]])}</span><h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p><em>{data_pt(p["date"])} · Freire Neto</em></div></a>')


def teaser():
    """Bloco com os 3 artigos mais recentes, para a página inicial."""
    ps = sorted(POSTS, key=lambda p: p['date'], reverse=True)[:3]
    return ''.join(card(p, i) for i, p in enumerate(ps))


def build():
    d = os.path.join(ROOT, 'blog'); os.makedirs(d, exist_ok=True)
    ps = sorted(POSTS, key=lambda p: p['date'], reverse=True)
    url = BASE + '/blog/'
    ld = {'@context': 'https://schema.org', '@type': 'Blog', 'url': url, 'name': 'Blog Usina Vídeos', 'inLanguage': 'pt-PT', 'publisher': PUB,
          'blogPost': [{'@type': 'BlogPosting', 'headline': p['title'], 'url': f'{BASE}/blog/{p["slug"]}/', 'datePublished': p['date']} for p in ps]}
    cats = ''.join(f'<span>{e(v)}</span>' for v in CATS.values())
    open(os.path.join(d, 'index.html'), 'w').write(head('Blog · Usina Vídeos', 'Bastidores, comunicação e marketing digital, mercados e cases da Usina Vídeos, produtora de conteúdo e comunicação.', url, '/img/foz-drone.jpg', 'website', ld) + f'''
<header class="bh"><div class="wrap"><span class="eb">Blog Usina Vídeos</span><h1>Bastidores, ideias e mercados.</h1>
  <p class="lead">O que fazemos, como fazemos e o que está a mudar nos setores com que trabalhamos.</p><div class="bcats">{cats}</div></div></header>
<main class="wrap bgrid">{''.join(card(p, i) for i, p in enumerate(ps))}</main>
''' + FOOT)
    for p in ps:
        u = f'{BASE}/blog/{p["slug"]}/'
        ld = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'], 'description': p['desc'], 'image': BASE + p['img'],
              'datePublished': p['date'], 'dateModified': p['date'], 'author': AUTHOR, 'publisher': PUB, 'mainEntityOfPage': u, 'inLanguage': 'pt-PT',
              'articleSection': CATS[p['cat']]}
        links = ''.join(f'<a class="btn {"y" if j == 0 else "o"}" href="{h}"{" target=\"_blank\" rel=\"noopener\"" if h.startswith("http") else ""}>{e(t)}</a>' for j, (t, h) in enumerate(p['links']))
        cap = f'<p class="cap">{e(p["img_cap"])}</p>' if p.get('img_cap') else ''
        os.makedirs(os.path.join(d, p['slug']), exist_ok=True)
        open(os.path.join(d, p['slug'], 'index.html'), 'w').write(head(p['title'] + ' · Usina Vídeos', p['desc'], u, p['img'], 'article', ld) + f'''
<main class="wrap"><article class="art">
  <span class="eb">{e(CATS[p['cat']])}</span><h1>{e(p['title'])}</h1>
  <p class="meta">{data_pt(p['date'])} · por <a href="https://www.linkedin.com/in/freireneto/" target="_blank" rel="noopener">Freire Neto</a></p>
  <img class="hero" src="{p['img']}" srcset="{t_img(p['img'])} 900w, {p['img']} 1920w" sizes="(max-width: 800px) 100vw, 760px" alt="" fetchpriority="high">{cap}
  <p class="imp">{e(p['lead'])}</p>
  {p['body']}
  <div class="dica"><b>Dica do Freire</b><p>{e(p['dica'])}</p></div>
  <div class="ver"><b>Veredito Usina</b><p>{e(p['veredito'])}</p></div>
  <div class="autor"><img src="/img/equipa/freire-neto-quadrado.jpg" alt="Freire Neto" width="64" height="64" loading="lazy"><div><b>Freire Neto</b><span>Jornalista desde 1997 · fundador da Usina Vídeos e do Motores e Ação</span><small>Foto: Sandra Freire</small></div></div>
  <p class="sig">{e(SIG)}</p>
  {p.get('cta', '')}
  {cordial_extra() if 'class="clb"' in p.get('cta', '') else ''}
  <div class="blinks">{links}<a class="btn o" href="/blog/">Mais artigos</a></div>
</article></main>
''' + FOOT)
    items = ''.join(f'<item><title>{e(p["title"])}</title><link>{BASE}/blog/{p["slug"]}/</link><guid>{BASE}/blog/{p["slug"]}/</guid><description>{e(p["desc"])}</description></item>' for p in ps)
    open(os.path.join(d, 'feed.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Blog Usina Vídeos</title><link>{BASE}/blog/</link><description>Bastidores, comunicação e marketing digital, mercados e cases.</description><language>pt-PT</language>{items}</channel></rss>\n')
    print('ok blog', len(ps), 'artigos')


if __name__ == '__main__':
    build()
