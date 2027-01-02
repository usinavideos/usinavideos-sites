#!/usr/bin/env python3
"""Norte Basket: páginas de cobertura ao minuto.

  nb_cobertura.py gerar
  nb_cobertura.py add  <slug> --texto "..." [--periodo "2.º período"] [--placar 24-19] [--tipo cesto|foto|video|nota]
                       [--foto f.jpg] [--video v.mp4] [--legenda "..."] [--hora 21:14]
  nb_cobertura.py estado <slug> antes|direto|fim [--placar 64-69] [--periodo Intervalo] [--parciais "18-15,20-22"]

O ficheiro aominuto.json é a única fonte: a página aberta lê-o de 20 em 20 segundos.
"""
import argparse, datetime, json, os, re, subprocess, sys
from zoneinfo import ZoneInfo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nortebasket as nb
e = nb.e
DIR = os.path.join(nb.OUT, 'coberturas')
CRED = 'Freire Neto / Usina Vídeos'

COBERTURAS = [dict(
    slug='cdj-regio-moncao-9-janeiro-2027', casa='CDJ Régio', fora='Monção BC',
    prova='2.ª Divisão Masculina · Zona Norte', inicio='2027-01-09T21:00:00+00:00', data='2027-01-09', publicado='2027-01-08',
    dia='Sábado, 9 de janeiro de 2027', hora='21:00', local='Pavilhão de Desportos de Vila do Conde',
    titulo='CDJ Régio × Monção BC ao minuto',
    resumo='Siga o CDJ Régio × Monção BC, sábado, 9 de janeiro, às 21:00, em Vila do Conde: fotos, vídeos e comentários durante o jogo.',
    capa=('/nortebasket/img/fotos/regio-aves-20261212/10', 'Diogo Mendes (21) conduz o ataque do CDJ Régio frente ao CD Aves, a 12 de dezembro'),
    lead='Dois pontos separam as equipas: o CDJ Régio é 5.º e o Monção BC é 8.º, com um jogo a menos.',
    antes=[('Como chega o CDJ Régio', 'Soma 8 vitórias e 4 derrotas, com 20 pontos, os mesmos do Maia Basket B e do CAAS Padaria Ribeiro. Joga em casa a 9 e a 16 de janeiro.'),
           ('Como chega o Monção BC', 'Tem 7 vitórias e 4 derrotas, com 18 pontos. Nenhuma das quatro derrotas passou dos 11 pontos: 67-73 com o BC Valença, 54-65 com o UAA Aroso, 74-78 com o NCR Valongo e 65-68 com o CAAS.'),
           ('O adversário em comum', 'O Monção BC ganhou ao GDB Leça por 93-75. O CDJ Régio perdeu com a mesma equipa por 70-76.')],
    depois=[('CDJ Régio', 'Sáb., 16 jan. · 21:00', 'CDJ Régio × CAAS Padaria Ribeiro', 'Vila do Conde'),
            ('Monção BC', 'Sáb., 16 jan. · 19:00', 'BC Valença × Monção BC', 'Valença')],
    cls_data='28 dez. 2026')]

