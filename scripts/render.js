#!/usr/bin/env node
'use strict';
/*
 * Gera as imagens PNG com o Chrome headless (sem dependencias):
 *   node scripts/render.js demo    -> demo/img/*.png (capas e logos dos canais da lista de demonstracao)
 *   node scripts/render.js store   -> assets/store/*.png (icone, grafico de recursos, banner da TV e
 *                                     capturas emolduradas a partir de assets/screens/*.png)
 */
const fs = require('fs'), path = require('path'), { spawn } = require('child_process'), os = require('os');
const ROOT = path.dirname(__dirname);
const CHROME = process.env.CHROME || '/usr/bin/google-chrome';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function browser() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'mp-render-'));
  const proc = spawn(CHROME, ['--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--remote-debugging-port=0', '--user-data-dir=' + dir, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  const ws = await new Promise((resolve, reject) => {
    let buf = '';
    proc.stderr.on('data', (d) => { buf += d; const m = /DevTools listening on (ws:\S+)/.exec(buf); if (m) resolve(m[1]); });
    setTimeout(() => reject(new Error('chrome não abriu')), 20000);
  });
  const port = new URL(ws).port;
  const tabs = await fetch('http://127.0.0.1:' + port + '/json').then((r) => r.json());
  const sock = new WebSocket(tabs.find((t) => t.type === 'page').webSocketDebuggerUrl);
  await new Promise((r) => (sock.onopen = r));
  let id = 0; const wait = new Map();
  sock.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && wait.has(d.id)) { wait.get(d.id)(d); wait.delete(d.id); } };
  const send = (method, params = {}) => new Promise((r) => { const i = ++id; wait.set(i, r); sock.send(JSON.stringify({ id: i, method, params })); });
  await send('Page.enable');
  return {
    async shot(html, w, h, out, scale = 1) {
      const file = path.join(dir, 'p.html');
      fs.writeFileSync(file, html);
      await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: scale, mobile: false });
      await send('Page.navigate', { url: 'file://' + file });
      await sleep(700);
      const r = await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: w, height: h, scale: 1 } });
      fs.mkdirSync(path.dirname(out), { recursive: true });
      fs.writeFileSync(out, Buffer.from(r.result.data, 'base64'));
      console.log('ok', path.relative(ROOT, out), w * scale + 'x' + h * scale);
    },
    // pagina de verdade (ex.: o painel do servidor de demonstracao): abre, roda `js` e captura
    async shotUrl(url, w, h, out, js = '', waitMs = 1500) {
      await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: false });
      await send('Page.navigate', { url });
      await sleep(waitMs);
      if (js) { await send('Runtime.evaluate', { expression: js, awaitPromise: true }); await sleep(waitMs); }
      const r = await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: w, height: h, scale: 1 } });
      fs.mkdirSync(path.dirname(out), { recursive: true });
      fs.writeFileSync(out, Buffer.from(r.result.data, 'base64'));
      console.log('ok', path.relative(ROOT, out), w + 'x' + h);
    },
    eval(js) { return send('Runtime.evaluate', { expression: js, awaitPromise: true }); },
    close() { sock.close(); proc.kill(); },
  };
}

const file = (p) => 'file://' + path.join(ROOT, p);
const BASE_CSS = `*{box-sizing:border-box}html,body{margin:0;background:#050505;color:#f4f4f5;font-family:Inter,Roboto,"Segoe UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow:hidden}`;
const GLOW = `background:radial-gradient(circle 70vmin at 92% 4%,rgba(229,9,20,.5),rgba(229,9,20,.28) 40%,rgba(229,9,20,.06) 75%,transparent),radial-gradient(circle 62vmin at 2% 60%,rgba(160,5,13,.42),rgba(160,5,13,.22) 40%,rgba(160,5,13,.05) 75%,transparent),radial-gradient(circle 55vmin at 80% 100%,rgba(255,59,71,.26),rgba(255,59,71,.12) 40%,transparent),#050505;`;

