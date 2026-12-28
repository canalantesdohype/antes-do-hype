# Faroleiro: jogo 3D feito por IA com 3 prompts

Demo do vídeo "A OpenAI fez um jogo com IA. Fiz um em 12 minutos com o que você já tem".

**Para jogar:** baixe o `index.html` e abra no navegador (precisa de internet, o Three.js vem do CDN). Se não abrir direto do disco, rode `python3 -m http.server` nesta pasta e acesse http://localhost:8000.

**Para jogar no celular, no mesmo wi-fi:** rode `python3 -m http.server` nesta pasta e abra no celular `http://IP-DO-COMPUTADOR:8000`. Desligue o servidor quando terminar: enquanto ele roda, quem está na mesma rede consegue ver os arquivos da pasta.

| Arquivo | O que é |
|---|---|
| `prompts.txt` | os 3 prompts, um por linha: personagem, missão e build |
| `rodar.sh` | roda os 3 prompts no Claude Code, numa pasta limpa (apaga os tempos anteriores e substitui o `index.html`) |
| `teste.mjs` | abre o jogo no Chrome, aperta teclas e junta os erros do console |
| `grava.mjs` | grava um trecho do jogo e a tela de derrota (precisa de ffmpeg) |
| `saidas/` | respostas da IA, o jogo em cada etapa, tempos e imagens |

Medido em 22/12/2026, uma rodada: 221 s + 325 s + 187 s, cerca de 12 min 20 s no total, 0 erros no console na versão final. Rodando de novo, o resultado será diferente.

Os scripts de teste usam o caminho do Chrome no Mac.
