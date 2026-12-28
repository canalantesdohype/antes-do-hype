// Grava um trecho real do jogo (Chrome sem janela, teclas simuladas): título, início, caminhada até o cristal do chão em (-9, 2.5).
// Depois espera o tempo acabar e salva a tela de derrota. Saídas: saidas/jogando.mp4, saidas/derrota.png, saidas/grava.txt.
import {spawn, execFileSync} from 'node:child_process';
import {writeFileSync, mkdtempSync, rmSync, mkdirSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
const perfil = mkdtempSync(join(tmpdir(), 'jogo-chrome-'));
const quadros = mkdtempSync(join(tmpdir(), 'jogo-quadros-'));
const srv = spawn('python3', ['-m', 'http.server', '8001', '--bind', '127.0.0.1'], {cwd: import.meta.dirname, stdio: 'ignore'});
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ['--headless=new', '--remote-debugging-port=9334', `--user-data-dir=${perfil}`, '--no-first-run',
   '--window-size=1280,720', '--use-angle=metal', '--enable-gpu', 'about:blank'], {stdio: 'ignore'});
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
await espera(2500);
const alvo = (await (await fetch('http://127.0.0.1:9334/json')).json()).find((x) => x.type === 'page');
const ws = new WebSocket(alvo.webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = new Map(); const frames = []; let gravando = false;
const cdp = (method, params = {}) => new Promise((r) => { pend.set(++id, r); ws.send(JSON.stringify({id, method, params})); });
ws.onmessage = (m) => {
  const d = JSON.parse(m.data);
  if (d.method === 'Page.screencastFrame') {
    if (gravando) { const f = join(quadros, `${String(frames.length).padStart(5, '0')}.jpg`); writeFileSync(f, Buffer.from(d.params.data, 'base64')); frames.push([f, d.params.metadata.timestamp]); }
    cdp('Page.screencastFrameAck', {sessionId: d.params.sessionId});
  }
  pend.get(d.id)?.(d.result);
};
const val = async (e) => (await cdp('Runtime.evaluate', {expression: e, returnByValue: true})).result.value;
const K = {KeyW: ['w', 87], KeyA: ['a', 65], KeyD: ['d', 68], Space: [' ', 32]};
const down = (c) => cdp('Input.dispatchKeyEvent', {type: 'keyDown', code: c, key: K[c][0], windowsVirtualKeyCode: K[c][1]});
const up = (c) => cdp('Input.dispatchKeyEvent', {type: 'keyUp', code: c, key: K[c][0], windowsVirtualKeyCode: K[c][1]});
const log = [];
await cdp('Emulation.setDeviceMetricsOverride', {width: 1280, height: 720, deviceScaleFactor: 1, mobile: false});
await cdp('Page.navigate', {url: 'http://localhost:8001/index.html'});
await espera(6000);
await cdp('Page.startScreencast', {format: 'jpeg', quality: 85, maxWidth: 1280, maxHeight: 720});
gravando = true; await espera(2500);
for (const type of ['mousePressed', 'mouseReleased']) await cdp('Input.dispatchMouseEvent', {type, x: 640, y: 510, button: 'left', clickCount: 1});
await espera(4500);
// câmera com yaw 0: W = -z, A = -x. Do início (0, 7) até (-9, 2.5): diagonal e depois só esquerda.
await down('KeyA'); await down('KeyW'); await espera(1400); await up('KeyW');
await down('Space'); await espera(120); await up('Space');
await espera(1000); await up('KeyA');
await espera(800); log.push('contador depois da caminhada: ' + await val("document.getElementById('count').textContent"));
await down('KeyD'); await espera(700); await down('Space'); await espera(120); await up('Space'); await espera(500); await up('KeyD');
await espera(1500);
gravando = false; await cdp('Page.stopScreencast');
log.push(`quadros: ${frames.length}`);
// tempo real de cada quadro para o vídeo sair na velocidade certa
const lista = frames.map(([f, t], i) => `file '${f}'\nduration ${((frames[i + 1]?.[1] ?? t + 0.1) - t).toFixed(4)}`).join('\n');
writeFileSync(join(quadros, 'lista.txt'), lista + `\nfile '${frames.at(-1)[0]}'\n`);
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', join(quadros, 'lista.txt'), '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '20', 'saidas/jogando.mp4']);
log.push('esperando o tempo acabar...');
for (let i = 0; i < 30; i++) { await espera(5000); if (/apagou/i.test(await val('document.body.innerText'))) break; }
await espera(1500);
writeFileSync('saidas/derrota.png', Buffer.from((await cdp('Page.captureScreenshot')).data, 'base64'));
log.push('texto na tela: ' + (await val('document.body.innerText')).replace(/\s+/g, ' ').slice(0, 300));
writeFileSync('saidas/grava.txt', log.join('\n') + '\n'); console.log(log.join('\n'));
chrome.kill(); srv.kill(); await espera(500);
rmSync(perfil, {recursive: true, force: true}); rmSync(quadros, {recursive: true, force: true}); process.exit(0);