CSS = """<style>
.cbt{padding:40px 0 0;border-top:0}.cbt .wrap,.cbm .wrap{max-width:980px}
.cbt h1{font-size:clamp(34px,5vw,56px);margin:10px 0 20px}
.plc{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;gap:20px;background:var(--a2);border:1px solid var(--line);padding:28px 24px}
.plc .eq{font-family:var(--bc);font-weight:800;font-size:clamp(24px,4.6vw,44px);line-height:1;text-transform:uppercase}
.plc .eq~.eq{text-align:right}
.plc .nn{font-family:var(--bc);font-weight:800;font-size:clamp(44px,9vw,92px);line-height:1;font-variant-numeric:tabular-nums lining-nums;color:var(--bola);white-space:nowrap}
.plc .nn.h{color:var(--w)}
.plc .pe{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;justify-content:center;font-family:var(--bc);font-weight:600;font-size:19px;color:var(--mut)}
.plc .pe b{color:var(--w)}
.parc{width:100%;border-collapse:collapse;margin-top:16px;font-family:var(--bc);font-size:19px;font-variant-numeric:tabular-nums lining-nums}
.parc th,.parc td{padding:8px 6px;border-bottom:1px solid var(--line);text-align:right}.parc th:first-child,.parc td:first-child{text-align:left}.parc th{font-weight:600;font-size:15px;color:var(--mut)}
.cbm{padding:40px 0 72px;border-top:0}.cbm h2{font-size:32px;margin:0 0 8px}.cbm section,.cbm .blc{margin-top:48px;padding:0;border:0}
.mh{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:baseline;justify-content:space-between}
.mm{list-style:none;margin:20px 0 0;padding:0}
.mm li{display:grid;grid-template-columns:104px minmax(0,1fr);gap:16px;padding:20px 0;border-top:1px solid var(--line)}
.mm .q{font-family:var(--bc);font-weight:800;font-size:22px;line-height:1.1}.mm .q span{display:block;font-weight:600;font-size:15px;color:var(--mut);margin-top:4px}
.mm .r{font-family:var(--bc);font-weight:800;font-size:22px;color:var(--bola);font-variant-numeric:tabular-nums lining-nums;margin-bottom:4px}
.mm p{font-size:18px;white-space:pre-line}
.mm figure{margin:12px 0 0}.mm figure img{width:100%;height:auto;max-height:620px;object-fit:contain;background:var(--a2)}
.mm video{display:block;width:100%;max-width:400px;height:auto;max-height:720px;background:#000}
.mm figcaption{font-size:14px;color:var(--mut);margin-top:6px}
.mm li.novo{animation:nv 2.4s ease-out}@keyframes nv{from{background:rgba(232,119,46,.28)}to{background:transparent}}
.nvb{position:fixed;left:50%;transform:translateX(-50%);top:76px;z-index:30;border:0;cursor:pointer;min-height:44px;padding:0 20px;border-radius:999px;background:var(--bola);color:var(--k);font-family:var(--bc);font-weight:800;font-size:18px}.nvb[hidden]{display:none}
.vz{margin-top:20px;padding:20px 24px;background:var(--a2);border:1px solid var(--line)}
.dad{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:20px}.dad h3{font-size:24px;margin-bottom:8px}.dad p{font-size:16px;color:#D5DEEA}
.cpf{margin:20px 0 0}.cpf img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;object-position:50% 30%}.cpf figcaption{font-size:14px;color:var(--mut);margin-top:8px}
.cbm .cls td:nth-child(3),.cbm .cls td:nth-child(4),.cbm .cls td:nth-child(5){color:var(--mut)}
.cbm .cls td.e{padding-left:0}.nr{white-space:nowrap}
.cbm .cta{margin-top:48px;padding:32px;background:var(--a);display:flex;flex-direction:column;gap:14px;align-items:flex-start}.cbm .cta h2{margin:0}
@media(max-width:700px){.dad{grid-template-columns:minmax(0,1fr)}.plc{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 12px;padding:20px 16px}.plc .nn{grid-column:1/-1;grid-row:2;text-align:center;font-size:72px}.plc .pe{font-size:17px;text-align:center}.mm li{grid-template-columns:minmax(0,1fr);gap:8px}.mm .q{display:flex;gap:10px;align-items:baseline}.mm .q span{margin:0;font-size:17px}.cbm .cta{padding:24px}}
@media(prefers-reduced-motion:reduce){.mm li.novo{animation:none}}
</style>
"""

