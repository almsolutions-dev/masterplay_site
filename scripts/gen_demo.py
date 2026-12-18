#!/usr/bin/env python3
"""
Conteudo de demonstracao do MasterPlay (para o revisor da Play Store e para as capturas de tela).
Tudo e gerado aqui: filmes e episodios com a arte desenhada por scripts/gen_posters.py (zoom lento),
transmissoes com padroes animados do ffmpeg, titulos e programacao inventados. Nada de terceiros.

Ordem: python3 scripts/gen_posters.py -> node scripts/render.js demo -> python3 scripts/gen_demo.py

Uso:
  python3 scripts/gen_demo.py --base https://SEU-SITE/demo   (lista que o revisor usa)
  python3 scripts/gen_demo.py --base http://127.0.0.1:8099/demo --only-lists   (capturas locais)

Gera em demo/: lista.m3u, guia.xml, video/*.mp4, live/<canal>/index.m3u8 (HLS).
As capas e as imagens largas em PNG (demo/img/*.png) saem de scripts/render.js.
"""
import argparse, datetime, json, os, random, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = os.path.join(ROOT, 'demo')

LIVE = [
    # id, nome, cor, programas
    ('aquario', 'Aquário 24h', '#0077b6', ['Recife de Coral', 'Peixes do Fundo', 'Alimentação ao Vivo', 'Águas Calmas', 'Noite no Aquário']),
    ('estudio', 'Estúdio Lo-fi', '#b3127a', ['Lo-fi para Estudar', 'Sessão Acústica', 'Batidas da Madrugada', 'Café e Jazz', 'Chuva e Piano']),
    ('natureza', 'Janela da Natureza', '#1f6b3a', ['Amanhecer na Serra', 'Trilhas do Cerrado', 'Rio Abaixo', 'Pôr do Sol', 'Céu Estrelado']),
    ('cidade', 'Cidade em Movimento', '#e8553e', ['Ruas do Centro', 'Mercado da Manhã', 'Trânsito Leve', 'Luzes da Cidade', 'Madrugada Urbana']),
]

EPISODES = {
    'cronicas-da-serra': ['O Chamado', 'A Trilha Velha', 'Neblina'],
    'laboratorio-7': ['Protocolo Zero', 'Variáveis', 'Resultado'],
    'vizinhos': ['A Mudança', 'O Churrasco', 'A Reunião'],
    'expedicao-azul': ['Mar Aberto', 'Recifes', 'Profundezas'],
}


def ff(args):
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y'] + args, check=True)


