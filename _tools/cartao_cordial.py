#!/usr/bin/env python3
"""Cartões digitais dos consultores da Cordial Level.
Gera cordiallevel/cartao/<slug>/index.html + <slug>.vcf
Uso: python3 _tools/cartao_cordial.py   (depois: tracking.py nos index.html)
"""
import base64, io, os, urllib.parse
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSIN = 'Cordial Level | CENTURY 21 Arquitectos · AMI 11414'

CONSULTORES = [
    dict(slug='francisco', nome='Francisco Medeiros', primeiro='Francisco', apelido='Medeiros',
         foto='cordiallevel/img/francisco.jpg', tel='+351912706395', tel_txt='912 706 395',
         email='franciscomedeiros@century21.pt', ligar=True,
         ig='franciscodemedeirosconsultor', c21=None),
    dict(slug='casemiro', nome='Casemiro Ramos', primeiro='Casemiro', apelido='Ramos',
         foto='cordiallevel/img/casemiro.jpg', tel='+351935101667', tel_txt='935 101 667',
         email='cramos@century21.pt', ligar=True,
         ig=None, c21='https://www.century21.pt/consultores/cramos'),
]

IMOVEIS = [
    ('/cordiallevel/t3leca/', '/cordiallevel/t3leca/img/leca-37.jpg', 'T3 com 2 lugares de garagem', 'Leça da Palmeira', '550 000 €'),
    ('/cordiallevel/casaraofoz/', '/cordiallevel/casaraofoz/img/foz-f52.jpg', 'Moradia T4 com vista de mar', 'Foz do Douro', '875 000 €'),
    ('/cordiallevel/foco/', '/cordiallevel/foco/img/fc-00.jpg', 'T3 mobilado para arrendar', 'Foco, Porto', '1 400 €/mês'),
]

CSS = """*{box-sizing:border-box;margin:0;padding:0}body{background:#1B3A6B;color:#F7F5F0;font-family:Mulish,system-ui,sans-serif;min-height:100vh}
.w{max-width:460px;margin:0 auto;padding:0 20px 40px}.top{height:6px;background:#B8962E}
.lg{display:block;margin:30px auto 0;height:54px}.tag{text-align:center;color:#B8962E;font-weight:800;letter-spacing:.2em;font-size:11px;margin-top:12px}
.ph{display:block;margin:26px auto 0;width:128px;height:128px;border-radius:50%;object-fit:cover;border:3px solid #B8962E}
h1{font-family:'Cormorant Garamond',Georgia,serif;font-weight:600;text-align:center;font-size:40px;line-height:1.05;margin-top:14px}
.rl{text-align:center;color:#D9D3C4;font-size:15px;margin-top:6px}.in{text-align:center;color:#D9D3C4;font-size:15px;line-height:1.5;margin:14px 4px 4px}
.bt{display:flex;align-items:center;gap:14px;margin-top:12px;padding:14px 18px;border-radius:12px;background:#22467F;border:1px solid #2F5794;color:#F7F5F0;text-decoration:none;font-weight:800;font-size:17px}
.bt small{display:block;font-weight:600;font-size:13px;color:#C9D2E2;margin-top:2px}
.bt i{font-style:normal;width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;font-size:18px;background:#B8962E;color:#1B3A6B}
.bt.p{background:#B8962E;color:#1B3A6B;border:0}.bt.p small{color:#3a2f10}.bt.p i{background:#1B3A6B;color:#B8962E}
.sec{margin-top:28px;font-size:11px;letter-spacing:.2em;color:#B8962E;font-weight:800}
.im{display:flex;gap:12px;align-items:center;margin-top:12px;background:#F7F5F0;color:#1B3A6B;border-radius:12px;overflow:hidden;text-decoration:none}
.im img{width:112px;height:92px;object-fit:cover;flex:none}.im b{display:block;font-size:15px}.im span{font-size:13px;color:#4a5a75}
.im em{display:block;font-style:normal;font-family:'Cormorant Garamond',Georgia,serif;font-weight:600;font-size:22px;color:#B8962E}
.ft{text-align:center;color:#C9D2E2;font-size:12px;margin-top:30px;line-height:1.6}.ft a{color:#C9D2E2}"""


def vcard(c):
    a = Image.open(os.path.join(ROOT, c['foto'])).convert('RGB').resize((300, 300), Image.LANCZOS)
    b = io.BytesIO(); a.save(b, 'JPEG', quality=86)
    ph = base64.b64encode(b.getvalue()).decode()
    ph = '\r\n '.join(ph[i:i + 74] for i in range(0, len(ph), 74))
    L = ['BEGIN:VCARD', 'VERSION:3.0', f"N:{c['apelido']};{c['primeiro']};;;", f"FN:{c['nome']}",
         'ORG:Cordial Level | CENTURY 21 Arquitectos', 'TITLE:Consultor',
         f"TEL;TYPE=CELL,VOICE:{c['tel']}", f"EMAIL;TYPE=WORK:{c['email']}",
         f"URL:https://usinavideos.pt/cordiallevel/",
         'ADR;TYPE=WORK:;;;Porto;;;Portugal',
         'NOTE:Consultor Cordial Level | CENTURY 21 Arquitectos · AMI 11414. Imóveis no Grande Porto. Cartão: https://usinavideos.pt/cordiallevel/cartao/' + c['slug'] + '/',
         f'PHOTO;ENCODING=b;TYPE=JPEG:{ph}', 'END:VCARD']
    return '\r\n'.join(L) + '\r\n'