async function demo(b) {
  const cat = JSON.parse(fs.readFileSync(path.join(ROOT, 'demo/catalogo.json'), 'utf8'));
  for (const c of cat) {
    await b.shot(`<style>${BASE_CSS}img{width:400px;height:600px;display:block}</style><img src="${file('assets/posters/' + c.slug + '.svg')}">`, 400, 600, path.join(ROOT, 'demo/img', c.slug + '.png'));
    await b.shot(`<style>${BASE_CSS}img{width:1280px;height:720px;display:block}</style><img src="${file('assets/posters/' + c.slug + '-wide.svg')}">`, 1280, 720, path.join(ROOT, 'demo/img', c.slug + '-wide.png'));
  }
  const live = [['aquario', 'Aquário 24h', '#0077b6', '#90e0ef', '◉'], ['estudio', 'Estúdio Lo-fi', '#b3127a', '#ffc2ec', '♪'], ['natureza', 'Janela da Natureza', '#1f6b3a', '#c9f27a', '▲'], ['cidade', 'Cidade em Movimento', '#e8553e', '#ffd27a', '▦']];
  for (const [id, name, c1, c2, sym] of live) {
    await b.shot(`<style>${BASE_CSS}body{width:480px;height:300px;display:grid;place-items:center;background:linear-gradient(135deg,${c1},#050505)}
      .l{display:flex;align-items:center;gap:18px}.s{width:96px;height:96px;border-radius:24px;background:${c2};color:${c1};display:grid;place-items:center;font-size:56px;font-weight:900}
      .t{font-size:38px;font-weight:800;line-height:1.05;max-width:250px}</style><div class="l"><div class="s">${sym}</div><div class="t">${name}</div></div>`, 480, 300, path.join(ROOT, 'demo/img', 'canal-' + id + '.png'));
  }
}

// captura deitada (ex.: o player): largura > altura no cabecalho do PNG
function landscape(img) {
  const h = fs.readFileSync(path.join(ROOT, 'assets/screens', img)).subarray(16, 24);
  return h.readUInt32BE(0) > h.readUInt32BE(4);
}

function frame(img, w, h) {
  // celular com a captura, para as imagens da loja
  return `<div class="ph" style="width:${w}px;height:${h}px"><img src="${file('assets/screens/' + img)}"></div>`;
}

