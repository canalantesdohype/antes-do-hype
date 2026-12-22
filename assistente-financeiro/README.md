# A IA como assistente financeiro, com extrato fictício

Código do vídeo "Dei um extrato para a IA e ela achou a cobrança em dobro".

Nenhum dado real. O extrato é inventado.

- `gerar_extrato.py`: cria `extrato.csv` (set a nov/2026, 132 lançamentos, sempre igual). Tem 3 armadilhas plantadas: uma cobrança de delivery duplicada, um streaming que subiu de preço e um app de idiomas cobrado todo mês.
- `prompts.txt`: os 6 prompts, um por linha.
- `rodar.sh`: roda os 6 no Claude Code (`claude -p`), na mesma conversa, numa pasta temporária limpa. Respostas em `saidas/1.txt` a `saidas/6.txt`.
- `conferir.py`: calcula as respostas certas direto do CSV (totais, categorias, duplicadas, meta de reserva). Saída em `saidas/conferir.txt`.

```bash
python3 gerar_extrato.py && ./rodar.sh && python3 conferir.py
```

Para usar com o seu extrato: exporte em CSV e apague número da conta, CPF e nome antes de mandar para qualquer IA. Conteúdo educativo de organização, não é recomendação de investimento.