def video(path, title, sub, color, style, seconds=20):
    """video 640x360 com fundo animado proprio e o titulo escrito"""
    if os.path.exists(path):
        return
    if style == 'mandel':
        src = f'mandelbrot=s=640x360:rate=25:start_scale=2.5:end_scale=0.4:end_pts={seconds*25}'
    elif style == 'life':
        src = f'life=s=320x180:mold=10:r=25:ratio=0.12:death_color=#000000:life_color={color},scale=640:360:flags=neighbor'
    else:
        src = f'cellauto=s=640x360:rule=110:r=25:full=0,colorkey=black:0.1:0.0,format=yuv420p'
    txt = title.replace(':', '\\:').replace("'", "\u2019")
    sub = sub.replace(':', '\\:')
    vf = (f"drawbox=x=0:y=ih-110:w=iw:h=110:color=black@0.55:t=fill,"
          f"drawtext=text='{txt}':fontcolor=white:fontsize=34:x=28:y=h-96,"
          f"drawtext=text='{sub}':fontcolor=white@0.75:fontsize=18:x=30:y=h-46")
    ff(['-f', 'lavfi', '-i', src, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', str(seconds),
        '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '48k', '-shortest', '-movflags', '+faststart', path])


def art_video(path, png, seconds, zoom_from=1.0):
    """filme/episodio: a arte larga da capa (demo/img/<slug>-wide.png) com um zoom bem lento e audio mudo"""
    ff(['-loop', '1', '-framerate', '15', '-i', png, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', str(seconds),
        '-vf', f"scale=1920:1080,zoompan=z='{zoom_from}+{0.35/(seconds*15):.8f}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=960x540:fps=15,format=yuv420p",
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30', '-g', '60', '-c:a', 'aac', '-b:a', '32k', '-shortest', '-movflags', '+faststart', path])


def hls(dirpath, title, color):
    """transmissao continua de demonstracao (HLS)"""
    os.makedirs(dirpath, exist_ok=True)
    if os.path.exists(os.path.join(dirpath, 'index.m3u8')):
        return
    tmp = os.path.join(dirpath, 'src.mp4')
    video(tmp, title, 'Transmissão de demonstração', color, 'life', 30)
    ff(['-i', tmp, '-c', 'copy', '-f', 'hls', '-hls_time', '6', '-hls_list_size', '0', '-hls_playlist_type', 'vod',
        '-hls_segment_filename', os.path.join(dirpath, 'seg%02d.ts'), os.path.join(dirpath, 'index.m3u8')])
    os.remove(tmp)


def guide(path):
    """XMLTV de hoje -6 h ate +7 dias (rodar de novo para atualizar)"""
    now = datetime.datetime.now(datetime.timezone.utc).replace(minute=0, second=0, microsecond=0)
    t0 = now - datetime.timedelta(hours=6)
    fmt = lambda t: t.strftime('%Y%m%d%H%M%S +0000')
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<tv generator-info-name="MasterPlay demo">']
    for cid, name, _, _ in LIVE:
        out.append(f'  <channel id="{cid}.demo"><display-name>{name}</display-name></channel>')
    for cid, name, _, progs in LIVE:
        rnd = random.Random(cid)
        t = t0
        i = rnd.randint(0, len(progs) - 1)
        while t < now + datetime.timedelta(days=7):
            dur = datetime.timedelta(minutes=rnd.choice([30, 45, 60, 90]))
            p = progs[i % len(progs)]
            out.append(f'  <programme start="{fmt(t)}" stop="{fmt(t + dur)}" channel="{cid}.demo"><title lang="pt">{p}</title>'
                       f'<desc lang="pt">Programação de demonstração do canal {name}.</desc></programme>')
            t += dur
            i += 1
    out.append('</tv>')
    with open(path, 'w') as f:
        f.write('\n'.join(out) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', required=True, help='endereco publico da pasta demo/ (sem barra no fim)')
    ap.add_argument('--only-lists', action='store_true', help='so reescreve lista.m3u e guia.xml')
    a = ap.parse_args()
    base = a.base.rstrip('/')
    cat = json.load(open(os.path.join(DEMO, 'catalogo.json')))
    os.makedirs(os.path.join(DEMO, 'video'), exist_ok=True)
    styles = ['mandel', 'life', 'cell']
    lines = [f'#EXTM3U url-tvg="{base}/guia.xml"']
    for cid, name, color, _ in LIVE:
        if not a.only_lists:
            hls(os.path.join(DEMO, 'live', cid), name, color)
        lines.append(f'#EXTINF:-1 tvg-id="{cid}.demo" tvg-logo="{base}/img/canal-{cid}.png" group-title="Transmissões",{name}')
        lines.append(f'{base}/live/{cid}/index.m3u8')
    for i, m in enumerate(c for c in cat if c['type'] == 'movie'):
        f = f"{m['slug']}.mp4"
        if not a.only_lists:
            art_video(os.path.join(DEMO, 'video', f), os.path.join(DEMO, 'img', m['slug'] + '-wide.png'), 480)
        lines.append(f'#EXTINF:-1 tvg-logo="{base}/img/{m["slug"]}.png" group-title="Filmes ({m["genre"]})",{m["title"]} ({m["year"]})')
        lines.append(f'{base}/video/{f}')
    for i, s in enumerate(c for c in cat if c['type'] == 'series'):
        for e, ep in enumerate(EPISODES[s['slug']], 1):
            f = f"{s['slug']}-s01e{e:02d}.mp4"
            if not a.only_lists:
                art_video(os.path.join(DEMO, 'video', f), os.path.join(DEMO, 'img', s['slug'] + '-wide.png'), 240, 1.0 + 0.15 * (e - 1))
            lines.append(f'#EXTINF:-1 tvg-logo="{base}/img/{s["slug"]}.png" group-title="Séries",{s["title"]} S01E{e:02d} {ep}')
            lines.append(f'{base}/video/{f}')
    with open(os.path.join(DEMO, 'lista.m3u'), 'w') as f:
        f.write('\n'.join(lines) + '\n')
    guide(os.path.join(DEMO, 'guia.xml'))
    print('lista:', os.path.join(DEMO, 'lista.m3u'), '·', (len(lines) - 1) // 2, 'itens')


if __name__ == '__main__':
    main()
