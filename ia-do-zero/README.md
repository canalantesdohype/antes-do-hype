# Treinei uma IA do zero em 1 minuto, grátis, no notebook

Um GPT pequeno escrito do zero em Python puro, sem bibliotecas: aprende com os 5.000 nomes mais comuns do Brasil e inventa nomes novos. A ideia vem do [microgpt, de Andrej Karpathy](https://karpathy.github.io/2026/02/12/microgpt/).

Precisa só de Python 3. Nada para instalar.

```
python3 gpt.py            # treina e inventa nomes (cerca de 1 minuto num notebook)
python3 gpt.py --teste    # confere as derivadas
python3 temperatura.py    # o mesmo modelo sorteando com temperaturas diferentes
python3 existe.py resultado_1.txt   # quantos nomes inventados existem no Censo
```

| Arquivo | O que é |
|---|---|
| `gpt.py` | o modelo inteiro: contas com derivada, atenção, treino e sorteio |
| `nomes.txt` | 5.000 nomes mais comuns do Censo 2022, gerados por `baixar_nomes.py` (API de nomes do IBGE) |
| `cidades.txt` | nomes dos municípios brasileiros (API de localidades do IBGE), para treinar com outro texto |
| `resultado_*.txt`, `existe_*.txt` | saídas das rodadas mostradas no vídeo |

Dados: IBGE, [servicodados.ibge.gov.br](https://servicodados.ibge.gov.br/api/docs).
