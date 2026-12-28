// Abre a demo no Chrome sem janela, espera o fim e salva saidas/<nome>.png e o log. Uso: node rodar.mjs <nome> "<prompt>"
import {spawn} from 'node:child_process';
import {writeFileSync} from 'node:fs';
const [nome = 'farol', prompt = 'A lighthouse on a cliff at dusk, oil painting'] = process.argv.slice(2);
const perfil = process.env.PERFIL || '/tmp/diffusersjs-chrome';  // o cache do modelo (3,9 GB) fica aqui
const srv = spawn('python3', ['-m', 'http.server', '8000', '--bind', '127.0.0.1'], {cwd: import.meta.dirname, stdio: 'ignore'});
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  ['--headless=new', '--remote-debugging-port=9333', `--user-data-dir=${perfil}`, '--no-first-run', 'about:blank'], {stdio: 'ignore'});
const fim = (c) => { chrome.kill(); srv.kill(); process.exit(c); };
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
await espera(2500);
const alvo = (await (await fetch('http://127.0.0.1:9333/json')).json()).find((x) => x.type === 'page');
const ws = new WebSocket(alvo.webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = new Map();
ws.onmessage = (m) => { const d = JSON.parse(m.data); pend.get(d.id)?.(d.result); };
const cdp = (method, params = {}) => new Promise((r) => { pend.set(++id, r); ws.send(JSON.stringify({id, method, params})); });
const avaliar = async (expr) => (await cdp('Runtime.evaluate', {expression: expr, returnByValue: true})).result.value;
await cdp('Page.navigate', {url: `http://localhost:8000/index.html?prompt=${encodeURIComponent(prompt)}`});
const t0 = Date.now(); let ultimo = '';
while (Date.now() - t0 < 60 * 60 * 1000) {
  await espera(5000);
  const log = await avaliar('document.getElementById("log")?.textContent || ""');
  if (log !== ultimo) { process.stdout.write(log.slice(ultimo.length) + '\n'); ultimo = log; }
  if (/\nfim|ERRO/.test(log)) {
    writeFileSync(`saidas/${nome}.txt`, `prompt: ${prompt}\n${log}\n`);
    const png = await avaliar('window.png || ""');
    if (png) writeFileSync(`saidas/${nome}.png`, Buffer.from(png.split(',')[1], 'base64'));
    fim(png ? 0 : 1);
  }
}
console.log('tempo esgotado (60 min)'); fim(1);