JS = """<script>(function(){
var URL_J='aominuto.json',mm=document.getElementById('mm'),av=document.getElementById('nvb'),sel=document.getElementById('sel');
var E=window.NB_ESTADO,vis=E.entradas.map(function(x){return x.id}),INI=Date.parse(E.inicio),busy=false;
function h(t){var d=document.createElement('div');d.textContent=t==null?'':t;return d.innerHTML.replace(/"/g,'&quot;')}
function li(x,novo){var m='';
if(x.foto)m='<figure data-lb-group><a href="'+h(x.foto)+'.jpg" data-lb data-cap="'+h(x.legenda||'')+'"><img src="'+h(x.foto)+'-t.jpg" alt="'+h(x.legenda||'')+'" width="'+(x.w||800)+'" height="'+(x.h||533)+'" loading="lazy"></a><figcaption>'+(x.legenda?h(x.legenda)+' · ':'')+'Foto: Freire Neto / Usina Vídeos</figcaption></figure>';
if(x.video)m='<figure><video controls playsinline preload="none" poster="'+h(x.video)+'.jpg"><source src="'+h(x.video)+'.mp4" type="video/mp4"></video><figcaption>'+(x.legenda?h(x.legenda)+' · ':'')+'Vídeo: Usina Vídeos</figcaption></figure>';
return '<li id="m'+h(x.id)+'"'+(novo?' class="novo"':'')+'><div class="q">'+h(x.hora)+(x.periodo?'<span>'+h(x.periodo)+'</span>':'')+'</div><div>'+(x.placar?'<div class="r">'+h(x.placar.replace('-','–'))+'</div>':'')+(x.texto?'<p>'+h(x.texto)+'</p>':'')+m+'</div></li>'}
function topo(d){var n=document.getElementById('nn'),p=document.getElementById('pe');
if(d.estado==='antes'){n.textContent=n.dataset.hora;n.className='nn h'}else{n.textContent=(d.placar||'0-0').replace('-',' – ');n.className='nn'}
if(d.estado==='direto')p.innerHTML='<span class="live">Ao minuto</span><b>'+h(d.periodo||'')+'</b>';
else if(d.estado==='fim')p.innerHTML='<b>Resultado final</b>';
var t=document.getElementById('parc');if(d.parciais&&d.parciais.length){var a='',b='',c='';d.parciais.forEach(function(x,i){var s=x.split('-');c+='<th>'+(i<4?(i+1)+'.º':'P'+(i-3))+'</th>';a+='<td>'+h(s[0])+'</td>';b+='<td>'+h(s[1])+'</td>'});t.hidden=false;t.innerHTML='<thead><tr><th>Parciais</th>'+c+'</tr></thead><tbody><tr><td>'+h(d.casa)+'</td>'+a+'</tr><tr><td>'+h(d.fora)+'</td>'+b+'</tr></tbody>'}}
function pinta(d){var novos=d.entradas.filter(function(x){return vis.indexOf(x.id)<0});
var ch=JSON.stringify(d.entradas)!==JSON.stringify(E.entradas);topo(d);if(!ch){E=d;return}
var toca=[].some.call(mm.querySelectorAll('video'),function(v){return !v.paused});
if(toca||!document.getElementById('lb').hidden){E.estado=d.estado;return}
E=d;
var y=mm.getBoundingClientRect().top,alt=mm.offsetHeight;
mm.innerHTML=d.entradas.map(function(x){return li(x,vis.indexOf(x.id)<0)}).join('');
document.getElementById('vz').hidden=d.entradas.length>0;
vis=d.entradas.map(function(x){return x.id});if(window.NBLB)NBLB(mm);
if(novos.length&&y<-120){window.scrollBy(0,mm.offsetHeight-alt);av.textContent=novos.length===1?'1 novidade':novos.length+' novidades';av.hidden=false}}
function ler(){if(busy||document.hidden)return;busy=true;fetch(URL_J+'?t='+Date.now(),{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){sel.textContent='';pinta(d)}).catch(function(){sel.textContent='Sem ligação. A tentar outra vez.'}).then(function(){busy=false})}
function passo(){var f=INI-Date.now();return E.estado==='direto'||(E.estado==='antes'&&f<7200000&&f>-14400000)?20000:120000}
(function roda(){setTimeout(function(){if(E.estado!=='fim'||Date.now()-INI<172800000)ler();roda()},passo())})();
document.addEventListener('visibilitychange',function(){if(!document.hidden)ler()});
av.addEventListener('click',function(){av.hidden=true;document.getElementById('minuto').scrollIntoView()});
window.addEventListener('scroll',function(){if(mm.getBoundingClientRect().top>-40)av.hidden=true},{passive:true});
ler();})();</script>
"""


