# Seu Docker está furando o firewall

Código do vídeo "Seu Docker está furando o firewall (e a documentação avisa)".

`demo.sh` sobe dois containers nginx:alpine: um com `-p 8080:80` (escuta em 0.0.0.0) e outro com `-p 127.0.0.1:8081:80`. Depois testa os dois pelo próprio computador e pelo IP da rede local, e apaga os containers no fim.

```bash
./demo.sh
```

Saídas do teste do canal (Docker Desktop 24.0.7, macOS; IP da rede mascarado) em `saidas/`. Resultado: pela rede local, a porta 8080 respondeu 200 e a 8081 não respondeu.

Como corrigir, segundo a documentação do Docker: publicar em `127.0.0.1`, definir `"ip": "127.0.0.1"` no `/etc/docker/daemon.json` ou filtrar na cadeia `DOCKER-USER`. Não use `"iptables": false`.

- https://docs.docker.com/engine/network/packet-filtering-firewalls/
- https://docs.docker.com/engine/network/port-publishing/
