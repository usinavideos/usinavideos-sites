#!/usr/bin/env python3
"""Editor de vídeo IA da Usina Vídeos.

Faz num só passo o que um editor faria num Reel de fala:
  1. transcreve (faster-whisper small, modelo local em /tmp/whisper-small);
  2. corta as pausas mais longas que --pausa;
  3. põe na vertical 1080x1920 (vídeo horizontal: recorte sobre fundo desfocado);
  4. legenda palavra a palavra, com a palavra falada destacada na cor da marca;
  5. gancho nos primeiros segundos, logo da marca e cartão final;
  6. gera um storyboard (PNG) para aprovar antes de publicar.

Uso:
  python3 editor_ia.py entrada.mp4 saida.mp4 --marca mea --gancho "O ARGO X É HÍBRIDO?" \
      --fim "Matéria completa · motoreseacao.com" --fix "leiga=liga" --fix "Virabergim=virabrequim"

Marcas: mea, usina, cordial, nortebasket (ver ESTILOS).
"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np

FX = '/tmp/fx/'
REPO = os.environ.get('USINA_REPO', '/home/claude/pub')
ESTILOS = {
    'mea': dict(font='Barlow Condensed ExtraBold', fontfile=FX + 'BarlowCondensed-ExtraBold.ttf', size=96,
                cor='&H00FFFFFF', destaque='&H0000D4FF', contorno='&H00000000', gancho_bg='&H00E06F1E',
                logo=REPO + '/_tools/frases_assets/mea-branco.png', logo_h=150,
                fim='Matéria completa · motoreseacao.com', maiusculas=True),
    'usina': dict(font='Anton', fontfile=FX + 'Anton-Regular.ttf', size=92,
                  cor='&H00F1F4F4', destaque='&H0029AEE5', contorno='&H001F1E21', gancho_bg='&H005CB13E',
                  logo=REPO + '/img/logo/usina-horizontal-1200.png', logo_h=90,
                  fim='usinavideos.pt · @usina.videos', maiusculas=True),
    'cordial': dict(font='Mulish', fontfile=FX + 'Mulish.ttf', size=78,
                    cor='&H00F0F5F7', destaque='&H002E96B8', contorno='&H006B3A1B', gancho_bg='&H006B3A1B',
                    logo=REPO + '/cordiallevel/img/logo-cordial-level-claro.png', logo_h=150,
                    fim='Cordial Level | CENTURY 21 Arquitectos · AMI 11414', maiusculas=False),
    'nortebasket': dict(font='Barlow Condensed ExtraBold', fontfile=FX + 'BarlowCondensed-ExtraBold.ttf', size=96,
                        cor='&H00FFFFFF', destaque='&H002E77E8', contorno='&H00291608', gancho_bg='&H005A3216',
                        logo=REPO + '/img/logo/nb-logo-512.png', logo_h=160,
                        fim='usinavideos.pt/nortebasket', maiusculas=True),
}


def sh(*a, **k):
    r = subprocess.run(a, capture_output=True, text=k.pop('text', True), **k)
    if r.returncode:
        sys.exit(f'Erro em {a[0]}: {r.stderr[-1500:]}')
    return r.stdout


def probe(f):
    j = json.loads(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height',
                      '-of', 'json', f))
    v = next(s for s in j['streams'] if s['codec_type'] == 'video')
    return float(j['format']['duration']), v['width'], v['height']


def transcrever(f, fixes):
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    m = WhisperModel('/tmp/whisper-small', device='cpu', compute_type='int8', cpu_threads=2)
    segs, _ = m.transcribe(a, beam_size=1, vad_filter=True, language='pt', word_timestamps=True)
    words = []
    for s in segs:
        for w in s.words:
            t = w.word.strip()
            for k, v in fixes.items():
                t = re.sub(rf'\b{re.escape(k)}\b', v, t, flags=re.I)
            if t:
                words.append(dict(t=t, a=w.start, b=w.end))
    return words


def cortes(words, dur, pausa, margem=0.08):
    """Segmentos a manter: tudo menos as pausas > pausa entre palavras."""
    if not words:
        return [(0, dur)]
    seg = [[max(0, words[0]['a'] - margem), words[0]['b'] + margem]]
    for w in words[1:]:
        if w['a'] - seg[-1][1] > pausa:
            seg.append([w['a'] - margem, w['b'] + margem])
        else:
            seg[-1][1] = w['b'] + margem
    seg[-1][1] = min(dur, seg[-1][1] + 0.4)
    return [(round(a, 3), round(b, 3)) for a, b in seg]


def remap(t, seg):
    """Tempo original -> tempo no vídeo cortado."""
    acc = 0
    for a, b in seg:
        if t < a:
            return acc
        if t <= b:
            return acc + t - a
        acc += b - a
    return acc


def blocos(words, maxw=3):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or re.search(r'[.,!?;:]$', w['t']):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'


def ass(words, seg, est, gancho, fim, total, y_leg):
    E = est; up = (lambda s: s.upper()) if E['maiusculas'] else (lambda s: s)
    L = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 2', '',
         '[V4+ Styles]',
         'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, '
         'Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
         f"Style: Leg,{E['font']},{E['size']},{E['cor']},{E['cor']},{E['contorno']},&H80000000,0,0,0,0,100,100,0,0,1,7,2,2,60,60,{1920 - y_leg},1",
         f"Style: Gancho,{E['font']},{int(E['size'] * 1.05)},&H00FFFFFF,&H00FFFFFF,{E['gancho_bg']},{E['gancho_bg']},0,0,0,0,100,100,0,0,3,22,0,8,70,70,170,1",
         f"Style: Fim,{E['font']},{int(E['size'] * .62)},&H00FFFFFF,&H00FFFFFF,{E['gancho_bg']},{E['gancho_bg']},0,0,0,0,100,100,0,0,3,20,0,8,70,70,170,1",
         '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
    bls = blocos(words)
    for j, bl in enumerate(bls):
        nxt = remap(bls[j + 1][0]['a'], seg) if j + 1 < len(bls) else total
        for i, w in enumerate(bl):
            a = remap(w['a'], seg); b = remap(bl[i + 1]['a'], seg) if i + 1 < len(bl) else min(remap(w['b'], seg) + 0.25, nxt)
            b = max(b, a + 0.05)
            txt = ' '.join((r'{\c' + E['destaque'] + '}' + up(x['t']) + r'{\c' + E['cor'] + '}') if x is w else up(x['t']) for x in bl)
            L.append(f'Dialogue: 0,{ts(a)},{ts(b)},Leg,,0,0,0,,{{\\fad(40,0)}}{txt}')
    if gancho:
        L.append(f'Dialogue: 1,{ts(0)},{ts(min(3.8, total))},Gancho,,0,0,0,,{{\\fad(0,200)}}{up(gancho)}')
    if fim:
        L.append(f'Dialogue: 1,{ts(max(0, total - 3))},{ts(total)},Fim,,0,0,0,,{{\\fad(200,0)}}{fim}')
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('entrada'); ap.add_argument('saida')
    ap.add_argument('--marca', default='usina', choices=ESTILOS)
    ap.add_argument('--gancho', default=''); ap.add_argument('--fim', default=None)
    ap.add_argument('--pausa', type=float, default=0.45, help='corta silêncios maiores que isto (s); 0 = não cortar')
    ap.add_argument('--fix', action='append', default=[], help='correção da transcrição, ex.: leiga=liga')
    ap.add_argument('--y-legenda', type=int, default=1480, help='altura (px) da base da legenda')
    ap.add_argument('--sem-logo', action='store_true')
    o = ap.parse_args()
    E = ESTILOS[o.marca]; fim = E['fim'] if o.fim is None else o.fim
    fixes = dict(x.split('=', 1) for x in o.fix)
    dur, W, H = probe(o.entrada)
    print('A transcrever…', flush=True)
    words = transcrever(o.entrada, fixes)
    seg = cortes(words, dur, o.pausa) if o.pausa > 0 else [(0, dur)]
    total = sum(b - a for a, b in seg)
    print(f'{len(words)} palavras · {len(seg)} segmentos · {dur:.1f}s -> {total:.1f}s', flush=True)
    tmp = tempfile.mkdtemp()
    open(f'{tmp}/leg.ass', 'w').write(ass(words, seg, E, o.gancho, fim, total, o.y_legenda))
    open(os.path.splitext(o.saida)[0] + '.txt', 'w').write(' '.join(w['t'] for w in words))
    # cortes
    parts = ''.join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];"
                    for i, (a, b) in enumerate(seg))
    parts += ''.join(f'[v{i}][a{i}]' for i in range(len(seg))) + f'concat=n={len(seg)}:v=1:a=1[vc][ac];'
    # vertical
    if W / H > 0.6:
        parts += ('[vc]split[f][b];[b]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,'
                  'scale=270:480,boxblur=10,scale=1080:1920,eq=brightness=-0.12[bg];'
                  '[f]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-120[vv];')
    else:
        parts += '[vc]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920[vv];'
    inputs = ['-i', o.entrada]
    if not o.sem_logo and os.path.exists(E['logo']):
        inputs += ['-i', E['logo']]
        parts += f"[1:v]scale=-1:{E['logo_h']}[lg];[vv][lg]overlay=W-w-50:60[vl];"
        last = 'vl'
    else:
        last = 'vv'
    parts += f"[{last}]ass={tmp}/leg.ass:fontsdir={FX}[vo];[ac]loudnorm=I=-14:TP=-1.5:LRA=11[ao]"
    print('A exportar…', flush=True)
    sh('ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', parts, '-map', '[vo]', '-map', '[ao]',
       '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p',
       '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', o.saida)
    # storyboard
    from PIL import Image
    bl = blocos(words); n = min(12, len(bl)) or 1
    pick = [bl[int(i * len(bl) / n)] for i in range(n)] if bl else []
    tiles = []
    for b in pick:
        t = remap((b[0]['a'] + b[-1]['b']) / 2, seg)
        png = f'{tmp}/sb{len(tiles)}.png'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', o.saida, '-frames:v', '1',
                        '-vf', 'scale=270:480', png])
        if os.path.exists(png):
            tiles.append(Image.open(png))
    if tiles:
        cols = 6; rows = (len(tiles) + cols - 1) // cols
        sb = Image.new('RGB', (cols * 270, rows * 480), 'black')
        for i, im in enumerate(tiles):
            sb.paste(im, ((i % cols) * 270, (i // cols) * 480))
        sb.save(os.path.splitext(o.saida)[0] + '-storyboard.jpg', quality=82)
    print('Pronto:', o.saida)


if __name__ == '__main__':
    main()
