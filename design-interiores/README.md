# Design de interiores com IA a partir de uma foto

Código do vídeo "Mandei a foto da sala para a IA e pedi uma reforma de R$ 3.000".

- `prompts.txt`: os 7 prompts, um por linha, na ordem.
- `rodar.sh`: roda os 7 no Claude Code (`claude -p`), na mesma conversa, numa pasta temporária limpa. As respostas vão para `saidas/1.txt` a `saidas/7.txt`.
- `saidas/8.txt`: a correção pedida na mesma conversa, porque a lista de compras deixou de fora a tinta que a própria IA recomendou:

> Sua lista de compras deixou de fora a tinta que você mesmo recomendou como primeiro truque. Refaça a lista incluindo tinta e material de pintura, sem passar de R$ 3.000 no total. Diga o que saiu para caber.

- `prompt_verificacao.txt`: o prompt de conferência. Serve para qualquer plano: cole no fim da conversa. Nos 2 testes (`saidas/verificacao_1.txt` e `saidas/verificacao_2.txt`), a IA achou sozinha a tinta que faltava.
- `saidas/sala_final.jpg`: simulação da sala reformada, feita no Gemini a partir da foto. Não é uma reforma real, e a IA também mudou coisas que não foram pedidas: sumiram o sofá da frente e um móvel.
- `saidas/sala_final_tentativa1.jpg`: a primeira tentativa, que inventou um segundo sofá e tirou a TV.

Os prompts funcionam em qualquer chat que aceite foto (ChatGPT, Gemini, Claude). O teste do canal foi feito só no Claude Code 2.1.354. Os preços são estimativas da IA, sem consulta a lojas. Reforma elétrica, hidráulica ou estrutural exige profissional habilitado.

Foto `sala.jpg`: "3 Bedroom 2 Bath home in Ada, OK", por Tami49, licença [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:3_Bedroom_2_Bath_home_in_Ada,_OK._$148,006.jpg). Reduzida para 1280 px de largura, sem outra alteração. A licença MIT deste repositório não vale para a foto.

As duas imagens `sala_final*.jpg` são obras derivadas dessa foto, alteradas com IA (Gemini, 27/12/2026), e também estão sob CC BY-SA 4.0, com crédito a Tami49. A licença MIT não vale para elas.
