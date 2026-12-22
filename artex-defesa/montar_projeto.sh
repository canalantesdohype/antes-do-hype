#!/bin/bash
# Monta /tmp/loja_artex: um projeto de loja com as 5 portas que o FBI diz que esses ataques procuram (só para a demo de defesa).
# A chave é falsa, gerada na hora; nada aqui fala com serviço real.
set -e
R=/tmp/loja_artex; rm -rf $R; mkdir -p $R/deploy; cd $R
git init -q -b main; git config user.name demo; git config user.email demo@example.com; git config commit.gpgsign false
FALSA=ghp_$(python3 -c "import secrets,string;print(''.join(secrets.choice(string.ascii_letters+string.digits) for _ in range(36)))")
# porta 1: chave no código (depois "apagada", mas fica no histórico)
printf 'GITHUB_TOKEN = "%s"\n' "$FALSA" > config.py
cat > app.py <<'P'
"""Loja de exemplo com erros de propósito (demo de defesa)."""
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

PEDIDOS = {1: "camiseta", 2: "caneca"}


class Loja(BaseHTTPRequestHandler):
    def responder(self, codigo, texto):
        self.send_response(codigo)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(texto.encode())

    def do_GET(self):
        url = urlparse(self.path)
        try:
            if url.path == "/admin":  # porta 3: painel sem login
                self.responder(200, "Painel admin: 2 pedidos, exportar clientes, apagar tudo")
            elif url.path == "/pedido":
                pid = int(parse_qs(url.query)["id"][0])
                self.responder(200, PEDIDOS[pid])
            else:
                self.responder(404, "não encontrado")
        except Exception:  # porta 4: erro devolve o detalhe interno
            self.responder(500, traceback.format_exc())

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8099), Loja).serve_forever()
P
# porta 2: bibliotecas com falha conhecida (versões antigas fixadas)
printf 'requests==2.19.1\nPyYAML==5.3\nJinja2==2.10\n' > requirements.txt
# porta 5: chave de máquina sem prazo e com permissão de tudo
cat > deploy/politica.json <<'P'
{
  "Version": "2012-10-17",
  "Statement": [{"Effect": "Allow", "Action": "*", "Resource": "*"}]
}
P
printf '{"usuario": "deploy-bot", "politica": "politica.json", "expira_em": null}\n' > deploy/chave.json
git add -A; git commit -q -m "primeira versão da loja"
git rm -q config.py; printf 'import os\nGITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")\n' > settings.py; git add -A; git commit -q -m "tira a chave do código"
git log --oneline