def ficheiro(slug):
    return os.path.join(DIR, slug, 'aominuto.json')


def ler(c):
    p = ficheiro(c['slug'])
    if os.path.exists(p):
        return json.load(open(p))
    return dict(estado='antes', casa=c['casa'], fora=c['fora'], inicio=c['inicio'], placar='', periodo='', parciais=[], entradas=[])


def gravar(c, d):
    os.makedirs(os.path.join(DIR, c['slug']), exist_ok=True)
    json.dump(d, open(ficheiro(c['slug']), 'w'), ensure_ascii=False, indent=1)


def linha(x):
    m = ''
    leg = (e(x['legenda']) + ' · ') if x.get('legenda') else ''
    if x.get('foto'):
        m = (f'<figure data-lb-group><a href="{x["foto"]}.jpg" data-lb data-cap="{e(x.get("legenda", ""))}"><img src="{x["foto"]}-t.jpg" alt="{e(x.get("legenda", ""))}" '
             f'width="{x.get("w", 800)}" height="{x.get("h", 533)}" loading="lazy"></a><figcaption>{leg}Foto: {CRED}</figcaption></figure>')
    if x.get('video'):
        m = (f'<figure><video controls playsinline preload="none" poster="{x["video"]}.jpg"><source src="{x["video"]}.mp4" type="video/mp4"></video>'
             f'<figcaption>{leg}Vídeo: Usina Vídeos</figcaption></figure>')
    per = f'<span>{e(x["periodo"])}</span>' if x.get('periodo') else ''
    pl = f'<div class="r">{e(x["placar"].replace("-", "–"))}</div>' if x.get('placar') else ''
    tx = f'<p>{e(x["texto"])}</p>' if x.get('texto') else ''
    return f'<li id="m{x["id"]}"><div class="q">{e(x["hora"])}{per}</div><div>{pl}{tx}{m}</div></li>'


