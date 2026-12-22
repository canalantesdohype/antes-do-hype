#!/bin/bash
# Mesma página publicada de dois jeitos: -p 8080:80 (todas as interfaces) e -p 127.0.0.1:8081:80 (só este computador).
# Testa pelo próprio computador e pelo IP da rede local (que aparece mascarado na saída).
S=$(cd "$(dirname "$0")" && pwd)/saidas
IP=$(ipconfig getifaddr en0)
mascara() { sed "s/$IP/192.168.x.x/g"; }
docker rm -f aberto fechado >/dev/null 2>&1
{
echo '$ docker run -d --name aberto -p 8080:80 nginx:alpine'; docker run -d --name aberto -p 8080:80 nginx:alpine | cut -c1-12
echo '$ docker run -d --name fechado -p 127.0.0.1:8081:80 nginx:alpine'; docker run -d --name fechado -p 127.0.0.1:8081:80 nginx:alpine | cut -c1-12
sleep 2
echo '$ docker ps --format "{{.Names}}  {{.Ports}}"'; docker ps --format '{{.Names}}  {{.Ports}}' --filter name=aberto --filter name=fechado
} 2>&1 | tee $S/1_subir.txt
teste() { c=$(curl -s -m 3 -o /dev/null -w '%{http_code}' "$1"); [ "$c" = 000 ] && c="sem resposta"; echo "$1 -> $c"; }
{
echo '# do próprio computador'
teste http://127.0.0.1:8080; teste http://127.0.0.1:8081
echo "# pelo IP da rede local (como outro aparelho da rede veria)"
teste http://$IP:8080; teste http://$IP:8081
} 2>&1 | mascara | tee $S/2_testes.txt
docker rm -f aberto fechado >/dev/null