async function store(b) {
  const out = (n) => path.join(ROOT, 'assets/store', n);
  const icon = file('assets/img/icon.svg');
  // icone 512 (a Play aplica o arredondamento)
  await b.shot(`<style>${BASE_CSS}img{width:512px;height:512px;display:block}</style><img src="${icon}">`, 512, 512, out('icon-512.png'));

  const PH = `.ph{border-radius:56px;padding:16px;background:linear-gradient(145deg,#2c2c31,#0d0d0f);box-shadow:0 40px 90px rgba(0,0,0,.7),0 0 0 2px rgba(255,255,255,.08) inset}
    .ph img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:42px;display:block}`;

  // grafico de recursos 1024x500
  await b.shot(`<style>${BASE_CSS}${PH}body{width:1024px;height:500px;${GLOW}position:relative}
    .txt{position:absolute;left:64px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;width:440px}
    .brand{display:flex;align-items:center;gap:16px;font-size:44px;font-weight:900;letter-spacing:-.5px}.brand img{width:76px;height:76px;border-radius:20px}.brand span{color:#ff3b47}
    h1{font-size:36px;line-height:1.12;margin:24px 0 12px;letter-spacing:-.5px}p{font-size:19px;color:#d4d4d8;margin:0}
    .p1{position:absolute;right:70px;top:46px;transform:rotate(6deg)}.p2{position:absolute;right:250px;top:86px;transform:rotate(-5deg)}</style>
    <div class="txt"><div class="brand"><img src="${icon}"><b>Master<span>Play</span></b></div><h1>Seu player de mídia, no celular e na TV</h1><p>Listas, guia de programação e sua biblioteca pessoal.</p></div>
    <div class="p2">${frame('phone-details.png', 210, 440)}</div><div class="p1">${frame('phone-home.png', 220, 460)}</div>`, 1024, 500, out('feature-graphic.png'));

  // banner do Android TV 1280x720
  await b.shot(`<style>${BASE_CSS}body{width:1280px;height:720px;${GLOW}display:grid;place-items:center}
    .b{display:flex;align-items:center;gap:40px;font-size:120px;font-weight:900;letter-spacing:-2px}.b img{width:220px;height:220px;border-radius:52px}.b span{color:#ff3b47}</style>
    <div class="b"><img src="${icon}"><b>Master<span>Play</span></b></div>`, 1280, 720, out('tv-banner.png'));

  // capturas do celular 1080x1920 (9:16) com legenda
  const phones = [
    ['phone-home.png', 'Tudo o que é seu, em um só lugar', 'Destaques, Continue Assistindo e fileiras por categoria'],
    ['phone-details.png', 'Detalhes, temporadas e episódios', 'Sinopse, temporadas e o progresso de cada episódio'],
    ['phone-catalog.png', 'Filmes e séries bem organizados', 'Categorias, busca e o progresso de cada título'],
    ['phone-guide.png', 'Guia de programação completo', 'O que está passando agora e a seguir, com lembretes'],
    ['phone-player.png', 'Player rápido e completo', 'Legendas, faixas de áudio, timer e picture-in-picture'],
    ['phone-profiles.png', 'Perfis para toda a família', 'Perfil infantil e controle parental com PIN'],
    ['phone-sources.png', 'Suas listas e servidores', 'Listas M3U, servidores de mídia e sua biblioteca pessoal'],
  ];
  let n = 0;
  for (const [img, title, sub] of phones) {
    if (!fs.existsSync(path.join(ROOT, 'assets/screens', img))) { console.log('falta', img); continue; }
    n++;
    await b.shot(`<style>${BASE_CSS}${PH}body{width:1080px;height:1920px;${GLOW}display:flex;flex-direction:column;align-items:center}
      h1{font-size:72px;line-height:1.08;text-align:center;margin:140px 70px 22px;letter-spacing:-1px}p{font-size:38px;color:#d4d4d8;text-align:center;margin:0 90px 70px}
      .ph{flex:none}.land{margin-top:150px}</style><h1>${title}</h1><p>${sub}</p>${landscape(img) ? '<div class="land">' + frame(img, 980, 441) + '</div>' : frame(img, 620, 1378)}`, 1080, 1920, out('phone-0' + n + '.png'));
  }

  // capturas da TV 1920x1080 (a captura 1280x720 ampliada, com legenda discreta)
  const tvs = [['tv-home.png', 'A mesma experiência na TV da sala'], ['tv-nav.png', 'Feito para o controle remoto'], ['tv-details.png', 'Temporadas e episódios na tela grande'], ['tv-guide.png', 'Guia de programação na TV']];
  n = 0;
  for (const [img, title] of tvs) {
    if (!fs.existsSync(path.join(ROOT, 'assets/screens', img))) { console.log('falta', img); continue; }
    n++;
    await b.shot(`<style>${BASE_CSS}body{width:1920px;height:1080px;${GLOW}display:flex;flex-direction:column;align-items:center;justify-content:center}
      h1{font-size:54px;margin:0 0 34px;letter-spacing:-.5px}.tv{width:1480px;border-radius:22px;padding:14px;background:#111;box-shadow:0 40px 90px rgba(0,0,0,.7)}
      .tv img{width:100%;display:block;border-radius:12px}</style><h1>${title}</h1><div class="tv"><img src="${file('assets/screens/' + img)}"></div>`, 1920, 1080, out('tv-0' + n + '.png'));
  }
}

module.exports = { browser, ROOT };

if (require.main === module) (async () => {
  const what = process.argv[2];
  if (!['demo', 'store'].includes(what)) { console.log('uso: node scripts/render.js demo|store'); process.exit(1); }
  const b = await browser();
  try { if (what === 'demo') await demo(b); else await store(b); } finally { b.close(); }
  setTimeout(() => process.exit(0), 200);
})();
