"""Atualiza na capa (index.html) a lista de serviços, os dados makesOffer e o destaque «Os nossos sites».
Uso: python3 _tools/capa_servicos.py && python3 _tools/tracking.py index.html"""
import importlib.util, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
sys.argv = [sys.argv[0], '--so-pt']
spec = importlib.util.spec_from_file_location('sv', os.path.join(H, 'servicos.py')); sv = importlib.util.module_from_spec(spec); spec.loader.exec_module(sv)
import icones, nossos_sites
FMT = {'video-fotografia-imoveis-porto': 'Fotos em 48 h, vídeo em 72 h', 'pagina-especial-imovel': 'Contactos direto para o consultor',
       'video-stands-concessionarios': 'Com o Motores e Ação', 'video-empresas-comercio': 'Horizontal e vertical',
       'marketing-clubes-eventos-desportivos': 'Mais de 20 anos de experiência', 'desporto-highlights-basquetebol': 'Highlights em 72 h',
       'redes-sociais': 'Instagram, Facebook, YouTube, TikTok', 'sites-landing-pages': 'Em várias línguas',
       'campanhas-anuncios': 'Meta Ads e Google Ads', 'identidade-visual-marca': 'Logótipo, manual e aplicações',
       'podcasts-diretos': 'YouTube, Spotify e redes'}
p = os.path.join(sv.ROOT, 'index.html'); s = open(p, encoding='utf-8').read()
shots = ''.join(f'\n    <a class="shot" href="/servicos/{q["slug"]}/"><h3 class="sh">{icones.svg(q["slug"])}<span>{sv.e(q["nome"])}</span></h3><p>{sv.e(sv.RESUMO[q["slug"]])}</p><span class="fmt">{FMT[q["slug"]]}</span></a>' for q in sv.PAGES)
s = re.sub(r'<div class="shots">.*?\n  </div>', lambda m: '<div class="shots">' + shots + '\n  </div>', s, count=1, flags=re.S)
m = re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@graph": \[\{"@type": \["Organization", "ProfessionalService"\].*?)</script>', s, re.S)
d = json.loads(m.group(1))
d['@graph'][0]['makesOffer'] = [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': q['nome'], 'url': f"https://usinavideos.pt/servicos/{q['slug']}/"}} for q in sv.PAGES]
s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False) + s[m.end(1):]
s = re.sub(r'<!--nossos-sites-->.*?<!--/nossos-sites-->\n?', '', s, flags=re.S)
k = s.rfind('<footer')
s = s[:k] + '<!--nossos-sites-->' + nossos_sites.bloco() + '<!--/nossos-sites-->\n' + s[k:]
open(p, 'w', encoding='utf-8').write(s)
print('capa atualizada')
