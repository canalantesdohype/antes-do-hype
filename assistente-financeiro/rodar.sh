#!/bin/bash
# Roda os prompts no Claude Code, na mesma conversa, sobre extrato.csv. Saídas em saidas/N.txt.
set -euo pipefail
cd "$(dirname "$0")"
aqui=$PWD
# pasta limpa: sem CLAUDE.md nem configurações do projeto ou do usuário
limpa=$(mktemp -d); cp extrato.csv "$limpa/"; cd "$limpa"
sid=""; n=0
while IFS= read -r p; do
  n=$((n+1))
  if [ -z "$sid" ]; then
    out=$(claude -p "$p" --allowedTools Read --setting-sources "" --output-format json < /dev/null)
  else
    out=$(claude -p "$p" --resume "$sid" --allowedTools Read --setting-sources "" --output-format json < /dev/null)
  fi
  sid=$(echo "$out" | python3 -c "import json,sys;print(json.load(sys.stdin)['session_id'])")
  echo "$out" | python3 -c "import json,sys;print(json.load(sys.stdin)['result'])" > "$aqui/saidas/$n.txt"
  echo "prompt $n ok ($(wc -w < "$aqui/saidas/$n.txt") palavras)"
done < "$aqui/prompts.txt"
