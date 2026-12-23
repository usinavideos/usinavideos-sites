"""Artes de frases do projeto Doe Sorrisos (1080x1350): mesmo modelo das frases do Freire Neto, com as cores e o logo do Doe Sorrisos."""
from playwright.sync_api import sync_playwright
import json,sys
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L=ROOT+'/img/logo/'
FA=ROOT+'/_tools/frases_assets/'
FX='/tmp/fx/'
for fn,u in (('Anton-Regular.ttf','ofl/anton/Anton-Regular.ttf'),('Oswald.ttf','ofl/oswald/Oswald%5Bwght%5D.ttf')):
    if not os.path.exists(FX+fn):
        os.makedirs(FX,exist_ok=True); import urllib.request; urllib.request.urlretrieve('https://raw.githubusercontent.com/google/fonts/main/'+u, FX+fn)
THEMES={'claro':dict(bg='#FFFCF5',fg='#17324D',ac='#C98A0B',logo=FA+'ds-logo-claro.png'),
        'escuro':dict(bg='#17324D',fg='#FFFCF5',ac='#F5B324',logo=FA+'ds-logo-escuro.png'),
        'ceu':dict(bg='linear-gradient(180deg,#7EC3EE 0%,#B5DEF7 62%,#DDF0FB 100%)',fg='#17324D',ac='#FFFFFF',logo=FA+'ds-logo-claro-t.png',nuvens=1,sombra=1),
        'ceu2':dict(bg='linear-gradient(180deg,#3F8FD2 0%,#69AEE3 60%,#9ACCF0 100%)',fg='#FFFFFF',ac='#FFD34D',logo=FA+'ds-logo-branco-t.png',nuvens=1)}
NUVEM='''<svg class="nv" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg"><defs><filter id="b"><feGaussianBlur stdDeviation="6"/></filter></defs>
<g fill="#fff" filter="url(#b)">
<g opacity=".5"><ellipse cx="820" cy="150" rx="190" ry="62"/><circle cx="760" cy="118" r="70"/><circle cx="860" cy="95" r="88"/><circle cx="950" cy="135" r="60"/></g>
<g opacity=".35"><ellipse cx="170" cy="300" rx="150" ry="44"/><circle cx="130" cy="275" r="50"/><circle cx="205" cy="258" r="64"/></g>
<g opacity=".4"><ellipse cx="900" cy="760" rx="210" ry="58"/><circle cx="840" cy="728" r="66"/><circle cx="935" cy="705" r="86"/><circle cx="1020" cy="740" r="56"/></g>
<g opacity=".55"><ellipse cx="200" cy="1110" rx="260" ry="70"/><circle cx="120" cy="1075" r="70"/><circle cx="230" cy="1045" r="100"/><circle cx="340" cy="1080" r="70"/></g>
</g></svg>'''
def html(lines, acc, t):
    Ls=''.join(('<div class="l sp"><span></span></div>' if x=='' else f'<div class="l{" a" if i in acc else ""}"><span>{x}</span></div>') for i,x in enumerate(lines))
    return f'''<html><head><style>
@font-face{{font-family:A;src:url(file:///tmp/fx/Anton-Regular.ttf)}}
@font-face{{font-family:O;src:url(file:///tmp/fx/Oswald.ttf)}}
html,body{{margin:0}}{('.l span{text-shadow:0 2px 14px rgba(23,50,77,.25)}' if t.get('sombra') else '')}body{{width:1080px;height:1350px;background:{t['bg']};position:relative;overflow:hidden;font-family:A}}
.q{{position:absolute;left:84px;top:40px;font-size:300px;line-height:1;color:{t['ac']}}}
.t{{position:absolute;left:84px;right:84px;top:300px;bottom:330px;display:flex;flex-direction:column;justify-content:center}}
.l{{line-height:1.1;color:{t['fg']};text-transform:uppercase;white-space:nowrap}}.l span{{display:inline-block}}
.nv{{position:absolute;inset:0;width:1080px;height:1350px}}.l.sp{{height:.45em}}.l.a{{color:{t['ac']}}}
.sig{{position:absolute;bottom:175px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:28px;font-family:O;font-weight:600;font-size:34px;letter-spacing:7px;color:{t['fg']};text-transform:uppercase}}
.sig i{{width:100px;height:5px;background:{t['ac']};display:block}}
.logos{{position:absolute;bottom:62px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:56px}}
.logos img.ds{{height:110px}}.logos img.u{{height:64px}}.logos img.m{{height:96px}}.logos b{{width:2px;height:60px;background:{t['fg']};opacity:.3}}
</style></head><body>{NUVEM if t.get('nuvens') else ''}<div class="q">&ldquo;</div><div class="t">{Ls}</div>
<div class="sig"><i></i>Freire Neto<i></i></div>
<div class="logos"><img class="ds" src="file://{t['logo']}"></div>
<script>
document.fonts.ready.then(()=>{{const box=document.querySelector('.t');const ls=[...document.querySelectorAll('.l')];let fs=260;const W=box.clientWidth;
function fit(){{ls.forEach(l=>l.style.fontSize=fs+'px');}}fit();
while((Math.max(...ls.map(l=>l.firstChild.offsetWidth))>W||box.scrollHeight>box.clientHeight)&&fs>60){{fs-=4;fit();}}document.body.dataset.ok=1}});
</script></body></html>'''
def render(items):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
        for out,lines,acc,theme in items:
            open('/tmp/frases_t.html','w').write(html(lines,acc,THEMES[theme])); pg.goto('file:///tmp/frases_t.html'); pg.wait_for_selector('body[data-ok]'); pg.wait_for_timeout(200); pg.screenshot(path=out)
        b.close()
if __name__=='__main__':
    # Uso: python3 _tools/frases.py saida.png claro|escuro 6,7 "Linha 1" "Linha 2" "" "Linha 4" ...
    # Linha vazia "" = espaço entre blocos. Índices (a contar de 0) = linhas na cor de destaque.
    out,theme,acc=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',') if x]
    render([(out,sys.argv[4:],acc,theme)])
