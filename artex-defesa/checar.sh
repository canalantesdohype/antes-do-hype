#!/bin/bash
# As 5 checagens no projeto de /tmp/loja_artex, com ferramentas grátis. Saída de cada uma em saidas/.
D=$(cd "$(dirname "$0")" && pwd); R=/tmp/loja_artex; S=$D/saidas; mkdir -p $S; cd $R
echo "== 1. chave no código e no histórico (gitleaks)"
$D/.ferramentas/gitleaks git --no-banner --no-color -v . 2>&1 | sed -E 's/(ghp_[A-Za-z0-9]{4})[A-Za-z0-9]+/\1••••••••/g' | tee $S/1_gitleaks.txt | tail -20
echo "== 2. bibliotecas com falha conhecida (pip-audit)"
uvx -q pip-audit -r requirements.txt --no-deps --disable-pip 2>&1 | awk '!visto[$0]++' | tee $S/2_pip_audit.txt | tail -25
python3 app.py & P=$!; sleep 1
echo "== 3. painel de administração aberto"
{ echo '$ curl -i http://127.0.0.1:8099/admin'; curl -s -i http://127.0.0.1:8099/admin | grep -v -i "^date\|^server"; } | tee $S/3_admin.txt
echo; echo "== 4. erro que mostra o caminho interno"
{ echo '$ curl "http://127.0.0.1:8099/pedido?id=abc"'; curl -s "http://127.0.0.1:8099/pedido?id=abc"; } | tee $S/4_erro.txt
kill $P
echo "== 5. chave sem prazo e com permissão de tudo"
{ echo '$ cat deploy/chave.json'; cat deploy/chave.json; echo '$ python3 checar_chave.py deploy/'; python3 $D/checar_chave.py deploy/; } | tee $S/5_chave.txt
