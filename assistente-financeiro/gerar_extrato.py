"""Gera extrato.csv fictício (set a nov/2026), sempre igual (semente fixa). Nenhum dado real.
Armadilhas plantadas: delivery cobrado 2x no mesmo dia, app de idiomas que ninguém usa, streaming que subiu de preço."""
import csv, random
from datetime import date

r = random.Random(42)
linhas = []
def gasto(d, desc, v): linhas.append((d.isoformat(), desc, f"{-v:.2f}"))

for m in (9, 10, 11):
    linhas.append((date(2026, m, 5).isoformat(), "Salário", "5200.00"))
    gasto(date(2026, m, 10), "Aluguel", 1500)
    gasto(date(2026, m, 12), "Conta de luz", r.choice([142.37, 158.90, 171.12]))
    gasto(date(2026, m, 15), "Internet fibra", 99.90)
    gasto(date(2026, m, 15), "Plano de celular", 49.90)
    gasto(date(2026, m, 3), "Streaming de vídeo", 55.90 if m < 11 else 59.90)
    gasto(date(2026, m, 7), "Streaming de música", 21.90)
    gasto(date(2026, m, 1), "Academia", 99.90)
    gasto(date(2026, m, 20), "App de idiomas", 34.90)
    gasto(date(2026, m, 22), "Armazenamento na nuvem", 9.90)
    for d in (2, 9, 16, 23, 30 if m != 9 else 29):
        gasto(date(2026, m, d), "Mercado", round(r.uniform(150, 320), 2))
    for _ in range(r.randint(12, 16)):
        gasto(date(2026, m, r.randint(1, 28)), "App de delivery", round(r.uniform(35, 80), 2))
    for _ in range(r.randint(8, 14)):
        gasto(date(2026, m, r.randint(1, 28)), "Transporte por app", round(r.uniform(15, 40), 2))
    gasto(date(2026, m, r.randint(1, 28)), "Farmácia", round(r.uniform(40, 120), 2))
gasto(date(2026, 10, 18), "App de delivery", 67.40)
gasto(date(2026, 10, 18), "App de delivery", 67.40)  # duplicada

linhas.sort()
with open("extrato.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["data", "descricao", "valor"]); w.writerows(linhas)
assert sum(1 for l in linhas if l[1] == "App de delivery" and l[0] == "2026-10-18" and l[2] == "-67.40") == 2
print(len(linhas), "linhas")
