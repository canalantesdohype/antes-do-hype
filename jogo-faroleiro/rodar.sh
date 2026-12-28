#!/bin/bash
# Roda os 3 prompts (personagem, missão, build) no Claude Code, na mesma conversa, numa pasta limpa.
# Saídas: saidas/N.txt (resposta), saidas/etapaN.html (o jogo naquele ponto), saidas/tempos.txt.
set -euo pipefail
cd "$(dirname "$0")"
aqui=$PWD
limpa=$(mktemp -d); cd "$limpa"   # sem CLAUDE.md nem configurações do projeto ou do usuário
sid=""; n=0; : > "$aqui/saidas/tempos.txt"
while IFS= read -r p; do
  n=$((n+1))
  out=$(claude -p "$p" ${sid:+--resume "$sid"} --allowedTools "Write Edit Read" --setting-sources "" --output-format json < /dev/null)
  sid=$(echo "$out" | python3 -c "import json,sys;print(json.load(sys.stdin)['session_id'])")
  echo "$out" | python3 -c "import json,sys;print(json.load(sys.stdin)['result'])" > "$aqui/saidas/$n.txt"
  echo "$out" | python3 -c "import json,sys;d=json.load(sys.stdin);print('etapa $n:',round(d['duration_ms']/1000),'s,',d['num_turns'],'turnos, modelos',list(d.get('modelUsage',{})))" | tee -a "$aqui/saidas/tempos.txt"
  cp index.html "$aqui/saidas/etapa$n.html"
done < "$aqui/prompts.txt"
cp index.html "$aqui/index.html"