def pagina(c, d):
    url = f'{nb.BASE}coberturas/{c["slug"]}/'
    img = 'https://usinavideos.pt' + c['capa'][0] + '.jpg'
    ev = {"@type": "SportsEvent", "name": f'{c["casa"]} × {c["fora"]}', "startDate": c['inicio'], "sport": "Basketball", "eventStatus": "https://schema.org/EventScheduled",
          "location": {"@type": "Place", "name": c['local'], "address": {"@type": "PostalAddress", "addressLocality": "Vila do Conde", "addressCountry": "PT"}},
          "homeTeam": {"@type": "SportsTeam", "name": c['casa']}, "awayTeam": {"@type": "SportsTeam", "name": c['fora']}}
    fim = (datetime.datetime.fromisoformat(c['inicio']) + datetime.timedelta(hours=3)).isoformat()
    ld = {"@context": "https://schema.org", "@type": "LiveBlogPosting", "headline": c['titulo'], "description": c['resumo'], "url": url, "inLanguage": "pt-PT",
          "datePublished": c['publicado'], "coverageStartTime": c['inicio'], "coverageEndTime": fim, "image": [img], "about": ev,
          "author": {"@type": "Person", "name": "Freire Neto"}, "publisher": nb.ORG,
          "liveBlogUpdate": [{"@type": "BlogPosting", "headline": (x.get('texto') or x.get('legenda') or 'Atualização')[:100], "datePublished": x['iso'],
                              "articleBody": x.get('texto') or x.get('legenda', '')} for x in d['entradas']]}
    antes = d['estado'] == 'antes'
    num = c['hora'] if antes else (d.get('placar') or '0-0').replace('-', ' – ')
    pe = (f'<b>{e(c["dia"])}</b><span>{e(c["local"])}</span>' if antes else
          (f'<span class="live">Ao minuto</span><b>{e(d.get("periodo", ""))}</b>' if d['estado'] == 'direto' else '<b>Resultado final</b>'))
    dados = ''.join(f'<div><h3>{e(t)}</h3><p>{re.sub(r'(\d+-\d+)', r'<span class="nr">\1</span>', e(p))}</p></div>' for t, p in c['antes'])
    cls = ''.join(f'<tr{" class=\"hl\"" if t in (c["casa"], c["fora"]) else ""}><td class="p">{i}</td><td class="e">{e(t)}</td><td>{j}</td><td>{v}</td><td>{dd}</td><td class="pts">{p}</td></tr>'
                  for i, (t, j, v, dd, p) in enumerate(nb.CLS_2M_A, 1) if i <= 10)
    prox = ''.join(f'<li><div class="d">{e(q.split(" · ")[0])}<span>{e(q.split(" · ")[1])}</span></div><div><div class="j">{e(j)}</div><span class="meta">{e(l)}</span></div></li>' for _, q, j, l in c['depois'])
    estado = json.dumps(d, ensure_ascii=False).replace('<', '\\u003c')
    lb = ("<script>window.NBLB=function(r){r.querySelectorAll('[data-lb-group]').forEach(function(g){g.querySelectorAll('a[data-lb]').forEach(function(a){"
          "a.addEventListener('click',function(ev){ev.preventDefault();var b=document.getElementById('lb'),i=b.querySelector('img');i.src=a.getAttribute('href');i.alt=a.dataset.cap||'';"
          "b.querySelector('figcaption').textContent=(a.dataset.cap?a.dataset.cap+' · ':'')+'Foto: Freire Neto / Usina Vídeos';b.hidden=false;document.body.style.overflow='hidden';b.querySelector('.lb-x').focus()})})})}</script>\n")
    body = f"""{nb.nav('../../', 'Coberturas')}
<main>
<section class="cbt"><div class="wrap">
<span class="tag">{e(c['prova'])}</span>
<h1>{e(c['titulo'])}</h1>
<div class="plc"><div class="eq">{e(c['casa'])}</div><div class="nn{' h' if antes else ''}" id="nn" data-hora="{c['hora']}" aria-live="polite">{num}</div><div class="eq">{e(c['fora'])}</div><div class="pe" id="pe">{pe}</div></div>
<table class="parc" id="parc" hidden></table>
</div></section>
<div class="cbm"><div class="wrap">
<div id="minuto"><div class="mh"><h2>O jogo ao minuto</h2><span class="mut" id="sel" role="status"></span></div>
<div class="vz" id="vz"{' hidden' if d['entradas'] else ''}><p>A partir das 20:30, entram aqui fotografias, vídeos curtos e comentários do pavilhão. Não precisa de atualizar a página.</p></div>
<ol class="mm" id="mm">{''.join(linha(x) for x in d['entradas'])}</ol></div>
<div class="blc"><h2>Antes do jogo</h2><p class="mut">{e(c['lead'])}</p>
<figure class="cpf"><img src="{c['capa'][0]}.jpg" alt="{e(c['capa'][1])}" width="1800" height="1013"><figcaption>{e(c['capa'][1])} · Foto: {CRED}</figcaption></figure>
<div class="dad">{dados}</div><p class="src">Dados: FPB, a {e(c['cls_data'])}</p></div>
<div class="blc"><div class="scroll"><table class="cls"><caption>Classificação · 10 primeiros</caption><thead><tr><th>#</th><th>Equipa</th><th>J</th><th>V</th><th>D</th><th>Pts</th></tr></thead><tbody>{cls}</tbody></table></div><p class="src">Fonte: FPB, a {e(c['cls_data'])}</p></div>
<div class="blc"><h2>O jogo seguinte</h2><ul class="agenda" style="margin-top:16px">{prox}</ul></div>
{nb.partilha(c['titulo'], url)}
<div class="cta"><h2>Quero uma cobertura assim</h2><p class="mut">Fotografias, vídeos e comentários do seu jogo, publicados enquanto a bola está em campo.</p><a class="btn p" href="{nb.wa('a cobertura ao minuto de um jogo do meu clube')}">{nb.WA_SVG}Falar por WhatsApp</a></div>
</div></div>
<button class="nvb" id="nvb" type="button" hidden></button>
</main>
<script>window.NB_ESTADO={estado};</script>
"""
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' + CSS
    f = nb.footer().replace('</body>', lb + JS + '</body>')
    return nb.head(c['titulo'] + ' · Norte Basket', c['resumo'], url, extra, img=img) + body + nb.rede() + f


