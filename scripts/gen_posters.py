#!/usr/bin/env python3
"""
Gera as capas de demonstracao (SVG) usadas no site, na lista de demonstracao e nas imagens da loja.
Titulos inventados e arte desenhada aqui (gradientes e formas): nada de terceiros, sem direitos autorais.

Uso: python3 scripts/gen_posters.py   -> assets/posters/<slug>.svg, assets/posters/<slug>-wide.svg (banner, sem texto) e demo/catalogo.json
"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'posters')

# (slug, titulo, tipo, ano, genero, nota, paleta [fundo1, fundo2, destaque], motivo)
CATALOG = [
    ('horizonte', 'Horizonte', 'movie', 2025, 'Aventura', 7.8, ['#0b1d3a', '#e8553e', '#ffd27a'], 'sun'),
    ('mare-alta', 'Maré Alta', 'movie', 2024, 'Drama', 7.1, ['#032b36', '#0f8fa0', '#c8f4ff'], 'waves'),
    ('cidade-neon', 'Cidade Neon', 'movie', 2025, 'Ficção científica', 8.2, ['#14002b', '#b3127a', '#36e0ff'], 'city'),
    ('floresta-silenciosa', 'Floresta Silenciosa', 'movie', 2023, 'Suspense', 6.9, ['#04140c', '#1f6b3a', '#c9f27a'], 'trees'),
    ('o-ultimo-verao', 'O Último Verão', 'movie', 2024, 'Romance', 7.4, ['#3b0d1a', '#f08a4b', '#ffe3b0'], 'sun'),
    ('rotas-do-sul', 'Rotas do Sul', 'movie', 2022, 'Documentário', 8.0, ['#1a1206', '#a8642a', '#ffd9a0'], 'mountains'),
    ('ceu-de-inverno', 'Céu de Inverno', 'movie', 2025, 'Família', 7.6, ['#0a1630', '#4b6fd6', '#e8f0ff'], 'stars'),
    ('farol', 'Farol', 'movie', 2023, 'Mistério', 7.0, ['#071018', '#2b4f6e', '#ffcf5a'], 'lighthouse'),
    ('cronicas-da-serra', 'Crônicas da Serra', 'series', 2025, 'Drama', 8.4, ['#120a1e', '#6b3fa0', '#f5c8ff'], 'mountains'),
    ('laboratorio-7', 'Laboratório 7', 'series', 2024, 'Ficção científica', 7.9, ['#001a1a', '#00a389', '#9dfff0'], 'orbits'),
    ('vizinhos', 'Vizinhos', 'series', 2025, 'Comédia', 7.3, ['#2a1400', '#ff9f1c', '#fff3d6'], 'city'),
    ('expedicao-azul', 'Expedição Azul', 'series', 2023, 'Documentário', 8.6, ['#001226', '#0077b6', '#90e0ef'], 'waves'),
]


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def motif(kind, c, rnd, W=600, H=900):
    out = []
    if kind == 'sun':
        out.append(f'<circle cx="{W*0.62}" cy="{H*0.42}" r="150" fill="{c[2]}" opacity=".92"/>')
        out.append(f'<circle cx="{W*0.62}" cy="{H*0.42}" r="230" fill="{c[2]}" opacity=".12"/>')
        for i in range(4):
            y = H * 0.58 + i * 46
            out.append(f'<rect x="0" y="{y:.0f}" width="{W}" height="{22 - i*3}" fill="{c[0]}" opacity=".55"/>')
    elif kind == 'waves':
        for i in range(7):
            y = H * 0.40 + i * 55
            amp = 26 + i * 4
            d = f'M0 {y} ' + ' '.join(f'Q {x+75} {y - amp if (x//150)%2==0 else y + amp} {x+150} {y}' for x in range(0, W, 150))
            out.append(f'<path d="{d} L{W} {H} L0 {H} Z" fill="{c[2] if i==0 else c[1]}" opacity="{0.10 + i*0.07:.2f}"/>')
    elif kind == 'city':
        x = 0
        while x < W:
            w = rnd.randint(50, 110)
            h = rnd.randint(180, 520)
            out.append(f'<rect x="{x}" y="{H*0.78-h:.0f}" width="{w-6}" height="{h}" fill="{c[0]}" opacity=".85"/>')
            for wy in range(int(H*0.78-h)+20, int(H*0.78)-10, 28):
                for wx in range(x+10, x+w-16, 18):
                    if rnd.random() < .45:
                        out.append(f'<rect x="{wx}" y="{wy}" width="8" height="12" fill="{c[2]}" opacity="{rnd.uniform(.4,.95):.2f}"/>')
            x += w
        out.append(f'<rect x="0" y="{H*0.78:.0f}" width="{W}" height="{H*0.22:.0f}" fill="{c[0]}"/>')
    elif kind == 'trees':
        for i in range(14):
            x = rnd.randint(-40, W)
            h = rnd.randint(260, 560)
            b = H * 0.8
            out.append(f'<path d="M{x} {b-h} L{x+70} {b} L{x-70} {b} Z" fill="{c[0]}" opacity="{rnd.uniform(.55,.95):.2f}"/>')
        out.append(f'<rect x="0" y="{H*0.8:.0f}" width="{W}" height="{H*0.2:.0f}" fill="{c[0]}"/>')
    elif kind == 'mountains':
        for j, (base, op) in enumerate([(0.55, .45), (0.66, .7), (0.78, .95)]):
            pts = [(0, H)]
            x = 0
            while x <= W + 100:
                pts.append((x, H*base - rnd.randint(40, 200) * (1 - j*0.25)))
                x += rnd.randint(90, 160)
            pts.append((W, H))
            d = 'M' + ' L'.join(f'{px:.0f} {py:.0f}' for px, py in pts) + ' Z'
            out.append(f'<path d="{d}" fill="{c[0] if j==2 else c[1]}" opacity="{op}"/>')
        out.append(f'<circle cx="{W*0.25}" cy="{H*0.25}" r="60" fill="{c[2]}" opacity=".8"/>')
    elif kind == 'stars':
        for _ in range(120):
            out.append(f'<circle cx="{rnd.randint(0,W)}" cy="{rnd.randint(0,int(H*0.75))}" r="{rnd.uniform(.8,2.8):.1f}" fill="{c[2]}" opacity="{rnd.uniform(.3,1):.2f}"/>')
        out.append(f'<circle cx="{W*0.7}" cy="{H*0.22}" r="70" fill="{c[2]}" opacity=".9"/><circle cx="{W*0.7+28}" cy="{H*0.22-16}" r="62" fill="{c[1]}" opacity=".9"/>')
        out.append(f'<path d="M0 {H*0.8} Q {W*0.3} {H*0.68} {W*0.6} {H*0.78} T {W} {H*0.74} L {W} {H} L 0 {H} Z" fill="#f4f8ff" opacity=".9"/>')
    elif kind == 'lighthouse':
        out.append(f'<path d="M{W*0.55} {H*0.30} L{W*1.2} {H*0.12} L{W*1.2} {H*0.48} Z" fill="{c[2]}" opacity=".18"/>')
        out.append(f'<path d="M{W*0.47} {H*0.78} L{W*0.51} {H*0.33} L{W*0.59} {H*0.33} L{W*0.63} {H*0.78} Z" fill="#e9eef2"/>')
        for k in range(3):
            y = H*0.42 + k*H*0.11
            out.append(f'<rect x="{W*0.47}" y="{y:.0f}" width="{W*0.16}" height="{H*0.04:.0f}" fill="#c0392b"/>')
        out.append(f'<rect x="{W*0.5}" y="{H*0.28:.0f}" width="{W*0.1}" height="{H*0.05:.0f}" fill="{c[2]}"/>')
        out.append(f'<path d="M0 {H*0.8} Q{W*0.5} {H*0.74} {W} {H*0.8} L{W} {H} L0 {H} Z" fill="{c[0]}"/>')
    elif kind == 'orbits':
        cx, cy = W*0.5, H*0.4
        for r in (80, 140, 200, 260):
            out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.42:.0f}" fill="none" stroke="{c[2]}" stroke-width="2" opacity=".5" transform="rotate(-18 {cx} {cy})"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="46" fill="{c[2]}"/>')
        for r, a in ((140, 30), (200, 200), (260, 120)):
            x = cx + r*math.cos(math.radians(a)); y = cy + r*0.42*math.sin(math.radians(a))
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="#fff"/>')
    return '\n  '.join(out)


def poster(slug, title, typ, year, genre, rating, c, kind):
    rnd = random.Random(slug)
    W, H = 600, 900
    words = title.upper().split()
    lines, cur = [], ''
    for w in words:
        if len(cur) + len(w) + 1 > 12 and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    lines.append(cur)
    size = 86 if max(len(l) for l in lines) <= 8 else 70
    y0 = H - 120 - (len(lines) - 1) * size
    text = ''.join(f'<text x="{W/2}" y="{y0 + i*size}" text-anchor="middle" font-family="Montserrat, Poppins, Arial Black, Arial, sans-serif" font-weight="900" font-size="{size}" letter-spacing="2" fill="#fff">{esc(l)}</text>' for i, l in enumerate(lines))
    tag = 'SÉRIE ORIGINAL DEMO' if typ == 'series' else 'UM FILME DEMO'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c[0]}"/><stop offset=".65" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[0]}"/></linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></linearGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#g)"/>
  {motif(kind, c, rnd)}
  <rect width="{W}" height="{H}" fill="url(#fade)"/>
  <text x="{W/2}" y="70" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" letter-spacing="6" fill="#fff" opacity=".75">{tag}</text>
  {text}
  <text x="{W/2}" y="{H-50}" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" letter-spacing="4" fill="#fff" opacity=".7">{year}</text>
</svg>
'''


def backdrop(slug, c, kind):
    """imagem larga do banner (16:9), sem texto: o app escreve o titulo por cima"""
    rnd = random.Random(slug + '-wide')
    W, H = 1280, 720
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c[0]}"/><stop offset=".7" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[0]}"/></linearGradient>
    <radialGradient id="glow" cx=".7" cy=".35" r=".6"><stop offset="0" stop-color="{c[2]}" stop-opacity=".25"/><stop offset="1" stop-color="{c[2]}" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="{W}" height="{H}" fill="url(#g)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  {motif(kind, c, rnd, W, H)}
</svg>
'''


def main():
    os.makedirs(OUT, exist_ok=True)
    meta = []
    for slug, title, typ, year, genre, rating, c, kind in CATALOG:
        with open(os.path.join(OUT, slug + '.svg'), 'w') as f:
            f.write(poster(slug, title, typ, year, genre, rating, c, kind))
        with open(os.path.join(OUT, slug + '-wide.svg'), 'w') as f:
            f.write(backdrop(slug, c, kind))
        meta.append({'slug': slug, 'title': title, 'type': typ, 'year': year, 'genre': genre, 'rating': rating, 'colors': c})
    with open(os.path.join(ROOT, 'demo', 'catalogo.json'), 'w') as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print(len(meta), 'capas em', OUT)


if __name__ == '__main__':
    main()
