# A IA hacker invade em 3 horas: feche estas 5 portas

Checagens de defesa do vídeo sobre o ARTEX. **Só defesa**: nada aqui ataca nada. `montar_projeto.sh` cria uma loja de exemplo em `/tmp/loja_artex` com 5 falhas de propósito (a chave é falsa, gerada na hora) e `checar.sh` acha as 5 com ferramentas grátis.

| # | Porta | Como checar |
|---|---|---|
| 1 | chave no código e no histórico do git | [gitleaks](https://github.com/gitleaks/gitleaks) `git -v .` |
| 2 | biblioteca com falha conhecida | [pip-audit](https://github.com/pypa/pip-audit) `-r requirements.txt` |
| 3 | painel de administração sem login | `curl -i http://127.0.0.1:8099/admin` |
| 4 | erro que mostra o caminho interno | `curl "http://127.0.0.1:8099/pedido?id=abc"` |
| 5 | chave de máquina sem prazo e com permissão de tudo | `python3 checar_chave.py deploy/` |

Precisa de: Python 3, git, [uv](https://docs.astral.sh/uv/) (para rodar o pip-audit sem instalar) e o binário do gitleaks em `.ferramentas/gitleaks` (baixe da página de releases e confira o checksum).

```
./montar_projeto.sh
./checar.sh        # saídas em saidas/
```

No seu projeto: rode as mesmas ferramentas na pasta dele. Fontes: alertas do FBI de 13/11/2026 (https://www.ic3.gov/CSA/2026/261113.pdf) e 05/12/2026 (https://www.ic3.gov/PSA/2026/PSA261205).