def gerar(c):
    d = ler(c)
    gravar(c, d)
    p = os.path.join(DIR, c['slug'], 'index.html')
    open(p, 'w').write(pagina(c, d))
    subprocess.run([sys.executable, os.path.join(nb.ROOT, '_tools', 'tracking.py'), os.path.relpath(p, nb.ROOT)], cwd=nb.ROOT, check=True, stdout=subprocess.DEVNULL)
    return p


def main():
    a = argparse.ArgumentParser(); s = a.add_subparsers(dest='c', required=True)
    s.add_parser('gerar')
    x = s.add_parser('add'); x.add_argument('slug')
    for k in ('texto', 'periodo', 'placar', 'foto', 'video', 'legenda', 'hora'):
        x.add_argument('--' + k, default='')
    y = s.add_parser('estado'); y.add_argument('slug'); y.add_argument('estado', choices=['antes', 'direto', 'fim'])
    for k in ('placar', 'periodo', 'parciais'):
        y.add_argument('--' + k, default='')
    o = a.parse_args()
    if o.c == 'gerar':
        for c in COBERTURAS:
            print(gerar(c))
        return
    c = next(c for c in COBERTURAS if c['slug'] == o.slug); d = ler(c)
    if o.c == 'estado':
        d['estado'] = o.estado
        d['placar'] = o.placar or d['placar']; d['periodo'] = o.periodo or d['periodo']
        if o.parciais:
            d['parciais'] = [p.strip() for p in o.parciais.split(',')]
    else:
        agora = datetime.datetime.now(ZoneInfo('Europe/Lisbon'))
        n = max([int(z['id']) for z in d['entradas']] or [0]) + 1
        r = dict(id=str(n), hora=o.hora or agora.strftime('%H:%M'), iso=agora.isoformat(timespec='seconds'),
                 periodo=o.periodo or (d['periodo'] if d['estado'] == 'direto' else ''), placar=o.placar, texto=o.texto, legenda=o.legenda)
        pasta = os.path.join(DIR, c['slug'], 'm'); os.makedirs(pasta, exist_ok=True)
        base = f'/nortebasket/coberturas/{c["slug"]}/m/{n:03d}'; loc = os.path.join(pasta, f'{n:03d}')
        if o.foto:
            from PIL import Image, ImageOps
            im = ImageOps.exif_transpose(Image.open(o.foto)).convert('RGB')
            g = im.copy(); g.thumbnail((1800, 1800)); g.save(loc + '.jpg', quality=84, optimize=True)
            t = im.copy(); t.thumbnail((1000, 1000)); t.save(loc + '-t.jpg', quality=80, optimize=True)
            r.update(foto=base, w=t.width, h=t.height)
        if o.video:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', o.video, '-t', '60', '-vf', "scale='if(gt(iw,ih),1280,720)':-2", '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '27',
                            '-c:a', 'aac', '-b:a', '96k', '-map_metadata', '-1', '-movflags', '+faststart', loc + '.mp4'], check=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.5', '-i', loc + '.mp4', '-frames:v', '1', loc + '.jpg'], check=True)
            r.update(video=base)
        d['entradas'].insert(0, {k: v for k, v in r.items() if v})
        if o.placar:
            d['placar'] = o.placar
        if o.periodo:
            d['periodo'] = o.periodo
    gravar(c, d)
    print(gerar(c), '·', len(d['entradas']), 'entradas ·', d['estado'], d['placar'])


if __name__ == '__main__':
    main()