def page(c):
    msg = urllib.parse.quote(f"Olá {c['primeiro']}, recebi o seu cartão da Cordial Level.")
    wa = f"https://wa.me/{c['tel'].lstrip('+')}?text={msg}"
    u = '?utm_source=cartao_' + c['slug']
    B = []
    B.append(f'<a class="bt p" href="{wa}"><i>💬</i><span>WhatsApp<small>+351 {c["tel_txt"]}</small></span></a>')
    if c['ligar']:
        B.append(f'<a class="bt" href="tel:{c["tel"]}"><i>📞</i><span>Ligar<small>+351 {c["tel_txt"]} · chamada para a rede móvel nacional</small></span></a>')
    B.append(f'<a class="bt" href="/cordiallevel/cartao/{c["slug"]}/{c["slug"]}.vcf" download><i>👤</i><span>Guardar contacto<small>Adicionar aos contactos do telemóvel</small></span></a>')
    B.append(f'<a class="bt" href="mailto:{c["email"]}"><i>✉️</i><span>E-mail<small>{c["email"]}</small></span></a>')
    im = ''.join(f'<a class="im" href="{h}{u}"><img src="{s}" alt="{t}" loading="lazy"><div><b>{t}</b><span>{l}</span><em>{p}</em></div></a>' for h, s, t, l, p in IMOVEIS)
    S = [f'<a class="bt" href="/blog/uzu-vender-a-casa-e-continuar-a-viver-nela/{u}"><i>🏡</i><span>Venda a sua casa e continue a viver nela<small>Usufruto, em parceria com a UZU</small></span></a>',
         f'<a class="bt" href="/cordiallevel/avaliacao/{u}"><i>🏠</i><span>Quanto vale a sua casa?<small>Avaliação gratuita e sem compromisso</small></span></a>',
         f'<a class="bt" href="https://www.century21.pt/credito-habitacao"><i>🔑</i><span>Crédito habitação<small>A CENTURY 21 apoia na intermediação de crédito</small></span></a>',
         f'<a class="bt" href="/cordiallevel/{u}"><i>📁</i><span>Site Cordial Level<small>usinavideos.pt/cordiallevel · todos os imóveis</small></span></a>']
    R = []
    if c['ig']:
        R.append(f'<a class="bt" href="https://instagram.com/{c["ig"]}"><i>📸</i><span>Instagram<small>@{c["ig"]}</small></span></a>')
    if c['c21']:
        R.append(f'<a class="bt" href="{c["c21"]}"><i>🔎</i><span>Perfil CENTURY 21<small>century21.pt/consultores/cramos</small></span></a>')
    R.append('<a class="bt" href="https://instagram.com/cordiallevel"><i>📸</i><span>Cordial Level no Instagram<small>@cordiallevel</small></span></a>')
    R.append('<a class="bt" href="https://www.facebook.com/cordiallevel"><i>👍</i><span>Cordial Level no Facebook<small>facebook.com/cordiallevel</small></span></a>')
    R.append('<a class="bt" href="https://www.youtube.com/@CordialLevelPT"><i>▶️</i><span>Cordial Level no YouTube<small>Panorama Imobiliário · @CordialLevelPT</small></span></a>')
    desc = f"{c['nome']}, Consultor da Cordial Level | CENTURY 21 Arquitectos. Comprar, vender ou arrendar casa no Grande Porto. WhatsApp, contacto e imóveis em destaque."
    return f'''<!doctype html><html lang="pt-PT"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{c["nome"]} · Consultor · Cordial Level</title><meta name="description" content="{desc}"><meta name="robots" content="noindex">
<meta property="og:title" content="{c["nome"]} · Consultor Cordial Level"><meta property="og:description" content="Comprar, vender ou arrendar no Grande Porto · CENTURY 21 Arquitectos"><meta property="og:image" content="https://usinavideos.pt/cordiallevel/cartao/{c["slug"]}/og.jpg">
<link rel="icon" href="/img/logo/usina-simbolo-180.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Mulish:wght@600;800&display=swap">
<style>{CSS}</style></head><body><div class="top"></div><div class="w">
<img class="lg" src="/cordiallevel/img/logo-cordial-level-claro.png" alt="Cordial Level"><div class="tag">CENTURY 21 ARQUITECTOS</div>
<img class="ph" src="/cordiallevel/img/{c["slug"]}.jpg" alt="{c["nome"]}"><h1>{c["nome"]}</h1><div class="rl">Consultor · Grande Porto</div>
<p class="in">Comprar, vender ou arrendar casa, com acompanhamento do primeiro contacto à escritura.</p>
{chr(10).join(B)}
<div class="sec">IMÓVEIS EM DESTAQUE</div>{im}
<div class="sec">PARA QUEM VENDE E COMPRA</div>
{chr(10).join(S)}
<div class="sec">SIGA-NOS</div>
{chr(10).join(R)}
<div class="ft">{ASSIN}<br>A sua exigência, a nossa assinatura.<br>Cartão por <a href="/cartao/?utm_source=cartao_{c["slug"]}">Usina Vídeos</a></div></div></body></html>'''


for c in CONSULTORES:
    d = os.path.join(ROOT, 'cordiallevel/cartao', c['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page(c))
    open(os.path.join(d, c['slug'] + '.vcf'), 'w', newline='').write(vcard(c))
print('ok cartões cordial')
