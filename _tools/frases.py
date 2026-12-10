"""Artes de frases do Freire Neto (1080x1350): aspas, texto condensado (Anton), destaque, assinatura e logos Usina + MEA."""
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
THEMES={'claro':dict(bg='#F4F1EA',fg='#141414',ac='#1E7B3A',usina=L+'usina-horizontal.svg',mea=FA+'mea-azul.png'),
        'escuro':dict(bg='#1B1A19',fg='#F4F1EA',ac='#E5AE29',usina=L+'usina-horizontal-claro.svg',mea=FA+'mea-branco.png')}
def html(lines, acc, t):
    Ls=''.join(('<div class="l sp"><span></span></div>' if x=='' else f'<div class="l{" a" if i in acc else ""}"><span>{x}</span></div>') for i,x in enumerate(lines))
    return f'''<html><head><style>
@font-face{{font-family:A;src:url(file:///tmp/fx/Anton-Regular.ttf)}}
@font-face{{font-family:O;src:url(file:///tmp/fx/Oswald.ttf)}}
html,body{{margin:0}}body{{width:1080px;height:1350px;background:{t['bg']};position:relative;overflow:hidden;font-family:A}}
.q{{position:absolute;left:84px;top:40px;font-size:300px;line-height:1;color:{t['ac']}}}
.t{{position:absolute;left:84px;right:84px;top:300px;bottom:330px;display:flex;flex-direction:column;justify-content:center}}
.l{{line-height:1.1;color:{t['fg']};text-transform:uppercase;white-space:nowrap}}.l span{{display:inline-block}}
.l.sp{{height:.45em}}.l.a{{color:{t['ac']}}}
.sig{{position:absolute;bottom:175px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:28px;font-family:O;font-weight:600;font-size:34px;letter-spacing:7px;color:{t['fg']};text-transform:uppercase}}
.sig i{{width:100px;height:5px;background:{t['ac']};display:block}}
.logos{{position:absolute;bottom:62px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:56px}}
.logos img.u{{height:64px}}.logos img.m{{height:96px}}.logos b{{width:2px;height:60px;background:{t['fg']};opacity:.3}}
</style></head><body><div class="q">&ldquo;</div><div class="t">{Ls}</div>
<div class="sig"><i></i>Freire Neto<i></i></div>
<div class="logos"><img class="u" src="file://{t['usina']}"><b></b><img class="m" src="file://{t['mea']}"></div>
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
