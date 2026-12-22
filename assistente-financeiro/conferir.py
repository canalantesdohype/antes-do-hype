"""Respostas certas, calculadas direto do extrato.csv, para comparar com o que a IA disse."""
import csv
from collections import Counter, defaultdict

rows = list(csv.DictReader(open("extrato.csv")))
por = defaultdict(lambda: defaultdict(float))
for r in rows:
    por[r["data"][:7]][r["descricao"]] += float(r["valor"])
for mes, cats in sorted(por.items()):
    ent = sum(v for v in cats.values() if v > 0); sai = -sum(v for v in cats.values() if v < 0)
    print(f"{mes}: entrou {ent:.2f}, saiu {sai:.2f}, sobrou {ent - sai:.2f}")
tot = defaultdict(float)
for cats in por.values():
    for k, v in cats.items():
        if v < 0: tot[k] -= v
geral = sum(tot.values())
print("\ngasto por categoria nos 3 meses:")
for k, v in sorted(tot.items(), key=lambda x: -x[1]):
    print(f"  {k:24s} {v:9.2f}  {100 * v / geral:5.1f}%  média/mês {v / 3:8.2f}")
print(f"  {'TOTAL':24s} {geral:9.2f}")
dup = [k for k, n in Counter((r["data"], r["descricao"], r["valor"]) for r in rows).items() if n > 1]
print("\nduplicadas:", dup)

d = [-float(r["valor"]) for r in rows if r["descricao"] == "App de delivery"]
print(f"\ndelivery: {len(d)} pedidos, média {sum(d) / len(d):.2f}, de {min(d):.2f} a {max(d):.2f}")
fixos = ["Aluguel", "Conta de luz", "Academia", "Internet fibra", "Streaming de vídeo", "Plano de celular", "App de idiomas", "Streaming de música", "Armazenamento na nuvem"]
f = sum(tot[k] for k in fixos) / 3 - 4 / 3 + 4  # streaming pelo preço novo (59,90) nos 3 meses
print(f"fixos por mês (preço atual): {f:.2f}; meta 6 meses: {6 * f:.2f}; meses guardando 900: {6 * f / 900:.2f}")
print(f"6 meses de TODOS os gastos do orçamento (4.300): {6 * 4300:.2f}; meses: {6 * 4300 / 900:.2f}")
