// Abre o jogo no Chrome sem janela, junta erros do console e salva prints: título, jogando, andando e pulando.
// Uso: node teste.mjs [arquivo.html]   (padrão: index.html)
import {spawn} from 'node:child_process';
import {writeFileSync, mkdtempSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
const arq = process.argv[2] || 'index.html';
const perfil = mkdtempSync(join(tmpdir(), 'jogo-chrome-'));
const srv = spawn('python3', ['-m', 'http.server', '8001', '--bind', '127.0.0.1'], {cwd: import.meta.dirname, stdio: 'ignore'});
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ['--headless=new', '--remote-debugging-port=9334', `--user-data-dir=${perfil}`, '--no-first-run',
   '--window-size=1280,720', '--use-angle=metal', '--enable-gpu', 'about:blank'], {stdio: 'ignore'});
const fim = (c) => { chrome.kill(); srv.kill(); setTimeout(() => { rmSync(perfil, {recursive: true, force: true}); process.exit(c); }, 500); };
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
await espera(2500);
const alvo = (await (await fetch('http://127.0.0.1:9334/json')).json()).find((x) => x.type === 'page');
const ws = new WebSocket(alvo.webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = new Map(); const erros = [];
ws.onmessage = (m) => {
  const d = JSON.parse(m.data);
  if (d.method === 'Runtime.exceptionThrown') erros.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text);
  if (d.method === 'Runtime.consoleAPICalled' && ['error', 'warning'].includes(d.params.type)) erros.push(d.params.type + ': ' + d.params.args.map((a) => a.value ?? a.description).join(' '));
  if (d.method === 'Log.entryAdded' && d.params.entry.level === 'error') erros.push(d.params.entry.text + ' ' + (d.params.entry.url || ''));
  pend.get(d.id)?.(d.result);
};
const cdp = (method, params = {}) => new Promise((r) => { pend.set(++id, r); ws.send(JSON.stringify({id, method, params})); });
const print = async (nome) => writeFileSync(`saidas/${nome}.png`, Buffer.from((await cdp('Page.captureScreenshot')).data, 'base64'));
const KEYS = {KeyW: ['w', 87], KeyD: ['d', 68], Space: [' ', 32]};
const tecla = async (code, ms) => {
  const [key, k] = KEYS[code];
  await cdp('Input.dispatchKeyEvent', {type: 'keyDown', code, key, windowsVirtualKeyCode: k});
  await espera(ms);
  await cdp('Input.dispatchKeyEvent', {type: 'keyUp', code, key, windowsVirtualKeyCode: k});
};
await cdp('Runtime.enable'); await cdp('Log.enable');
await cdp('Emulation.setDeviceMetricsOverride', {width: 1280, height: 720, deviceScaleFactor: 1, mobile: false});
await cdp('Page.navigate', {url: `http://localhost:8001/${arq}`});
await espera(6000); await print('teste-1-titulo');
for (const type of ['mousePressed', 'mouseReleased']) await cdp('Input.dispatchMouseEvent', {type, x: 640, y: 360, button: 'left', clickCount: 1});
await espera(2500); await print('teste-2-inicio');
await tecla('KeyW', 1500); await print('teste-3-andando');
await cdp('Input.dispatchKeyEvent', {type: 'keyDown', code: 'Space', key: ' ', windowsVirtualKeyCode: 32});
await espera(250); await print('teste-4-pulo');
await cdp('Input.dispatchKeyEvent', {type: 'keyUp', code: 'Space', key: ' ', windowsVirtualKeyCode: 32});
await tecla('KeyD', 1200); await espera(500); await print('teste-5-depois');
const r = `arquivo: ${arq}\nerros no console: ${erros.length}\n${erros.join('\n')}\n`;
writeFileSync('saidas/teste.txt', r); console.log(r); fim(0);
